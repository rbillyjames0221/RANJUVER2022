"""Read original quest definitions; never execute objectives or grant rewards.

GLQuest/GLQuestStep/GLQuestStart/GLQuestGenItem.cpp define field order.
Raw reward records use the Win32 GLItem.h layouts, with their source padding
retained. Quest IDs come from quest.lst, not from filenames or QST payloads.
"""
import hashlib
import re
import struct

from .bytecrypt import OriginalByteCrypt
from .dialogue_data import NarrativeReader, native_header
from .skin_piece import PieceError


# GLItem.h native Win32 layouts: explicit offsets, independent of Python host
# ABI. Keep original member names so old/new item fields are not conflated.
_GRADE = {name: (37 + i, "B") for i, name in enumerate(
    ("cDAMAGE", "cDEFENSE", "cRESIST_FIRE", "cRESIST_ICE", "cRESIST_ELEC", "cRESIST_POISON", "cRESIST_SPIRIT"))}
_COMMON = dict(sNativeID=(0, "I"), nidDISGUISE=(4, "I"), tBORNTIME=(8, "q"), tDISGUISE=(16, "q"),
               lnGenNum=(24, "q"), wTurnNum=(32, "H"), cGenType=(34, "B"), cChnID=(35, "B"), cFieldID=(36, "B"), **_GRADE)
_COMMON.update({"cOptTYPE" + str(i + 1): (44 + i, "B") for i in range(4)})
_COMMON.update({"nOptVALUE" + str(i + 1): (48 + 2 * i, "h") for i in range(4)})
ITEM_LAYOUTS = {
    "109": (56, _COMMON),
    "110": (64, dict(_COMMON, dwPetID=(56, "I"))),
    "111": (64, dict(_COMMON, dwPetID=(56, "I"), dwVehicleID=(60, "I"))),
    "112": (72, dict(_COMMON, dwPetID=(56, "I"), dwVehicleID=(60, "I"), bVietnamGainItem=(64, "B"))),
    "QUEST_115": (80, dict(_COMMON, dwPetID=(56, "I"), dwVehicleID=(60, "I"),
                           bVietnamGainItem=(64, "B"), dwColor1=(68, "I"), dwColor2=(72, "I"))),
    "current": (72, dict(_COMMON, dwPetID=(56, "I"), dwVehicleID=(60, "I"),
                         bVietnamGainItem=(64, "B"), wColor1=(66, "H"), wColor2=(68, "H"))),
}
_OLD = dict(sNativeID=(0, "I"), cGenType=(4, "B"), cFieldID=(5, "B"), lnGenNum=(8, "q"),
            cReModelReq=(16, "B"), cReModelSuc=(17, "B"), wTurnNum=(18, "H"),
            nHitRate=(20, "h"), nAvoidRate=(22, "h"), nDamage=(24, "h"), nDefense=(26, "h"), sResist=(28, "5h"))
ITEM_LAYOUTS["103"] = (40, _OLD)
ITEM_LAYOUTS["104"] = (56, dict({k: (offset + (12 if k in ("cGenType", "cFieldID") else 16), fmt)
                                for k, (offset, fmt) in _OLD.items() if k != "sNativeID"},
                                sNativeID=(0, "I"), nidDISGUISE=(4, "I"), tBORNTIME=(8, "q")))
# 105/106 have the same serialized layout but different native Assign rules.
_EARLY = dict(sNativeID=(0, "I"), nidDISGUISE=(4, "I"), tBORNTIME=(8, "q"),
              cGenType=(16, "B"), cFieldID=(17, "B"), lnGenNum=(24, "q"), wTurnNum=(32, "H"))
_EARLY.update({k: (offset - 3, fmt) for k, (offset, fmt) in _GRADE.items()})
ITEM_LAYOUTS["105"] = ITEM_LAYOUTS["106"] = (48, _EARLY)
ITEM_LAYOUTS["108"] = (56, dict({k: (offset + 8, fmt) for k, (offset, fmt) in _EARLY.items()
                                if k not in ("sNativeID", "nidDISGUISE", "tBORNTIME", "cFieldID")},
                                sNativeID=(0, "I"), nidDISGUISE=(4, "I"), tBORNTIME=(8, "q"),
                                tDISGUISE=(16, "q"), cChnID=(25, "B"), cFieldID=(26, "B")))
QUEST_LAYOUT = {1: "103", 2: "104", 3: "105", 4: "106", 5: "106", 6: "108", 7: "108", 8: "109", 9: "110",
                0x10: "111", 0x11: "112", 0x12: "112", 0x13: "112", 0x14: "112",
                0x15: "QUEST_115", 0x16: "QUEST_115", 0x200: "112", 0x201: "112", 0x202: "current"}
STEP_LAYOUT = {1: "103", 2: "104", 3: "105", 4: "106", 5: "106", 6: "108", 7: "109", 8: "110", 9: "111",
               0x10: "112", 0x11: "112", 0x12: "112", 0x13: "QUEST_115", 0x200: "112", 0x201: "current"}
QUEST_FLAGS = {"repeat": 0x1, "again": 0x2, "only_one": 0x4, "give_up": 0x8, "party": 0x1000, "party_quest": 0x2000}


def items(c, layout):
    size, fields = ITEM_LAYOUTS[layout]
    out = []
    for _ in range(c.count(65536)):
        c.node()
        raw = c.take(size)
        values = {}
        for key, (offset, fmt) in fields.items():
            value = struct.unpack_from("<" + fmt, raw, offset)
            values[key] = value[0] if len(value) == 1 else list(value)
        out.append(dict(native_id=values["sNativeID"], quantity=values["wTurnNum"],
                        native_layout=layout, native_fields=values, raw_hex=raw.hex()))
    return out


def ids(c):
    return [c.u32() for _ in range(c.count(65536))]


def start(c):
    version, size = c.u32(), c.u32()
    if version not in (1, 2, 3) or size != 26:
        raise PieceError(f"Unsupported GLQUEST_START {version:04x}, size {size}")
    out = dict(version=version, bytes=size, class_mask=c.u32(), school=c.u16())
    if version == 3:
        out.update(level=c.u16(), skill_id=c.u32(), item_id=c.u32(), map_id=c.u32(),
                   radius=c.u16(), position=[c.u16(), c.u16()])
    else:
        out.update(item_id=c.u32(), skill_id=c.u32(), map_id=c.u32(), position=[c.u16(), c.u16()],
                   radius=c.u16(), level=c.u16())
    return out


def gen_items(c):
    vector_version = c.u32()
    if vector_version != 1:
        raise PieceError(f"Unsupported SGENQUESTITEM vector {vector_version:04x}")
    out = []
    for _ in range(c.count(65536)):
        c.node()
        ver = c.u32()
        if ver != 1:
            raise PieceError(f"Unsupported SGENQUESTITEM {ver:04x}")
        out.append(dict(version=ver, item_id=c.u32(), count=c.u16(), rate=c.floats(1)[0], crow_ids=ids(c)))
    return out


def area(c, defense=False):
    out = dict(map_id=c.u32(), position=[c.u16(), c.u16()], radius=c.u16())
    if defense:
        out["duration"] = c.floats(1)[0]
    return out


def map_move(c):
    return dict(map_id=c.u32(), position=[c.u16(), c.u16()], gate_id=c.u32())


def step(c):
    c.node()
    version = c.u32()
    if version not in STEP_LAYOUT:
        raise PieceError(f"Unsupported GLQUEST_STEP {version:04x}")
    out = dict(version=version, title=c.text(), description=c.text())
    if version >= 0x12:
        out["kill"] = dict(crow_id=c.u32(), count=c.u32(), text=c.text())
        generated = gen_items(c)
        out["generated_items"] = dict(items=generated, text=c.text())
        out["talk"] = dict(crow_id=c.u32(), text=c.text())
        out["reach"] = area(c)
        out["reach"]["text"] = c.text()
        out["required_level"] = c.u16()
        out["guard"] = dict(crow_id=c.u32(), text=c.text())
        out["defend"] = area(c, True)
        out["defend"]["text"] = c.text()
        out["gift_items"] = items(c, STEP_LAYOUT[version])
        out["reset_item_ids"] = ids(c)
    else:
        out["talk"] = dict(text=c.text(), crow_id=c.u32())
        generated_text = c.text()
        out["generated_items"] = dict(text=generated_text, items=gen_items(c))
        out["kill"] = dict(text=c.text(), crow_id=c.u32(), count=c.u32())
        out["guard"] = dict(text=c.text(), crow_id=c.u32())
        reach_text = c.text()
        out["reach"] = dict(text=reach_text, **area(c))
        defense_text = c.text()
        out["defend"] = dict(text=defense_text, **area(c, True))
        out["required_level"] = c.u16() if version >= 5 else None
        out["reset_item_ids"] = ids(c)
        out["gift_items"] = items(c, STEP_LAYOUT[version])
    out["map_move"] = map_move(c) if version >= 0x11 else None
    return out


def decode_quest(raw, source="", cipher=None):
    file_id = native_header(raw)
    c = NarrativeReader((cipher or OriginalByteCrypt()).decode("OLD", raw[132:]))
    version = c.u32()
    if version not in QUEST_LAYOUT:
        raise PieceError(f"Unsupported GLQUEST {version:04x}")
    out = dict(schema_version=1, status="QUEST_DEFINITION_DECODED", source=source,
               source_sha256=hashlib.sha256(raw).hexdigest(), source_bytes=len(raw), file_id=file_id,
               version=version, edit_version=c.u32(), native_ids=[])
    if version <= 0x12:
        out.update(flags=c.u32(), title=c.text(), description=c.text(), area=None)
    else:
        out.update(title=c.text(), description=c.text(), flags=c.u32())
        out["area"] = c.u32() if version in (0x16, 0x201, 0x202) else None
    out["start"] = start(c) if version >= 5 else None
    if version <= 0x12:
        out["limits"] = dict(begin_money=c.u32(), begin_party_members=c.u32(), time_limit=c.u32(),
                             party_member_limit=c.u32(), non_die=c.boolean())
    else:
        out["limits"] = dict(begin_party_members=c.u32(), begin_money=c.u32(), time_limit=c.u32(),
                             non_die=c.boolean(), party_member_limit=c.u32())
    out["steps"] = [step(c) for _ in range(c.count(65536))]
    if version <= 0x12:
        rewards = dict(experience=c.u32(), money=c.u32(), element=c.u32(), life_points=c.u32(),
                       dis_pk=c.u32(), skill_points=c.u32(), stat_points=c.u32())
        rewards["items"] = items(c, QUEST_LAYOUT[version])
        rewards["skill_ids"] = ids(c)
        rewards["quest_id"] = c.u32() if version >= 5 else None
    else:
        rewards = dict(money=c.u32(), experience=c.u32() if version == 0x13 else c.i64(),
                       skill_points=c.u32(), stat_points=c.u32(), life_points=c.u32(), dis_pk=c.u32(),
                       element=c.u32(), quest_id=c.u32())
        rewards["items"] = items(c, QUEST_LAYOUT[version])
        rewards["skill_ids"] = ids(c)
    out["rewards"] = rewards
    progress = None
    if version >= 0x12:
        progress = dict(enabled=c.boolean())
        if progress["enabled"]:
            progress.update(start_event=c.u32(), end_event=c.u32(), fail_event=c.u32(), fail_type=c.u32(),
                            start_map=map_move(c), end_map=map_move(c), fail_map=map_move(c))
    out["progress_events"] = progress
    c.finish()
    out.update(flag_names=[k for k, v in QUEST_FLAGS.items() if out["flags"] & v],
               unknown_flag_bits=out["flags"] & ~sum(QUEST_FLAGS.values()),
               non_ascii_strings=c.non_ascii_strings, encoding="cp1252", text_encoding_verified=False, native_simulation_implemented=False,
               original_runtime_parity_verified=False)
    return out


def decode_quest_registry(raw, source=""):
    if len(raw) > 4 * 1024 * 1024 or b"\0" in raw:
        raise PieceError("Invalid quest registry contents")
    rows, seen, duplicates = [], set(), []
    for line_number, line in enumerate(raw.decode("cp1252").splitlines(), 1):
        data, _, comment = line.partition("//")
        fields = re.split(r"[\t ,]+", data.strip())
        if fields == [""]:
            continue
        if len(fields) != 3 or fields[0] != "QUEST" or not re.fullmatch(r"\d+", fields[1]):
            raise PieceError(f"Invalid quest registry row {line_number}")
        native_id = int(fields[1])
        if native_id > 0xffffffff or not re.fullmatch(r"[A-Za-z0-9_. -]+\.qst", fields[2], re.I):
            raise PieceError(f"Unsafe quest registry reference {line_number}")
        entry = dict(native_id=native_id, file=fields[2], comment=comment.strip(), line=line_number,
                     effective=native_id not in seen)
        if native_id in seen:
            duplicates.append(native_id)
        seen.add(native_id)
        rows.append(entry)
    return dict(schema_version=1, source=source, source_sha256=hashlib.sha256(raw).hexdigest(),
                source_bytes=len(raw), entries=rows, duplicate_native_ids=duplicates,
                encoding="cp1252", native_duplicate_policy="first_insert_wins")
