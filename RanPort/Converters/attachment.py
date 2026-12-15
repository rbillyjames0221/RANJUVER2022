"""Read native accessory links, their independent rigs and attached skin pieces.

Layouts follow DxAttBoneLinkSaveLoad, DxAttBoneDataSaveLoad, DxSkinPieceSaveLoad,
DxUserSlot and DxSkinMeshContainer9 in RanSource/Lib_Engine/Meshs. Coordinates
and angles remain in source space. A decoded reference is not a loaded asset.
"""
import hashlib
from pathlib import PurePosixPath

from . import skin_piece
from .character_config import Reader, serial
from .skin_piece import PieceError


def _open(raw, source, kind, versions, cipher):
    if len(raw) > 16 * 1024 * 1024:
        raise PieceError("Oversized attachment")
    file_id, version, c = serial(raw, b"default", "CONTAINER", cipher)
    if version not in versions:
        raise PieceError("Unsupported %s version %04x" % (kind, version))
    return c, {"source": source, "sha256": hashlib.sha256(raw).hexdigest(),
               "file_id": file_id, "version": version, "original_parity_verified": False}


def _finish(out, c, kind):
    tail = c.data[c.pos:]
    out["tail_bytes"] = len(tail)
    out["tail_hex"] = tail.hex()
    out["status"] = kind + ("_PREFIX_ONLY" if tail else "_METADATA_DECODED")
    return out


def _affine(c):
    translation, rotation, scale = c.floats(3), c.floats(3), c.floats(3)
    # All five native loaders take the absolute value of each scale component.
    return {"translation": translation, "rotation": rotation,
            "signed_scale": scale, "scale": list(map(abs, scale))}


def _slot(value, version):
    # DxPieceDefine.cpp maps unknown values to PIECE_SIZE (26).
    if version >= 0x201:
        return value if value < 26 else 26
    first_shifted = 11 if version == 0x200 else 10
    return value if value < first_shifted else min(26, value + 17 - first_shifted)


def decode_abl(raw, source="", cipher=None):
    c, out = _open(raw, source, "ABL", (0x100, 0x101, 0x102, 0x200, 0x201), cipher)
    ver = out["version"]
    # Some original 0100 links start directly with the ABF name and omit
    # the scale fields. Identify this variant without reinterpreting damaged
    # standard records. Keep the two vectors per pose in source order.
    size = int.from_bytes(c.data[:4], "little")
    if ver == 0x100 and 6 <= size <= 32768 and c.data[4:4 + size].lower().endswith(b".abf\0"):
        out["attachment"], out["mask"], out["skeleton"], out["bone"] = (c.text() for _ in range(4))
        if len(c.data) - c.pos != 56:
            raise PieceError("Invalid short ABL transform")
        out["short_fields"] = [c.u32(), c.u32()]
        out["short_vectors"] = [c.floats(3) for _ in range(4)]
        _finish(out, c, "ABL")
        out["status"] = "ABL_SHORT_LINK_TRANSFORM_UNVERIFIED"
        return out
    if ver >= 0x200:
        out["strike_raw"], out["piece_raw"], out["back_slot"] = c.u32(), c.u32(), c.u32()
        out["mask"], out["attachment"] = c.text(), c.text()
        out["skeleton"], out["bone"] = c.text(), c.text()
    else:
        out["legacy_reference"] = c.u32()
        out["attachment"], out["mask"], out["skeleton"] = c.text(), c.text(), c.text()
        if ver != 0x102:
            out["bone"] = c.text()
        out["legacy_marker"] = c.u32()
        if ver != 0x100:
            out["strike_raw"] = c.u32()
        out["piece_raw"] = c.u32()
        if ver == 0x102:
            if c.u32() != 0x100:
                raise PieceError("Unsupported ABL transform version")
            block_size = c.u32()
            block_end = c.pos + block_size
            out["bone"] = c.text()
        out["back_slot"] = c.u32()
    out["piece"] = _slot(out["piece_raw"], ver)
    if "strike_raw" in out:
        out["strike"] = _slot(out["strike_raw"], ver)
    out["bone_transform"], out["peace_transform"] = _affine(c), _affine(c)
    if ver == 0x102:
        out["legacy_matrix_marker"] = c.u32()
        out["legacy_matrix"] = c.floats(16)
        if c.pos != block_end:
            raise PieceError("ABL transform size mismatch")
    return _finish(out, c, "ABL")


def decode_abf(raw, source="", cipher=None):
    c, out = _open(raw, source, "ABF", (0x100, 0x101, 0x102, 0x200), cipher)
    current = out["version"] == 0x200
    if current:
        out["skeleton"] = c.text()
    out["slots"] = [{"slot": slot, "reference": c.text() if c.flag() else None}
                    for slot in range(c.count(4096))]
    if not current:
        out["skeleton"] = c.text()
    out["animations"] = []
    for _ in range(c.count()):
        ref = c.text()
        path = PurePosixPath(ref.replace("\\", "/"))
        out["animations"].append({"reference": ref, "cfg_candidate": str(path.with_suffix(".cfg")),
                                  "bin_candidate": str(path.with_suffix(".bin"))})
    out["scale"] = c.floats(1)[0]
    if not current and not c.flag():
        return _finish(out, c, "ABF")
    out["height"], out["radius"] = c.floats(2)
    if not current:
        out["bone_scales"] = [{"scale": c.floats(3), "name": c.text()} for _ in range(c.count(4096))]
    # The remaining native 0100 fields are exclusively DWORDs and floats.
    # Keep misaligned extensions opaque rather than assigning invalid bounds.
    remaining = len(c.data) - c.pos
    if out["version"] == 0x100 and remaining > 40 and remaining % 4:
        return _finish(out, c, "ABF")
    if current or c.flag():
        out["max"], out["min"] = c.floats(3), c.floats(3)
    else:
        out["max"], out["min"] = [7, 20, 7], [-7, 0, -7]
    if current or c.flag():
        out["world_object"] = c.flag()
        out["legacy_final_flag"] = c.flag()
    return _finish(out, c, "ABF")


def _trace(c):
    name, version, size = c.text(), c.u32(), c.u32()
    if version != 0x101:
        return {"name": name, "version": version, "opaque_hex": c.take(size).hex()}
    row = {"name": name, "version": version, "declared_bytes": size,
           "vertex": c.u32(), "point": c.floats(3), "normal": c.floats(3)}
    count = c.u32()
    if count == 0xffffffff:
        row["no_bones_sentinel"] = True
        count = 0
    # SVERTEXINFLU::SaveFile counts the influence arrays twice in dwSize.
    valid_sizes = (24, 32) if row.get("no_bones_sentinel") else (32 + 8 * count, 32 + 16 * count)
    if count > 256 or size not in valid_sizes:
        raise PieceError("Invalid attachment trace size")
    row["bones"] = [c.u32() for _ in range(count)]
    row["weights"] = c.floats(count)
    return row


def _effect(c):
    # These versions append vectors after the fixed property block. Its size
    # does not include the arrays, see DxEffChar{Particle,BoneListEff,Line2BoneEff}.
    kind, version, size = c.u32(), c.u32(), c.u32()
    row = {"type": kind, "version": version, "opaque_hex": c.take(size).hex()}
    if (kind, version) == (22, 0x102):
        row["particles"] = [{"position": c.floats(3), "rate": c.floats(1)[0]}
                            for _ in range(c.count())]
        row["edit_positions"] = [c.floats(3) for _ in range(c.count())]
    elif (kind, version) == (24, 0x101):
        row["targets"] = [{"bone": c.text(), "vertex": c.flag(),
                           "base": c.floats(3), "rate": c.floats(1)[0]} for _ in range(c.count())]
        row["edit_targets"] = [{"bone": c.text(), "vertex": c.flag(), "position": c.floats(3)}
                               for _ in range(c.count())]
    elif (kind, version) == (27, 0x103):
        row["lines"] = [[c.u32(), c.u32()] for _ in range(c.count())]
        row["bones"] = [c.text() for _ in range(c.count())]
    return row


def decode_aps(raw, source="", cipher=None):
    out = skin_piece.decode_metadata(raw, source, cipher)
    ver = out["version"]
    c = Reader(bytes.fromhex(out.pop("opaque_tail_hex")))
    out.pop("opaque_tail_bytes")
    out.pop("opaque_tail_sha256")
    out["prefix_bytes"] = out.pop("decoded_payload_bytes")
    if ver not in (0x107, 0x110, 0x112, 0x113, 0x114, 0x115, 0x116, 0x117, 0x200, 0x201):
        return _finish(out, c, "APS")
    if ver >= 0x112:
        out["user_slot"] = {"bone": c.text(), "matrix": c.floats(16), "slot": c.u32()}
    out["traces"] = [_trace(c) for _ in range(c.count(4096))]
    out["effects"] = [_effect(c) for _ in range(c.count(4096))]
    out["flags"] = c.u32()
    if ver == 0x116 and c.pos == len(c.data):
        _finish(out, c, "APS")
        out["status"] = "APS_DEPENDENCIES_ONLY_MISSING_0116_TRAILER"
        return out
    if ver in (0x116, 0x117):
        out["legacy_0116_marker"], out["legacy_0116_name"] = c.u32(), c.text()
    _finish(out, c, "APS")
    if ver == 0x117:
        # The observed 0117 prefix matches 0116. It has no matching C++ loader.
        out["status"] = "APS_0117_OBSERVED_LAYOUT_UNVERIFIED"
    elif out["effects"] or any("opaque_hex" in t for t in out["traces"]) or any(
            m["status"] != "MATERIAL_METADATA_DECODED" for m in out["materials"]):
        out["status"] = "APS_DEPENDENCIES_DECODED_OPAQUE_BLOCKS"
    return out
