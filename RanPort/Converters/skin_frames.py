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
    if not missing:
        return raw, []
    output = bytearray(data)
    for name, rest in missing.items():
        output.extend(token("Frame") + token(name) + b"\x0a\0")
        output.extend(token("FrameTransformMatrix") + b"\x0a\0")
        output.extend(struct.pack("<HI16" + ("f" if width == 4 else "d"), 7, 16, *rest))
        output.extend(b"\x0b\0\x0b\0")
    return bytes(output), list(missing)
