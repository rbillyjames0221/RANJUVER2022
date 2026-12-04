"""Decode RAN UI layouts using the original XMLEncrypt.cpp algorithm.

Source of truth:
  RanSource/Lib_Engine/Common/XMLEncrypt.{h,cpp}
  RanSource/Lib_Engine/GUInterface/{ListXML,InterfaceCfgXml}.cpp

This exports configuration records, not working event handlers. Source texture
references are candidate dependencies until the texture graph is validated.
"""
from __future__ import annotations

import hashlib
import json
import math
import pathlib
import re
import xml.etree.ElementTree as ET
from typing import Any

XML_KEY_1 = 0x10
XML_KEY_2 = 0x21
XML_DELTA = XML_KEY_1 ^ XML_KEY_2
UI_SCHEMA = 1
LFS_MAGIC = b"version https://git-lfs.github.com/spec/v1"


class UIConversionError(ValueError):
    """An individual layout cannot safely be converted."""


def decode_xml(data: bytes) -> bytes:
    """Identical byte arithmetic to NS_XMLCRYPT::Decode (modulo BYTE=uint8)."""
    return bytes((((b - XML_DELTA) & 0xFF) ^ XML_KEY_1) for b in data)


def encode_xml(data: bytes) -> bytes:
    """Inverse of the original decoder; used only for golden unit tests."""
    return bytes(( (b ^ XML_KEY_1) + XML_DELTA) & 0xFF for b in data)


def read_xml_list(list_path: pathlib.Path) -> list[tuple[str, str]]:
    """Handle repeated NOR and ENC INI keys in original declared load order."""
    entries: list[tuple[str, str]] = []
    group = ""
    for line_no, raw in enumerate(list_path.read_text(encoding="utf-8-sig").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith(("#", ";")):
            continue
        if line.startswith("[") and line.endswith("]"):
            group = line[1:-1].strip().upper()
            continue
        if group != "XML_LIST" or "=" not in line:
            continue
        flag, name = (part.strip() for part in line.split("=", 1))
        flag = flag.upper()
        name = name.split(";", 1)[0].strip()
        if flag not in {"NOR", "ENC"}:
            raise UIConversionError("Unknown XMLList flag on line %d: %s" % (line_no, flag))
        if not name or "/" in name or "\\" in name or name in {".", ".."}:
            raise UIConversionError("Unsafe XMLList filename on line %d" % line_no)
        entries.append((flag, name))
    if not entries:
        raise UIConversionError("No NOR/ENC entries found in " + str(list_path))
    return entries


def _numeric(s: str | None, label: str) -> float:
    if s is None:
        raise UIConversionError("Missing " + label)
    try:
        value = float(s)
    except ValueError as exc:
        raise UIConversionError("Non-numeric " + label + ": " + s) from exc
    if not math.isfinite(value):
        raise UIConversionError("Non-finite " + label)
    return value


def _rect(element: ET.Element | None, label: str) -> dict[str, float] | None:
    if element is None:
        return None
    return {
        axis: _numeric(element.get(key), label + "/" + key)
        for axis, key in (("x", "X"), ("y", "Y"), ("w", "W"), ("h", "H"))
    }


def _parse_control(element: ET.Element, source: str, index: int) -> dict[str, Any]:
    legacy_id, locale = element.get("Id"), element.get("Local")
    if not legacy_id or not locale:
        raise UIConversionError("CONTROL missing Id or Local in %s #%d" % (source, index))
    window = _rect(element.find("WINDOW_POS"), "WINDOW_POS")
    if window is None:
        raise UIConversionError("CONTROL missing WINDOW_POS: " + legacy_id)
    result: dict[str, Any] = {
        "id": legacy_id, "locale": locale, "source": source,
        "index": index, "position": window,
        "align": dict(element.find("WINDOW_ALIGN").attrib) if element.find("WINDOW_ALIGN") is not None else {},
        "change": dict(element.find("WINDOW_CHANGE").attrib) if element.find("WINDOW_CHANGE") is not None else {},
    }
    texture_node = element.find("TEXTURE")
    atlas_node = element.find("TEXTURE_POS")
    if texture_node is not None:
        name = (texture_node.text or "").strip()
        sx = _numeric(texture_node.get("SizeX"), "TEXTURE/SizeX")
        sy = _numeric(texture_node.get("SizeY"), "TEXTURE/SizeY")
        if not name or sx <= 0 or sy <= 0:
            raise UIConversionError("Invalid TEXTURE for " + legacy_id)
        result["texture"] = {"name": name, "width": sx, "height": sy}
        if atlas_node is not None:
            rect = _rect(atlas_node, "TEXTURE_POS")
            assert rect is not None
            result["atlas"] = rect
            # The original InterfaceCfgXml.cpp uses a 0.25-texel offset.
            result["uv"] = {
                "u0": (rect["x"] + 0.25) / sx,
                "v0": (rect["y"] + 0.25) / sy,
                "du": rect["w"] / sx,
                "dv": rect["h"] / sy,
            }
    elif atlas_node is not None:
        raise UIConversionError("TEXTURE_POS without TEXTURE for " + legacy_id)
    return result


def parse_layout(data: bytes, *, encoded: bool, source: str) -> list[dict[str, Any]]:
    if data.startswith(LFS_MAGIC):
        raise UIConversionError("LFS POINTER_ONLY; hydrate actual XML bytes: " + source)
    decoded = decode_xml(data) if encoded else data
    try:
        content = decoded.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise UIConversionError("Invalid decoded UTF-8 in " + source) from exc
    # Some original layouts have standalone C++ // comment lines inside XML.
    content = re.sub(r"(?m)^[ \t]*//[^\r\n]*(?:\r?\n|$)", "", content)
    try:
        root = ET.fromstring(content)
    except ET.ParseError as exc:
        raise UIConversionError("XML structure failure in %s: %s" % (source, exc)) from exc
    if root.tag != "INTERFACE":
        raise UIConversionError("Expected INTERFACE root in " + source)
    return [_parse_control(item, source, i) for i, item in enumerate(root.findall("CONTROL"))]



# Five XML files in this folder belong to the text/localization loader, not
# CListXML::LOAD (see docs/codebase/content-reference/TEXT_RESOURCES.md).
TEXT_RESOURCE_XML = {
    "gameextext.xml", "gameintext.xml", "gameword.xml",
    "launcher.xml", "servertext.xml",
}


def recover_layout(data: bytes, *, encoded: bool, source: str) -> tuple[
    list[dict[str, Any]], list[str], list[str]
]:
    """Salvage complete CONTROL elements from malformed legacy wrapper XML.

    The original client/UI index reports five tolerant XML layouts. Recovery
    is always flagged and NEVER means equivalence of the malformed regions.
    Unmatched or malformed CONTROL blocks become explicit blocking errors.
    """
    try:
        return parse_layout(data, encoded=encoded, source=source), [], []
    except UIConversionError as exc:
        if not str(exc).startswith("XML structure failure"):
            raise
        decoded = decode_xml(data) if encoded else data
        content = decoded.decode("utf-8-sig")
        content = re.sub(r"(?m)^[ \t]*//[^\r\n]*(?:\r?\n|$)", "", content)
        # Some old layouts contain C-style comments, which XML forbids.
        content = re.sub(r"/\*.*?\*/", "", content, flags=re.DOTALL)
        # Use the same tolerant comment exclusion as the existing audited
        # docs/codebase/tools/build_content_reference.py. XML comments often
        # wrap disabled controls and contain invalid triple-dash terminators.
        content = re.sub(r"<!--.*?-->", "", content, flags=re.DOTALL)
        opening_count = len(re.findall(r"<CONTROL\b", content, flags=re.IGNORECASE))
        blocks = list(re.finditer(r"<CONTROL\b[^>]*>.*?</CONTROL\s*>",
                                  content, flags=re.IGNORECASE | re.DOTALL))
        if not blocks:
            raise UIConversionError("No recoverable CONTROL elements: " + source) from exc
        rows: list[dict[str, Any]] = []
        problems: list[str] = []
        warnings = ["Malformed XML wrapper; individual CONTROL recovery used (E2, not full parity)"]
        if opening_count != len(blocks):
            problems.append("CONTROL_STARTS_%d_MATCHED_BLOCKS_%d" % (opening_count, len(blocks)))
        for idx, block in enumerate(blocks):
            fragment = block.group(0)
            try:
                element = ET.fromstring(fragment)
            except ET.ParseError:
                # A bare & not followed by an XML entity is common in titles.
                # Record the repair rather than silently changing user text.
                fixed = re.sub(
                    r"&(?!#\d+;|#x[0-9a-fA-F]+;|[A-Za-z][A-Za-z0-9_.:-]*;)",
                    "&amp;", fragment)
                try:
                    element = ET.fromstring(fixed)
                    warnings.append("Invalid XML entity repaired in CONTROL #%d" % idx)
                except ET.ParseError as inner:
                    problems.append("CONTROL #%d unparsable: %s" % (idx, inner))
                    continue
            try:
                rows.append(_parse_control(element, source, idx))
            except UIConversionError as invalid:
                problems.append("CONTROL #%d invalid: %s" % (idx, invalid))
        return rows, warnings, problems

def build_ui_registry(directory: pathlib.Path, locale: str = "Common") -> dict[str, Any]:
    """Read all XMLList entries; nothing missing is silently considered converted."""
    if not directory.is_dir():
        raise FileNotFoundError(directory)
    files = {p.name.casefold(): p for p in directory.iterdir() if p.is_file()}
    plan = read_xml_list(directory / "XMLList.ini")
    records: list[dict[str, Any]] = []
    sources: list[dict[str, Any]] = []
    problems: list[dict[str, str]] = []
    warnings: list[dict[str, str]] = []
    non_layout: list[str] = []
    loaded: set[str] = set()
    for flag, listed in plan:
        actual = files.get(listed.casefold())
        if actual is None:
            problems.append({"file": listed, "reason": "LISTED_FILE_MISSING"})
            continue
        if actual.name.casefold() in loaded:
            problems.append({"file": listed, "reason": "DUPLICATE_XML_LIST_ENTRY"})
            continue
        loaded.add(actual.name.casefold())
        raw = actual.read_bytes()
        item = {"file": actual.name, "flag": flag, "sha256": hashlib.sha256(raw).hexdigest(),
                "byte_size": len(raw), "state": "BLOCKED"}
        try:
            rows, recovery_warnings, recovery_problems = recover_layout(
                raw, encoded=flag == "ENC", source=actual.name)
            records.extend(rows)
            item.update(
                state="PARTIAL_DECODED_BLOCKED" if recovery_problems else
                      "DECODED_RECOVERED_UNVERIFIED" if recovery_warnings else "DECODED_UNVERIFIED",
                controls=len(rows), warnings=recovery_warnings,
                recovery_blockers=recovery_problems)
            for issue in recovery_warnings:
                warnings.append({"file": actual.name, "reason": issue})
            for issue in recovery_problems:
                problems.append({"file": actual.name, "reason": issue})
        except UIConversionError as exc:
            item["blocker"] = str(exc)
            problems.append({"file": actual.name, "reason": str(exc)})
        sources.append(item)
    for name, actual in sorted(files.items()):
        if actual.suffix.casefold() == ".xml" and name not in loaded:
            if name in TEXT_RESOURCE_XML:
                non_layout.append(actual.name)
            else:
                problems.append({"file": actual.name, "reason": "UNLISTED_XML_REQUIRES_OWNER_REVIEW"})
    merged: dict[str, dict[str, Any]] = {}
    # Match the original language override semantics; preserve all source rows.
    for row in records:
        if row["locale"] == "Common":
            merged[row["id"]] = row
    if locale != "Common":
        for row in records:
            if row["locale"] == locale:
                merged[row["id"]] = row
    return {
        "schema_version": UI_SCHEMA, "locale": locale,
        "decoder_source": "RanSource/Lib_Engine/Common/XMLEncrypt.cpp",
        "status": "DECODED_UNVERIFIED" if not problems else "PARTIAL_BLOCKED",
        "layout_count": len(sources), "control_count": len(records),
        "unique_control_ids": len({r["id"] for r in records}),
        "controls": records, "effective_controls": merged,
        "sources": sources, "blockers": problems,
        "recovery_warnings": warnings, "non_layout_xml": non_layout,
        "evidence": "E3_PARSER_ONLY_NO_RUNTIME_PARITY",
    }


def write_registry(directory: pathlib.Path, target: pathlib.Path, locale: str = "Common") -> dict[str, Any]:
    registry = build_ui_registry(directory, locale)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(registry, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return registry
