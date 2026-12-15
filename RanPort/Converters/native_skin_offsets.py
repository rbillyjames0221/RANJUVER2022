"""Read original per-mesh SkinWeights offset matrices without retargeting them."""
from .material_slots import _parse_mesh
from .skin_piece import PieceError
from .x_skeleton import _converted_matrix


def offsets(raw, container):
    _, tokens, blocks, mesh = _parse_mesh(raw, container)
    result = {}
    for index in mesh["children"]:
        block = blocks[index]
        if tokens[block["start"] - 1] != ("name", "SkinWeights"):
            continue
        body = tokens[block["start"] + 1:block["end"]]
        if not body or body[0][0] != "string":
            raise PieceError("Missing SkinWeights joint name")
        bone = body[0][1]
        numbers = [v for k, v in body[1:] if k == "number"]
        if not numbers or type(numbers[0]) is not int or not 0 < numbers[0] <= 1000000:
            raise PieceError("Invalid SkinWeights influence count")
        count = numbers[0]
        if len(numbers) != 1 + count * 2 + 16 or bone in result:
            raise PieceError("Truncated or duplicate native SkinWeights")
        result[bone] = _converted_matrix(numbers[-16:], 1.0)
    if not result:
        raise PieceError("Original mask has no SkinWeights offsets")
    return result
