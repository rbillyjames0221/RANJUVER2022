"""Bounded original WLD navigation cells, including the saved neighbor graph.

Sources: Common/SerialFile.cpp GetfTell/SetOffSet, NaviMesh/NavigationSaveLoad.cpp,
NaviMesh/line2d.h, plane.h and navigationcell.h. CSerialFile section marks are
relative to the body AFTER the 132-byte file header, not absolute file offsets.
This decodes the navigation section only; it does not claim complete WLD parsing
or parity with the original pathfinding algorithm and server movement rules.
"""
from __future__ import annotations

import argparse
import base64
from collections import Counter
import hashlib
import json
import math
from pathlib import Path
import struct
import zlib

from .bytecrypt import OriginalByteCrypt
from .world_metadata import HEADER_SIZE, WorldDecodeError, decode_wld

CELL_BYTES = 188
LINE_BYTES = 28  # six FLOATs, one native bool, three ABI padding bytes
MAX_VERTICES = 1_000_000
MAX_CELLS = 500_000
MAX_SECTION_BYTES = 160 * 1024 * 1024


class NavigationDecodeError(WorldDecodeError):
    def __init__(self, code: str, **diagnostics):
        self.code = code
        self.diagnostics = diagnostics
        # Keep a stable machine-readable code. Detailed source coordinates
        # remain a separate JSON object rather than a lossy error string.
        suffix = ""
        if "cell_index" in diagnostics:
            suffix = f" (cell {diagnostics['cell_index']}"
            offset = diagnostics.get("record_file_offset", diagnostics.get("link_file_offset"))
            suffix += f", file offset {offset})" if offset is not None else ")"
        super().__init__(code + suffix)


class _Reader:
    def __init__(self, body: bytes, start: int, limit: int):
        self.data, self.position, self.limit = body, start, limit

    def take(self, count: int) -> bytes:
        if count < 0 or self.position + count > self.limit:
            raise NavigationDecodeError("NAVI_TRUNCATED_OR_CROSSES_NEXT_SECTION",
                                        body_offset=self.position, file_offset=self.position + HEADER_SIZE,
                                        requested_bytes=count, limit_body_offset=self.limit)
        result = self.data[self.position:self.position + count]
        self.position += count
        return result

    def u32(self) -> int:
        return struct.unpack("<I", self.take(4))[0]


def _finite(values, label, **context):
    if not all(math.isfinite(value) for value in values):
        raise NavigationDecodeError("NAVI_NONFINITE_" + label, **context)


def cell_geometry(points):
    """Classify exact stored vertices without relabeling verticals as zero area.

    The original loader accepts all these orientations. Its column tests
    assume clockwise XZ winding; CheckIntegrity flags low/negative normal Y,
    and FindPath uses a special height fallback. That behavior has not been
    ported, so only positive projected area passes the runtime importer.
    """
    a = [points[1][i] - points[0][i] for i in range(3)]
    b = [points[2][i] - points[0][i] for i in range(3)]
    cross = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
    _finite(cross, "COMPUTED_CROSS")
    magnitude = math.hypot(*cross)
    classification = ("ZERO_AREA_3D" if magnitude == 0.0 else "VERTICAL_HEIGHTFIELD" if cross[1] == 0.0
                      else "REVERSED_HEIGHTFIELD_WINDING" if cross[1] < 0.0 else "UPWARD_HEIGHTFIELD")
    return dict(classification=classification, cross_product=cross, area_3d=magnitude * 0.5,
                projected_signed_double_area=cross[1],
                computed_unit_normal=[v / magnitude for v in cross] if magnitude else None)


def _payload_evidence(payload):
    return dict(encoding="zlib+base64", byte_stream="DECODED_WLD_NAVIGATION_PAYLOAD",
                bytes=len(payload), sha256=hashlib.sha256(payload).hexdigest(),
                data=base64.b64encode(zlib.compress(payload, 6)).decode("ascii"))


def decode_navigation(raw: bytes, source: str = "<bytes>") -> dict:
    """Strict runtime candidate: reject any unsupported original cell/graph."""
    return _decode_navigation(raw, source, audit_only=False)


def audit_navigation(raw: bytes, source: str = "<bytes>") -> dict:
    """Preserve a structurally valid original graph, including nonwalkable cells.

    Its AUDIT_ONLY status is never accepted by the runtime importer, even if
    the graph would also pass strict decoding. Only the orientation gate is
    relaxed; counts, active floats, source caches, topology and bounds retain
    the exact strict checks. No cell is removed, rewound, expanded or repaired.
    """
    return _decode_navigation(raw, source, audit_only=True)


def _decode_navigation(raw: bytes, source: str, *, audit_only: bool) -> dict:
    header = decode_wld(raw, source)
    if "section_marks" not in header:
        raise NavigationDecodeError("NAVI_UNSUPPORTED_WLD_HEADER")
    body = raw[HEADER_SIZE:]
    if header["world_version"] >= 0x0200:
        body = OriginalByteCrypt().decode("WLD", body)
    marks = header["section_marks"]
    start = marks["navi"]
    if start < 156 or start + 4 > len(body):
        raise NavigationDecodeError("NAVI_SECTION_MARK_OUT_OF_BOUNDS")
    following = [mark for name, mark in marks.items() if name != "navi" and mark > start]
    if any(mark > len(body) for mark in following):
        raise NavigationDecodeError("NAVI_NEXT_SECTION_MARK_OUT_OF_BOUNDS")
    limit = min([len(body), start + MAX_SECTION_BYTES, *following])
    reader = _Reader(body, start, limit)
    present = reader.u32()
    if present not in (0, 1):
        raise NavigationDecodeError("NAVI_PRESENCE_BOOL_INVALID")
    result = dict(schema_version=1, source_path=source.replace("\\", "/"),
        source_sha256=hashlib.sha256(raw).hexdigest(), source_bytes=len(raw),
        world_version=header["world_version"], source_was_modified=False,
        original_runtime_parity_verified=False, section_mark_origin="AFTER_132_BYTE_HEADER",
        section_body_offset=start, section_file_offset=start + HEADER_SIZE,
        section_scope="Native presence BOOL and NavigationMesh::SaveFile payload",
        next_mark_body_offset=min(following) if following else None,
        unit_scale=0.1, coordinate_conversion="[x * 0.1, y * 0.1, -z * 0.1]",
        present=bool(present), vertices=[], triangles=[], cell_ids=[], links=[])
    if not present:
        result.update(status="NATIVE_WORLD_NAVIGATION_AUDIT_ONLY" if audit_only else "NATIVE_WORLD_NAVIGATION_ABSENT", section_bytes=4,
                      section_end_file_offset=start + HEADER_SIZE + 4,
                      following_wld_bytes_not_decoded=len(body) - reader.position,
                      unparsed_bytes_before_next_mark=(min(following) - reader.position) if following else None,
                      section_sha256=hashlib.sha256(body[start:reader.position]).hexdigest(),
                      section_hash_scope="DECODED_WLD_NAVIGATION_PAYLOAD",
                      strict_runtime_validation_passed=True, cell_classifications={}, orientation_issue_count=0,
                      runtime_navigation_eligible=False)
        if audit_only:
            result.update(orientation_issues=[], native_payload=_payload_evidence(body[start:reader.position]))
        return result
    vertex_count = reader.u32()
    if not 0 < vertex_count <= MAX_VERTICES:
        raise NavigationDecodeError("NAVI_VERTEX_COUNT_OUT_OF_BOUNDS")
    vertex_offset = reader.position
    vertices = list(struct.iter_unpack("<3f", reader.take(vertex_count * 12)))
    for index, vertex in enumerate(vertices):
        _finite(vertex, "VERTEX", vertex_index=index,
                body_offset=vertex_offset + index * 12, file_offset=vertex_offset + index * 12 + HEADER_SIZE)
    cell_count = reader.u32()
    if not 0 < cell_count <= MAX_CELLS or cell_count * (CELL_BYTES + 12) > reader.limit - reader.position:
        raise NavigationDecodeError("NAVI_CELL_COUNT_OUT_OF_BOUNDS")
    triangles, identifiers, orientation_issues = [], [], []
    classifications = Counter()
    center_error = 0.0
    cached_normal_flags = {0: 0, 1: 0}
    for index in range(cell_count):
        record_offset = reader.position
        record = reader.take(CELL_BYTES)
        identifier, *triangle = struct.unpack_from("<4I", record)
        context = dict(cell_index=index, native_cell_id=identifier, record_body_offset=record_offset,
                       record_file_offset=record_offset + HEADER_SIZE, triangle=triangle,
                       record_sha256=hashlib.sha256(record).hexdigest())
        if identifier != index:
            raise NavigationDecodeError("NAVI_CELL_ID_NOT_NATIVE_ARRAY_INDEX", **context)
        if max(triangle) >= vertex_count or len(set(triangle)) != 3:
            raise NavigationDecodeError("NAVI_TRIANGLE_INDEX_INVALID", **context)
        points = [vertices[value] for value in triangle]
        geometry = cell_geometry(points)
        classifications[geometry["classification"]] += 1
        if geometry["classification"] != "UPWARD_HEIGHTFIELD":
            plane_normal = struct.unpack_from("<3f", record, 16 + 3 * LINE_BYTES)
            # Preserve evidence without emitting NaN/Infinity into JSON.
            normal = plane_normal if all(math.isfinite(v) for v in plane_normal) else None
            issue = dict(**context, **geometry, vertices=points, saved_plane_normal=normal,
                         raw_record_hex=record.hex(), original_loader_rejects_orientation=False,
                         runtime_navigation_eligible=False)
            if not audit_only:
                raise NavigationDecodeError("NAVI_" + geometry["classification"], **issue)
            orientation_issues.append(dict(code="NAVI_" + geometry["classification"], **issue))
        for side in range(3):
            offset = 16 + side * LINE_BYTES
            line = struct.unpack_from("<6f", record, offset)
            flag = record[offset + 24]
            if flag not in (0, 1):
                raise NavigationDecodeError("NAVI_CACHED_NORMAL_BOOL_INVALID", **context, side=side, raw_flag=flag)
            cached_normal_flags[flag] += 1
            _finite(line if flag else line[:4], "LINE", **context, side=side)
            expected = (points[side][0], points[side][2],
                        points[(side + 1) % 3][0], points[(side + 1) % 3][2])
            if line[:4] != expected:
                raise NavigationDecodeError("NAVI_SAVED_EDGE_VERTEX_MISMATCH", **context, side=side,
                                            saved_edge=line[:4], expected_edge=expected)
        # Plane (7 FLOATs), center (3), three wall midpoints (9), wall distances (3).
        derived = struct.unpack_from("<22f", record, 16 + 3 * LINE_BYTES)
        _finite(derived, "CELL_GEOMETRY", **context)
        for axis in range(3):
            expected = sum(point[axis] for point in points) / 3.0
            error = abs(derived[7 + axis] - expected)
            # Original operations round to float32 after addition/division.
            if error > max(0.001, max(abs(point[axis]) for point in points) * 1e-6):
                raise NavigationDecodeError("NAVI_SAVED_CELL_CENTER_MISMATCH", **context, axis=axis,
                                            saved=derived[7 + axis], computed=expected, error=error)
            center_error = max(center_error, error)
        triangles.append(triangle)
        identifiers.append(identifier)
    links = []
    for index in range(cell_count):
        row = []
        for side in range(3):
            link_offset = reader.position
            flag = reader.u32()
            if flag not in (0, 1):
                raise NavigationDecodeError("NAVI_LINK_BOOL_INVALID", cell_index=index, side=side,
                                            link_body_offset=link_offset, link_file_offset=link_offset + HEADER_SIZE)
            neighbor = reader.u32() if flag else -1
            if neighbor >= cell_count or neighbor == index:
                raise NavigationDecodeError("NAVI_LINK_ID_INVALID", cell_index=index, side=side, neighbor=neighbor,
                                            link_body_offset=link_offset, link_file_offset=link_offset + HEADER_SIZE)
            row.append(neighbor)
        links.append(row)
    edges = {}
    for cell, triangle in enumerate(triangles):
        for side in range(3):
            key = tuple(sorted((vertices[triangle[side]], vertices[triangle[(side + 1) % 3]])))
            owners = edges.setdefault(key, [])
            owners.append((cell, side))
            if len(owners) > 2:
                raise NavigationDecodeError("NAVI_NONMANIFOLD_GEOMETRIC_EDGE", edge=key, owners=owners)
    boundary_edges = interior_edges = 0
    for owners in edges.values():
        if len(owners) == 1:
            boundary_edges += 1
        else:
            interior_edges += 1
        for cell, side in owners:
            neighbor = -1 if len(owners) == 1 else owners[0 if owners[0][0] != cell else 1][0]
            if links[cell][side] != neighbor:
                raise NavigationDecodeError("NAVI_SAVED_LINK_GEOMETRY_MISMATCH", cell_index=cell, side=side,
                                            saved_neighbor=links[cell][side], expected_neighbor=neighbor)
    # Count components of the original graph, including isolated cells.
    visited, components = set(), 0
    for cell in range(cell_count):
        if cell in visited:
            continue
        components += 1
        pending = [cell]
        visited.add(cell)
        while pending:
            for neighbor in links[pending.pop()]:
                if neighbor >= 0 and neighbor not in visited:
                    visited.add(neighbor)
                    pending.append(neighbor)
    consumed = reader.position - start
    result.update(status="NATIVE_WORLD_NAVIGATION_AUDIT_ONLY" if audit_only else "NATIVE_WORLD_NAVIGATION_DECODED", vertices=vertices,
        triangles=triangles, cell_ids=identifiers, links=links,
        section_bytes=consumed, section_end_file_offset=reader.position + HEADER_SIZE,
        section_sha256=hashlib.sha256(body[start:reader.position]).hexdigest(),
        section_hash_scope="DECODED_WLD_NAVIGATION_PAYLOAD",
        following_wld_bytes_not_decoded=len(body) - reader.position,
        unparsed_bytes_before_next_mark=(min(following) - reader.position) if following else None,
        runtime_navigation_eligible=not audit_only,
        strict_runtime_validation_passed=not orientation_issues,
        cell_classifications=dict(classifications), orientation_issue_count=len(orientation_issues),
        topology=dict(vertex_count=vertex_count, cell_count=cell_count,
            directed_links=interior_edges * 2, interior_edges=interior_edges,
            boundary_edges=boundary_edges, connected_components=components,
            geometric_edges_match_all_saved_links=True,
            cell_record_bytes=CELL_BYTES, line_record_bytes=LINE_BYTES,
            plane_record_bytes=28, cached_normal_flags=cached_normal_flags,
            maximum_source_center_rounding_error=center_error))
    if audit_only:
        result["orientation_issues"] = orientation_issues
        # Preserve every serialized bit, including unused caches, plane data,
        # ABI padding and BOOL/link framing. For WLD>=0200 this is the decoded
        # byte stream, whose original version/mode and whole-source hash are
        # separately recorded. The substitution is position independent.
        payload = body[start:reader.position]
        result["native_payload"] = _payload_evidence(payload)
    return result


def decode_world(raw: bytes, source: str = "<bytes>") -> dict:
    """Corpus entry retaining header metadata and explicit incomplete sections."""
    header = decode_wld(raw, source)
    if "section_marks" not in header:
        return header
    try:
        navigation = decode_navigation(raw, source)
    except NavigationDecodeError as exc:
        header.update(status="WLD_HEADER_EXTRACTED_NAVIGATION_BLOCKED", navigation_blocker=str(exc),
                      navigation_diagnostics=exc.diagnostics)
        return header
    header.update(status="WLD_HEADER_AND_NATIVE_NAVIGATION_EXTRACTED_REMAINDER_BLOCKED",
                  navigation=navigation,
                  reason="Navigation section decoded; complete WLD objects, lighting, weather, gates and collision remain unconverted")
    return header


def build_catalog(client: Path, output: Path, do_fetch=False, *, audit=False) -> dict:
    # Local imports keep the corpus dispatch and standalone decoder acyclic.
    from .corpus import safe_file, source_for
    from .game_catalog import fetch
    from .pipeline import pointer
    import subprocess

    client, output = client.resolve(), output.resolve()
    if output.is_relative_to(client) or client.is_relative_to(output):
        raise ValueError("Navigation output must be separate from original inputs")
    if output.is_symlink() or any(p.is_symlink() for p in output.parents):
        raise ValueError("Unsafe navigation output")
    paths = sorted(p.relative_to(client) for p in (client / "data/map").iterdir()
                   if p.suffix.casefold() == ".wld" and safe_file(client, p))
    if not 0 < len(paths) <= 128:
        raise ValueError("Original world count outside the 1..128 catalog budget")
    sizes = [pointer(client / path) for path in paths]
    expected_bytes = sum(mark["declared_size"] if mark else (client / path).stat().st_size
                         for path, mark in zip(paths, sizes))
    if expected_bytes > 768 * 1024 * 1024:
        raise ValueError("Original world sources exceed the 768 MiB catalog budget")
    if do_fetch:
        fetch(client, paths)
    objects = Path(subprocess.check_output(["git", "rev-parse", "--git-common-dir"], text=True).strip()) / "lfs/objects"
    output.mkdir(parents=True, exist_ok=True)
    rows, blocked = [], []
    for path in paths:
        source, sha, _ = source_for(client, path, None, objects)
        try:
            if source is None:
                raise ValueError("Missing verified original LFS object")
            decoder = audit_navigation if audit else decode_navigation
            data = decoder(source.read_bytes(), path.as_posix())
            name = path.name + (".navigation.audit.json" if audit else ".navigation.json")
            destination = output / name
            if destination.is_symlink():
                raise ValueError("Unsafe navigation output file")
            destination.write_text(json.dumps(data, separators=(",", ":"), allow_nan=False) + "\n", encoding="utf-8")
            row = {key: value for key, value in data.items() if key not in
                   {"vertices", "triangles", "cell_ids", "links", "native_payload", "orientation_issues"}}
            row["data"] = name
            rows.append(row)
            print("NATIVE_NAVIGATION_SOURCE", path.name, data["status"], flush=True)
        except (ValueError, OSError) as exc:
            blocked.append(dict(source_path=path.as_posix(), source_sha256=sha, reason=str(exc),
                                diagnostics=getattr(exc, "diagnostics", {})))
    report = dict(schema_version=1, source_count=len(paths), source_bytes=expected_bytes,
        mode="AUDIT_ONLY" if audit else "STRICT_RUNTIME_CANDIDATE",
        decoded_count=len(rows), native_cell_count=sum(row.get("topology", {}).get("cell_count", 0) for row in rows),
        strict_runtime_valid_source_count=sum(row.get("strict_runtime_validation_passed", False) for row in rows),
        navigation_present_source_count=sum(row.get("present") is True for row in rows),
        navigation_absent_source_count=sum(row.get("present") is False for row in rows),
        runtime_orientation_blocked_source_count=(sum(row.get("orientation_issue_count", 0) > 0 for row in rows)
            + sum(bool(row.get("diagnostics", {}).get("classification")) for row in blocked)),
        rows=rows, blocked=blocked, original_runtime_parity_verified=False,
        scope="Original navigation sections only; geometry and live server movement are separate acceptance gates")
    target = output / ("navigation_audit_catalog.json" if audit else "navigation_catalog.json")
    if target.is_symlink():
        raise ValueError("Unsafe navigation catalog output")
    target.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sources = parser.add_mutually_exclusive_group(required=True)
    sources.add_argument("--source", type=Path)
    sources.add_argument("--client-root", type=Path, help="Decode all original data/map/*.wld navigation sections")
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--fetch", action="store_true", help="Hydrate exact catalog inputs into the LFS object cache")
    parser.add_argument("--audit", action="store_true", help="Preserve complete original graphs with orientation diagnostics; output is never runtime-importable")
    args = parser.parse_args(argv)
    if args.client_root:
        report = build_catalog(args.client_root, args.out, args.fetch, audit=args.audit)
        print(json.dumps({key: value for key, value in report.items() if key not in {"rows", "blocked"}}, indent=2))
        return 2 if report["blocked"] else 0
    if args.source.resolve() == args.out.resolve():
        parser.error("Navigation output must not overwrite the original source")
    if args.out.is_symlink() or any(parent.is_symlink() for parent in args.out.parents):
        parser.error("Unsafe navigation output path")
    result = (audit_navigation if args.audit else decode_navigation)(args.source.read_bytes(), args.source.as_posix())
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps({key: value for key, value in result.items()
                      if key not in {"vertices", "triangles", "cell_ids", "links", "orientation_issues", "native_payload"}}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
