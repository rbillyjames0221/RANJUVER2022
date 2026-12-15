"""Expand native binary-X NORMAL/COLOR/TEXCOORD declarations for Assimp.

D3DX stores a VertexElement as Type, Method, Usage, UsageIndex. DeclData's
DWORD stream contains per-vertex data in that declaration order. This decoder
copies the original float bits into standard X mesh blocks before import; it
never synthesizes normals or UVs. Unsupported declarations remain untouched.
"""
import math
import struct

from .material_slots import _parse_mesh
from .skin_frames import token
from .skin_piece import PieceError


SUPPORTED = {(2, 0, 3, 0): ("MeshNormals", 3),
             (3, 0, 10, 0): ("MeshVertexColors", 4),
             (1, 0, 5, 0): ("MeshTextureCoords", 2)}


def expand_decldata(raw, container):
    if not container or raw[8:12] not in (b"bin ", b"bzip") or raw[12:16] != b"0032":
        return raw, []
    spans = {}
    data, tokens, blocks, mesh = _parse_mesh(raw, container, spans)
    children = {tokens[blocks[j]["start"] - 1][1]: blocks[j] for j in mesh["children"]
                if tokens[blocks[j]["start"] - 1][0] == "name"}
    if "DeclData" not in children:
        return raw, []
    decl = children["DeclData"]
    body = tokens[decl["start"] + 1:decl["end"]]
    if any(k != "number" and (k != "symbol" or v not in (";", ",")) for k, v in body):
        raise PieceError("Unexpected X declaration field")
    words = [v for k, v in body if k == "number"]
    if not words or any(type(v) is not int or not 0 <= v <= 0xffffffff for v in words):
        raise PieceError("Invalid X declaration DWORD stream")
    elements = words[0]
    if not 1 <= elements <= 64 or len(words) < 2 + 4 * elements:
        raise PieceError("Truncated X vertex declaration")
    descriptors = [tuple(words[1 + i * 4:5 + i * 4]) for i in range(elements)]
    if any(d not in SUPPORTED for d in descriptors):
        return raw, []
    if len(set(descriptors)) != len(descriptors):
        raise PieceError("Duplicate X vertex declaration semantic")
    if any(SUPPORTED[d][0] in children for d in descriptors):
        raise PieceError("Conflicting explicit and declared vertex attributes")
    first_child = min(blocks[j]["start"] for j in mesh["children"])
    numbers = [v for k, v in tokens[mesh["start"] + 1:first_child - 1] if k == "number"]
    if not numbers or type(numbers[0]) is not int or not 0 < numbers[0] <= 200000:
        raise PieceError("Invalid declaration mesh vertex count")
    count = numbers[0]
    cursor = 1 + count * 3
    if cursor >= len(numbers) or any(not math.isfinite(v) for v in numbers[1:cursor]):
        raise PieceError("Truncated declaration mesh vertices")
    faces = numbers[cursor]
    if type(faces) is not int or not 0 < faces <= 500000:
        raise PieceError("Invalid declaration mesh face count")
    face_data = [faces]
    cursor += 1
    for _ in range(faces):
        if cursor >= len(numbers) or type(numbers[cursor]) is not int or not 3 <= numbers[cursor] <= 64:
            raise PieceError("Invalid declaration mesh polygon")
        corners = numbers[cursor]
        indices = numbers[cursor + 1:cursor + 1 + corners]
        if len(indices) != corners or any(type(v) is not int or not 0 <= v < count for v in indices):
            raise PieceError("Invalid declaration mesh face indices")
        face_data.extend([corners, *indices])
        cursor += 1 + corners
    if cursor != len(numbers):
        raise PieceError("Unexpected declaration mesh numbers")
    stride = sum(SUPPORTED[d][1] for d in descriptors)
    header_words = 2 + 4 * elements
    if words[header_words - 1] != stride * count or len(words) != header_words + stride * count:
        raise PieceError("Mismatched X declaration vertex count")
    binary = struct.pack("<%dI" % (stride * count), *words[header_words:])
    if not all(math.isfinite(v) for v in struct.unpack("<%df" % (stride * count), binary)):
        raise PieceError("Nonfinite X declared vertex attribute")
    result, offset, attributes = bytearray(), 0, []
    for descriptor in descriptors:
        name, width = SUPPORTED[descriptor]
        values = b"".join(binary[(v * stride + offset) * 4:(v * stride + offset + width) * 4] for v in range(count))
        result.extend(token(name) + struct.pack("<HHI", 10, 3, count))
        if name == "MeshVertexColors":
            for v in range(count):
                result.extend(struct.pack("<HIHI", 3, v, 7, 4))
                result.extend(values[v * 16:(v + 1) * 16])
        else:
            result.extend(struct.pack("<HI", 7, count * width) + values)
        if name == "MeshNormals":
            result.extend(struct.pack("<HI%dI" % len(face_data), 6, len(face_data), *face_data))
        result.extend(b"\x0b\0")
        offset += width
        attributes.append(name)
    start, end = 16 + spans[decl["start"] - 1], 18 + spans[decl["end"]]
    return data[:start] + bytes(result) + data[end:], [dict(mesh=container, vertices=count,
        attributes=attributes, declaration=descriptors, source_words=stride * count)]
