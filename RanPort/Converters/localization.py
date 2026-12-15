"""Lossless structural parser for the five RAN localization XML resources.

Preserves ordered VALUE records, language and Index attributes. Tolerant
salvage reports each missing or corrupt record. Never claims runtime parity.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import re
import xml.etree.ElementTree as ET
from typing import Any

from RanPort.Converters.ui import LFS_MAGIC, UIConversionError, TEXT_RESOURCE_XML

RECORD_TAGS = {"SENTENSE", "WORD"}
OPENING = re.compile(r"<(?:SENTENSE|WORD)\b", re.IGNORECASE)
BLOCK = re.compile(r"<(?P<tag>SENTENSE|WORD)\b[^>]*>.*?</(?P=tag)\s*>",
                   re.IGNORECASE | re.DOTALL)
LINES = re.compile(r"(?m)^[ \t]*//[^\r\n]*(?:\r?\n|$)")


def _record(element: ET.Element, filename: str, index: int) -> dict[str, Any]:
    if element.tag not in RECORD_TAGS or not element.get("Id"):
        raise UIConversionError("Unexpected tag/missing Id in %s #%d" % (filename, index))
    values: list[dict[str, Any]] = []
    for node in element:
        if node.tag != "VALUE" or not node.get("Lang"):
            raise UIConversionError("Unexpected element or missing Lang in %s/%s" %
                                    (filename, element.get("Id")))
        raw_index = node.get("Index")
        if raw_index is not None and not re.fullmatch(r"\d+", raw_index):
            raise UIConversionError("Invalid VALUE Index in %s/%s" %
                                    (filename, element.get("Id")))
        values.append({"language": node.get("Lang"), "index": raw_index,
                       "value": "".join(node.itertext())})
    if not values:
        raise UIConversionError("No values in %s/%s" % (filename, element.get("Id")))
    return {"kind": element.tag, "id": element.get("Id"), "version": element.get("Ver"),
            "source": filename, "index_in_file": index, "values": values}


def parse_text(data: bytes, filename: str) -> dict[str, Any]:
    if data.startswith(LFS_MAGIC):
        raise UIConversionError("LFS POINTER_ONLY: " + filename)
    try:
        content = LINES.sub("", data.decode("utf-8-sig"))
    except UnicodeDecodeError as exc:
        raise UIConversionError("Not valid UTF-8: " + filename) from exc
    try:
        root = ET.fromstring(content)
        if root.tag != "TEXT":
            raise UIConversionError("Not a TEXT root: " + filename)
        records = [_record(node, filename, i) for i, node in enumerate(root)]
        return {"state": "DECODED_UNVERIFIED", "records": records,
                "warnings": [], "blockers": []}
    except ET.ParseError as exc:
        # Match original content-reference tolerant recovery: disabled
        # entries inside XML comments are not active localization records.
        content = re.sub(r"<!--.*?-->", "", content, flags=re.DOTALL)
        matches = list(BLOCK.finditer(content))
        errors = []
        warnings = ["Malformed source XML: partial record recovery (%s)" % exc]
        starts = len(OPENING.findall(content))
        if len(matches) != starts:
            errors.append("Starts %d != complete records %d" % (starts, len(matches)))
        rows = []
        for index, match in enumerate(matches):
            fragment = match.group(0)
            try:
                element = ET.fromstring(fragment)
            except ET.ParseError:
                repaired = re.sub(r"&(?!#\d+;|#x[0-9a-fA-F]+;|[A-Za-z][A-Za-z0-9_.:-]*;)",
                                  "&amp;", fragment)
                try:
                    element = ET.fromstring(repaired)
                    warnings.append("Bare ampersand repaired at record #%d" % index)
                except ET.ParseError as bad:
                    errors.append("Record #%d parse error: %s" % (index, bad))
                    continue
            try:
                rows.append(_record(element, filename, index))
            except UIConversionError as bad:
                errors.append(str(bad))
        if not matches:
            errors.append("No complete TEXT records")
        return {"state": "PARTIAL_DECODED_BLOCKED" if errors else "DECODED_RECOVERED_UNVERIFIED",
                "records": rows, "warnings": warnings, "blockers": errors}


def build_text_registry(directory: pathlib.Path, locale: str = "Common") -> dict[str, Any]:
    if not directory.is_dir():
        raise NotADirectoryError(directory)
    candidates = {p.name.casefold(): p for p in directory.iterdir() if p.is_file()}
    rows, sources, blockers, warnings = [], [], [], []
    for filename in sorted(TEXT_RESOURCE_XML):
        path = candidates.get(filename)
        if path is None:
            blockers.append({"file": filename, "reason": "TEXT_FILE_MISSING"})
            continue
        data = path.read_bytes()
        source: dict[str, Any] = {"file": path.name,
                "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data),
                "state": "BLOCKED"}
        try:
            parsed = parse_text(data, path.name)
            source.update(state=parsed["state"], records=len(parsed["records"]))
            rows.extend(parsed["records"])
            for reason in parsed["blockers"]:
                blockers.append({"file": path.name, "reason": reason})
            for reason in parsed["warnings"]:
                warnings.append({"file": path.name, "reason": reason})
        except UIConversionError as exc:
            source["blocker"] = str(exc)
            blockers.append({"file": path.name, "reason": str(exc)})
        sources.append(source)
    seen: dict[tuple[str, str], str] = {}
    duplicates = []
    effective: dict[str, list[dict[str, Any]]] = {}
    for row in rows:
        key = (row["kind"], row["id"])
        if key in seen:
            duplicates.append({"kind": row["kind"], "id": row["id"],
                "first_source": seen[key], "later_source": row["source"]})
        else:
            seen[key] = row["source"]
        selected = [v for v in row["values"] if v["language"] == locale]
        if not selected:
            selected = [v for v in row["values"] if v["language"] == "Common"]
        # Do not silently overwrite duplicate IDs. Preserve them in records.
        if row["id"] not in effective and selected:
            effective[row["id"]] = selected
    return {
        "schema_version": 1, "locale": locale,
        "status": "PARTIAL_BLOCKED" if blockers else "DECODED_UNVERIFIED",
        "source_count": len(sources), "record_count": len(rows),
        "unique_ids": len({r["id"] for r in rows}),
        "records": rows, "effective": effective, "sources": sources,
        "duplicate_records": duplicates, "recovery_warnings": warnings,
        "blockers": blockers, "evidence": "E3_PARSER_ONLY_NO_RUNTIME_PARITY",
    }


def write_text_registry(directory: pathlib.Path, target: pathlib.Path,
                        locale: str = "Common") -> dict[str, Any]:
    result = build_text_registry(directory, locale)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n",
                      encoding="utf-8")
    return result
