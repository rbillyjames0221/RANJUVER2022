"""Restore missing binary X joint frames from explicit SkinWeights offsets.

Some RAN skins store only the skeleton reference in CPS. Assimp cannot export
weights with no corresponding scene nodes. For the intermediate mesh use the
inverse of each original per-joint offset as a flat bind frame. Final character
assembly still requires a real named skeleton and checks every rest transform.
"""
import math
import struct
from .skin_piece import PieceError
from .x_compression import decompress_x
from .x_skeleton import _tokens_binary, MAX_INPUT_BYTES, MAX_FRAMES


def inverse_bind(matrix):
    if len(matrix) != 16 or not all(math.isfinite(x) for x in matrix):
        raise PieceError("Invalid bind matrix")
    if any(abs(matrix[i]) > 1e-5 for i in (3, 7, 11)) or abs(matrix[15] - 1) > 1e-5:
        raise PieceError("Non-affine bind matrix")
    a = [list(matrix[i*4:i*4+4]) + [float(i == j) for j in range(4)] for i in range(4)]
    for col in range(4):
        pivot = max(range(col, 4), key=lambda i: abs(a[i][col]))
        a[col], a[pivot] = a[pivot], a[col]
        denom = a[col][col]
        if abs(denom) < 1e-9:
            raise PieceError("Singular joint bind")
        a[col] = [x / denom for x in a[col]]
        for i in range(4):
            if i != col:
                factor = a[i][col]
                a[i] = [x - factor*y for x, y in zip(a[i], a[col])]
    result = [x for row in a for x in row[4:]]
    if not all(math.isfinite(x) and abs(x) < 1e8 for x in result):
        raise PieceError("Unstable bind matrix")
    return result


def token(name):
    data = name.encode("latin-1")
    if not data or len(data) > 1024 or b"\0" in data:
        raise PieceError("Malformed joint name")
    return struct.pack("<HI", 1, len(data)) + data



def expand_declarations(data, tokens):
    """Expand D3DDECLTYPE_FLOAT3 NORMAL0 and FLOAT2 TEXCOORD0 for Assimp."""
    if data[12:16] != b"0032":
        return data
    marker = token("DeclData") + b"\x0a\0"
    if marker not in data:
        return data
    edits = []
    mesh = None
    depth = 0
    for i, item in enumerate(tokens):
        if item == ("symbol", "}"):
            if mesh and depth == mesh["depth"]:
                mesh = None
            depth -= 1
        if item == ("symbol", "{"):
            depth += 1
            named = i >= 2 and tokens[i-2] == ("name", "Mesh") and tokens[i-1][0] == "name"
            if (named or (i and tokens[i-1] == ("name", "Mesh"))) and i+1 < len(tokens) and tokens[i+1][0]=="number":
                mesh = {"depth":depth, "start":i+1, "explicit":False}
        if not mesh or depth != mesh["depth"]:
            continue
        if item in (("name","MeshNormals"), ("name","MeshTextureCoords")):
            mesh["explicit"] = True
        if item != ("name","DeclData") or mesh["explicit"]:
            continue
        if [v for k,v in tokens[i+2:i+11] if k=="number"] != [2,2,0,3,0,1,0,5,0]:
            continue
        start = mesh["start"]
        n = tokens[start][1]
        if type(n) is not int or n < 1 or n > 200000 or tokens[i+11] != ("number",5*n):
            raise PieceError("Mismatched D3D declaration vertex count")
        pos = start + 1 + n*3
        if pos >= i or tokens[pos][0] != "number":
            raise PieceError("Missing mesh face list")
        count = tokens[pos][1]
        if type(count) is not int or not 0 < count <= 500000:
            raise PieceError("Invalid face count")
        face_data = [count]
        pos += 1
        for _ in range(count):
            if pos >= i or tokens[pos] != ("number",3):
                raise PieceError("Expected triangular mesh")
            face = [v for k,v in tokens[pos+1:pos+4] if k=="number" and type(v) is int and v < n]
            if len(face) != 3:
                raise PieceError("Bad declaration face indices")
            face_data.extend([3, *face])
            pos += 4
        words = [v for k,v in tokens[i+2:i+12+5*n] if k=="number" and type(v) is int]
        if len(words) != 10 + n*5:
            raise PieceError("Truncated declaration")
        binary = struct.pack("<%dI" % len(words), *words)
        old = marker + struct.pack("<HI",6,len(words)) + binary + b"\x0b\0"
        at = data.find(old)
        if at < 0 or data.find(old, at+1) != -1:
            raise PieceError("Ambiguous declaration byte range")
        normals, uvs = bytearray(), bytearray()
        for offset in range(40,len(binary),20):
            if not all(math.isfinite(x) for x in struct.unpack_from("<5f",binary,offset)):
                raise PieceError("Invalid vertex data")
            normals.extend(binary[offset:offset+12])
            uvs.extend(binary[offset+12:offset+20])
        header = struct.pack("<HHI",10,3,n)
        new = token("MeshNormals") + header + struct.pack("<HI",7,n*3) + normals
        new += struct.pack("<HI%dI" % len(face_data),6,len(face_data),*face_data) + b"\x0b\0"
        new += token("MeshTextureCoords") + header + struct.pack("<HI",7,n*2) + uvs + b"\x0b\0"
        edits.append((at, at+len(old), new))
    for start,end,replacement in reversed(edits):
        data = data[:start] + replacement + data[end:]
    return data


def complete_frames(raw, rig_names=None):
    if raw[8:12] not in (b"bin ", b"bzip"):
        return raw, []
    data = decompress_x(raw, MAX_INPUT_BYTES) if raw[8:12] == b"bzip" else raw
    width = 4 if data[12:16] == b"0032" else 8
    tokens = _tokens_binary(data[16:], width)
    frames = {tokens[i+1][1] for i, t in enumerate(tokens[:-2]) if t == ("name", "Frame")
              and tokens[i+1][0] == "name" and tokens[i+2] == ("symbol", "{")}
    missing = {}
    for i, tok in enumerate(tokens[:-5]):
        if tok != ("name", "SkinWeights") or tokens[i+1] != ("symbol", "{") or tokens[i+2][0] != "string":
            continue
        name = tokens[i+2][1]
        if name in frames:
            continue
        if rig_names is not None and name not in rig_names:
            raise PieceError("Skin references a joint absent from CPS skeleton: " + name)
        if tokens[i+3] != ("symbol", ";") or tokens[i+4][0] != "number":
            raise PieceError("Invalid SkinWeights header")
        size = tokens[i+4][1]
        if not isinstance(size, int) or size > 1000000:
            raise PieceError("Invalid SkinWeights count")
        offset = i + 5 + 2 * size
        if offset + 16 >= len(tokens) or tokens[offset + 16] != ("symbol", "}"):
            raise PieceError("Invalid SkinWeights layout")
        matrix = [v for k, v in tokens[offset:offset+16] if k == "number"]
        rest = inverse_bind(matrix)
        if name in missing and any(abs(a-b) > 1e-4 for a,b in zip(missing[name], rest)):
            raise PieceError("Inconsistent offset matrices across meshes for " + name)
        missing[name] = rest
        if len(missing) > MAX_FRAMES:
            raise PieceError("Too many missing joints")
    expanded = expand_declarations(data, tokens)
    if not missing:
        return (raw if expanded is data else expanded), []
    output = bytearray(expanded)
    for name, rest in missing.items():
        output.extend(token("Frame") + token(name) + b"\x0a\0")
        output.extend(token("FrameTransformMatrix") + b"\x0a\0")
        output.extend(struct.pack("<HI16" + ("f" if width == 4 else "d"), 7, 16, *rest))
        output.extend(b"\x0b\0\x0b\0")
    return bytes(output), list(missing)


def is_rigid_binary(raw):
    """An exported mesh without a skin is acceptable only for an unweighted source."""
    if raw[8:12] not in (b"bin ", b"bzip"):
        return False
    data = decompress_x(raw, MAX_INPUT_BYTES) if raw[8:12] == b"bzip" else raw
    tokens = _tokens_binary(data[16:], 4 if data[12:16] == b"0032" else 8)
    has_mesh = False
    for i, item in enumerate(tokens):
        if i and tokens[i-1] == ("name", "template"):
            continue
        if item == ("name", "SkinWeights"):
            return False
        if item == ("name", "Mesh"):
            has_mesh = True
    return has_mesh
