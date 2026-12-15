"""Source-backed offline item and string-table readers.

GLItemMan.cpp, GLItem.cpp and GLItemBasic.cpp define the framing. StringFile
and Rijndael.cpp define the legacy text encoding. This produces catalog data,
never an inventory or permission to execute an item on a server.
"""
from __future__ import annotations

import hashlib
import re
import struct
from pathlib import Path

from .bytecrypt import OriginalByteCrypt, source_directory
from .character_config import Reader
from .skin_piece import PieceError

END = 0xEDEDEDED
SUIT_SLOTS = {0: [0], 1: [1], 2: [2], 3: [3], 4: [4], 6: [7], 7: [8],
              8: [9, 10], 11: [13], 19: [14], 20: [15], 21: [16, 17], 22: [18]}


class DataReader(Reader):
    def u16(self):
        return struct.unpack("<H", self.take(2))[0]

    def boolean(self):
        value = self.take(1)[0]
        if value not in (0, 1):
            raise PieceError("Invalid native bool")
        return bool(value)

    def finish(self):
        if self.pos != len(self.data):
            raise PieceError(f"Unconsumed game-data bytes: {len(self.data) - self.pos}")


def string_table(raw: bytes, encoding="cp1252") -> dict:
    """Decode AES-ECB file versions 1..5 using the original source key table.

    Original keys are content-format constants, not user/server credentials.
    cryptography supplies the AES primitive. No key is embedded in output.
    """
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    if len(raw) < 20 or len(raw) > 32 * 1024 * 1024 or (len(raw) - 4) % 16:
        raise PieceError("Invalid encrypted string-table length")
    version = struct.unpack_from("<I", raw)[0]
    if not 1 <= version <= 5:
        raise PieceError("Unsupported encrypted string-table version")
    cpp = (source_directory() / "Rijndael.cpp").read_text(errors="strict")
    table = cpp.split("CRijndael::sm_Version[VERSION]", 1)[1].split("};", 1)[0]
    keys = re.findall(r'"([^"\n]*)"', table)
    if len(keys) != 5 or list(map(len, keys)) != [16, 16, 32, 32, 32]:
        raise PieceError("Changed original string-table key definitions")
    key = keys[version - 1].encode("ascii")
    if version >= 5:
        key = bytes(((c ^ 0x21) + 0x31) & 255 for c in key)
    decryptor = Cipher(algorithms.AES(key), modes.ECB()).decryptor()
    data = decryptor.update(raw[4:]) + decryptor.finalize()
    # Native EncryptEx uses ZEROES padding. Embedded NUL is not text.
    data = data.rstrip(b"\0")
    if b"\0" in data:
        raise PieceError("Invalid decrypted string-table contents")
    records, duplicates = {}, []
    for number, line in enumerate(data.decode(encoding).splitlines(), 1):
        # GLStringTable::LOADFILE uses SpanExcluding("/") before Tokenize.
        line = line.split("/", 1)[0]
        if not line:
            continue
        fields = line.split("\t")
        if not re.fullmatch(r"[A-Z]{2}_\d+_\d+", fields[0]):
            raise PieceError(f"Invalid string-table key on line {number}")
        key = fields[0]
        value = next((v for v in fields[1:] if v), "")
        if key in records:
            duplicates.append(key)
        else:
            records[key] = value
    return dict(version=version, records=records, duplicate_keys=duplicates,
                source_sha256=hashlib.sha256(raw).hexdigest(), encoding=encoding)


def database(raw: bytes, name: bytes, mode: str, cipher=None) -> tuple[int, DataReader]:
    if not 136 <= len(raw) <= 128 * 1024 * 1024 or raw[:128].split(b"\0", 1)[0] != name:
        raise PieceError("Missing or oversized native game database")
    version = struct.unpack_from("<I", raw, 128)[0]
    if version not in (0, 0x100, 0x200):
        raise PieceError("Unsupported game database version")
    data = raw[132:]
    if version:
        data = (cipher or OriginalByteCrypt()).decode(mode if version >= 0x200 else "OLD", data)
    return version, DataReader(data)


def item_basic(raw: bytes, version: int) -> dict:
    if version not in range(0x200, 0x206):
        raise PieceError(f"Unsupported SITEMBASIC {version:04x}")
    c = DataReader(raw)
    out = dict(native_id=c.u32(), group_id=c.u32(), rarity=c.u32(), item_type=c.u32(),
               name_id=c.text(), experience_multiplier=c.floats(1)[0],
               grade_attack=c.u16(), grade_defense=c.u16(), flags=c.u32(),
               buy_price=c.u32(), sell_price=c.u32())
    out["reserved"] = [c.u16() for _ in range(5)]
    out.update(class_mask=c.u32(), school_mask=c.u32(),
               required_stats=dict(zip(("power", "strength", "spirit", "dexterity", "intelligence", "stamina"),
                                      (c.u16() for _ in range(6)))),
               min_level=c.u16(), max_level=c.u16(), required_pa=c.u16(), required_sa=c.u16(),
               required_alignment=c.u32(), cooldown_native=c.u32(), cooldown_type=c.u32(),
               width=c.u16(), height=c.u16(), icon_native_id=c.u32(),
               field_file=c.text(), inventory_file=c.text(), target_body_effect=c.text(),
               target_effect=c.text(), self_body_effect=c.text())
    out["wearing_right"] = [c.text() for _ in range(16)]
    out["wearing_left"] = [c.text() for _ in range(16)]
    out.update(pet_wearing_file=c.text(), description_id=c.text(), sub_id=c.u32(),
               source_pos=[c.u16(), c.u16()], enabled=c.boolean())
    multiplier = c.u32() if version in (0x200, 0x201) else 0
    out.update(required_activity=c.u32(), required_contribution=c.u32())
    if multiplier in (1, 2):
        out["required_activity"] *= multiplier + 1
    if version >= 0x201:
        out["required_user_num"] = c.u32()
    if version >= 0x203:
        out.update(custom_color=c.boolean(), colors=[c.u16(), c.u16()])
    if version >= 0x204:
        out["wrapper_id"] = c.u32()
    if version >= 0x205:
        out["transfer_allowed"] = c.boolean()
    c.finish()
    out["fits_inventory"] = 1 <= out["width"] <= 6 and 1 <= out["height"] <= 30
    return out


def item_suit(raw: bytes, version: int) -> dict:
    # Current Win32 sizeof(SSUIT)=124, with 4-byte enum alignment.
    if version != 0x112 or len(raw) != 124:
        raise PieceError("Unsupported item suit layout")
    suit, flags, hand = struct.unpack_from("<III", raw)
    if suit >= 23 or hand not in (0, 1, 2, 3):
        raise PieceError("Invalid suit/hand value")
    slots = list(SUIT_SLOTS.get(suit, []))
    if suit == 5:
        slots = ([5, 11] if hand & 1 else []) + ([6, 12] if hand & 2 else [])
    damage_low, damage_high, defense, hit, avoid = struct.unpack_from("<HHhhh", raw, 12)
    return dict(suit=suit, hand_flags=flags, hand=hand, equip_slots=slots,
                damage=[damage_low, damage_high], defense=defense, hit=hit, avoid=avoid,
                resistance=list(struct.unpack_from("<5h", raw, 22)),
                attack_type=struct.unpack_from("<I", raw, 32)[0],
                attack_range=struct.unpack_from("<H", raw, 36)[0],
                sp_cost=struct.unpack_from("<H", raw, 38)[0])


def item_types():
    path = source_directory().parents[1] / "Lib_Client/G-Logic/GLItemDef.h"
    source = path.read_text(errors="replace").split("enum EMITEM_TYPE", 1)[1].split("};", 1)[0]
    return {int(n): key.removeprefix("ITEM_").replace("_", " ").title()
            for key, n in re.findall(r"\b(ITEM_\w+)\s*=\s*(\d+)", source)}


def decode_items(raw: bytes, source="", cipher=None, texts=None) -> dict:
    file_version, c = database(raw, b"GLITEM", "ITEM", cipher)
    count = c.count(131072)
    rows, seen, types = [], set(), item_types()
    for _ in range(count):
        version = c.u32()
        if version != 0x104:
            raise PieceError("Unsupported SITEM version")
        row, suit, drug, chunks = None, None, None, []
        kinds = set()
        for _ in range(64):
            kind = c.u32()
            if kind == END:
                break
            if kind in kinds:
                raise PieceError(f"Duplicate item chunk {kind}")
            kinds.add(kind)
            if kind == 10:
                # SRANDOM_OPT is the only unframed block, char szNAME[64].
                chunks.append(dict(kind=kind, version=0x100, bytes=64, filename=c.fixed(64)))
                continue
            ver, size = c.u32(), c.count(4 * 1024 * 1024)
            chunk = c.take(size)
            chunks.append(dict(kind=kind, version=ver, bytes=size,
                               sha256=hashlib.sha256(chunk).hexdigest()))
            if kind == 1:
                if row is not None:
                    raise PieceError("Duplicate item basic chunk")
                row = item_basic(chunk, ver)
            elif kind == 2:
                suit = item_suit(chunk, ver)
            elif kind == 3 and ver == 0x102 and size == 32:
                # bInstance / bRatio remain BOOLs, time limit is signed int64.
                drug = dict(type=struct.unpack_from("<I", chunk)[0],
                            instant=struct.unpack_from("<I", chunk, 4)[0],
                            time_limit=struct.unpack_from("<q", chunk, 8)[0],
                            ratio=struct.unpack_from("<I", chunk, 16)[0],
                            max_stack=struct.unpack_from("<H", chunk, 20)[0],
                            volume=struct.unpack_from("<H", chunk, 22)[0])
        else:
            raise PieceError("Item has no END marker")
        if row is None or suit is None or drug is None or row["native_id"] in seen:
            raise PieceError("Missing basic/suit/drug or duplicate native item ID")
        seen.add(row["native_id"])
        row.update(suit_data=suit, equip_slots=suit["equip_slots"] if row["item_type"] in (0, 45) else [],
                   category=types.get(row["item_type"], f"Unknown type {row['item_type']}"),
                   max_stack=drug["max_stack"], drug=drug,
                   name=(texts or {}).get(row["name_id"], row["name_id"]),
                   description=(texts or {}).get(row["description_id"], ""), chunks=chunks)
        row["name_resolved"] = row["name_id"] in (texts or {})
        rows.append(row)
    c.finish()
    return dict(schema=1, source=source, sha256=hashlib.sha256(raw).hexdigest(),
                file_version=file_version, status="ITEM_CATALOG_DECODED_GAMEPLAY_PENDING",
                item_count=len(rows), items=rows, original_parity_verified=False,
                limitations=["Behavior of item-specific chunks is not ported by this catalog reader."])
