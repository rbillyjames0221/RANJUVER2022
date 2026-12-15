"""Validate glTF 2.0 GLB container, record scene coverage without parity claims.

This is an importer postcondition, NOT a verifier for legacy vertices,
normals, armatures, skin weights, animation interpolation or materials.
Assimp can produce structurally valid but semantically incorrect conversion.
"""
from __future__ import annotations

import json
import pathlib
import struct
from typing import Any

GLB_MAGIC = b"glTF"
JSON_CHUNK = b"JSON"
BIN_CHUNK = b"BIN\x00"
MAX_GLB = 512 * 1024 * 1024


class GLBError(ValueError):
    pass


def inspect_glb(path: pathlib.Path) -> dict[str, Any]:
    byte_count = path.stat().st_size
    if byte_count < 20 or byte_count > MAX_GLB:
        raise GLBError("GLB outside approved length bounds")
    with path.open("rb") as file:
        blob = file.read()
    magic, version, declared = struct.unpack_from("<4sII", blob)
    if magic != GLB_MAGIC or version != 2 or declared != len(blob):
        raise GLBError("GLB magic/version/length validation failed")
    chunks = []
    pos = 12
    while pos < len(blob):
        if pos + 8 > len(blob):
            raise GLBError("Truncated GLB chunk header")
        length, kind = struct.unpack_from("<I4s", blob, pos)
        pos += 8
        if length % 4 or length > len(blob) - pos:
            raise GLBError("Misaligned or truncated GLB chunk")
        chunks.append((kind, blob[pos:pos + length]))
        pos += length
    if not chunks or chunks[0][0] != JSON_CHUNK:
        raise GLBError("First GLB chunk must be JSON")
    try:
        model = json.loads(chunks[0][1].rstrip(b"\0 \r\n\t").decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise GLBError("Invalid GLB JSON") from exc
    if not isinstance(model, dict) or model.get("asset", {}).get("version") != "2.0":
        raise GLBError("Not a glTF 2.0 asset")
    bin_data = next((data for kind, data in chunks[1:] if kind == BIN_CHUNK), b"")
    for index, buffer in enumerate(model.get("buffers", [])):
        if "uri" in buffer:
            raise GLBError("External URI in GLB buffer %d" % index)
        required = buffer.get("byteLength", 0)
        if not isinstance(required, int) or required < 0 or required > len(bin_data):
            raise GLBError("Unbacked BIN buffer %d" % index)
    accessors = model.get("accessors", [])
    meshes = model.get("meshes", [])
    nodes = model.get("nodes", [])
    primitives = sum(len(m.get("primitives", [])) for m in meshes)
    triangles = 0
    for mesh in meshes:
        for part in mesh.get("primitives", []):
            mode = part.get("mode", 4)
            if mode != 4:
                continue
            accessor = part.get("indices")
            if accessor is None or not 0 <= accessor < len(accessors):
                continue
            triangles += accessors[accessor].get("count", 0) // 3
    for node in nodes:
        for child in node.get("children", []):
            if not isinstance(child, int) or not 0 <= child < len(nodes):
                raise GLBError("Invalid node graph reference")
    return {
        "glb_version": version, "bytes": len(blob),
        "node_count": len(nodes), "mesh_count": len(meshes),
        "primitive_count": primitives, "index_triangle_count": triangles,
        "skin_count": len(model.get("skins", [])),
        "animation_count": len(model.get("animations", [])),
        "material_count": len(model.get("materials", [])),
        "texture_count": len(model.get("textures", [])),
        "has_external_uris": any(
            isinstance(img, dict) and isinstance(img.get("uri"), str) and
            not img["uri"].startswith("data:")
            for img in model.get("images", [])
        ),
        "image_uris": [
            img["uri"]
            for img in model.get("images", [])
            if isinstance(img, dict) and isinstance(img.get("uri"), str) and
               not img["uri"].startswith("data:")
        ],
        "not_verified": ["vertex_equivalence", "coordinate_handedness", "units",
                         "UV_semantics", "bone_weights", "inverse_bind",
                         "animation_events", "blend_modes", "material_mapping"],
        "evidence": "E2_STRUCTURAL_GLB_ONLY",
    }
