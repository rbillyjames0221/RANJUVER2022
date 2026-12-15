"""Read GLSKILL 0100 with current Basic112/Apply202/Learn102/Ext110/Special103.

GLSkill.cpp writes C++ sizeof hints for variable serialized chunks. Those
hints are deliberately NOT used as skip lengths for Apply/Ext/Special.
Numeric skill data and effect references are preserved; executing the skill
requires the original server-authoritative gameplay implementation.
"""
import hashlib
import struct

from .game_data import DataReader, END, database
from .skin_piece import PieceError


def basic(raw):
    if len(raw) != 88:
        raise PieceError("Invalid SSKILLBASIC size")
    c = DataReader(raw)
    row = dict(native_id=c.u32(), unknown_word=c.u16(), learn_view=c.boolean(), name_id=c.fixed(32))
    c.take(1)  # Win32 DWORD alignment after char[32].
    row.update(max_level=c.u32(), grade=c.u32(), apply=c.u32(), role=c.u32(), action=c.u32(), target_range=c.u16())
    c.take(2)
    row.update(target_side=c.u32(), target_type=c.u32(), target_realm=c.u32(),
               left_weapon=c.u32(), right_weapon=c.u32(), unknown_data=c.u32())
    c.finish()
    return row


def apply(c):
    row = dict(basic_type=c.u32(), element=c.u32(), cure_flags=c.u32(), levels=[])
    for _ in range(9):
        d = DataReader(c.take(52))
        cooldown, life = d.floats(2)
        level = dict(cooldown_seconds=cooldown, life=life, range=d.u16(), count=d.u16(),
                     angle=d.u16(), pierce_count=d.u16(), target_count=d.u16())
        d.take(2)
        level["basic_value"] = d.floats(1)[0]
        level["cost"] = {key: d.u16() for key in ("arrows", "charms", "bullets", "experience", "hp", "mp", "sp", "cp")}
        level["unknown_data"] = d.u32()
        level["party_cost"] = {key: d.u16() for key in ("hp", "mp", "sp")}
        d.take(2)
        d.finish()
        row["levels"].append(level)
    row["state_blow"] = c.u32()
    row["state_levels"] = [c.floats(3) for _ in range(9)]
    row["impacts"] = [dict(type=c.u32(), values=c.floats(9), values2=c.floats(9))
                      for _ in range(c.count(5))]
    row["specials"] = []
    for _ in range(c.count(5)):
        row["specials"].append(dict(type=c.u32(), levels=[dict(values=c.floats(4), flags=c.u32(), native_id=c.u32())
                                                        for _ in range(9)]))
    row["unknown_data"] = c.u32()
    return row


def learn(raw):
    if len(raw) != 228:
        raise PieceError("Invalid skill Learn102 layout")
    c = DataReader(raw)
    row = dict(class_mask=c.u32(), alignment=c.u32(), prerequisite=c.u32(), levels=[])
    for _ in range(9):
        row["levels"].append(dict(min_level=c.u32(),
            required_stats={key: c.u16() for key in ("power", "strength", "spirit", "dexterity", "intelligence", "stamina")},
            skill_points=c.u32(), prerequisite_level=c.u32()))
    c.finish()
    return row


def effects(c):
    row = dict(animation_main=c.u32(), animation_sub=c.u32(), unknown_value=c.u32(),
               icon_native_id=c.u32(), inventory_file=c.text(), description_id=c.text(),
               target_timing=c.u32(), target_position_a=c.u32(), target_position_b=c.u32(),
               damage_delay=c.floats(1)[0], holdout=c.text())
    row["self_zones"] = [dict(timing=c.u32(), position=c.u32(), elements=[c.text() for _ in range(9)]) for _ in range(3)]
    row["single_target_effect"] = c.boolean()
    row["target_effects"] = [c.text() for _ in range(9)]
    row["target_zones"] = [dict(timing=c.u32(), position=c.u32(), elements=[c.text() for _ in range(9)]) for _ in range(3)]
    row["body_effects"] = [dict(timing=c.u32(), elements=[c.text() for _ in range(9)]) for _ in range(3)]
    row.update(add_skill=c.u32(), add_skill_level=c.u32())
    return row


def special(c):
    row = dict(type=c.u32(), effect=c.text(), remaining_seconds=c.u32())
    row["transforms"] = [dict(male=c.text(), female=c.text()) for _ in range(8)]
    row["summons"] = [dict(crow_id=c.u32(), delay=c.floats(1)[0], life=c.floats(1)[0],
                           max_count=c.u32(), skill_level=c.u16()) for _ in range(9)]
    return row


def decode_skills(raw, source="", cipher=None, texts=None):
    file_version, c = database(raw, b"GLSKILL", "SKILL", cipher)
    rows, seen = [], set()
    for _ in range(c.count(65536)):
        if c.u32() != 0x100:
            raise PieceError("Unsupported GLSKILL record")
        parts, chunks = {}, []
        for _ in range(6):
            kind = c.u32()
            if kind == END:
                break
            ver, hint = c.u32(), c.count(1024 * 1024)
            expected = {1: 0x112, 2: 0x202, 3: 0x102, 4: 0x110, 5: 0x103}
            if kind in parts or ver != expected.get(kind):
                raise PieceError(f"Unsupported/duplicate skill chunk {kind}/{ver:04x}")
            start = c.pos
            if kind == 1:
                parts[kind] = basic(c.take(hint))
            elif kind == 2:
                parts[kind] = apply(c)
            elif kind == 3:
                parts[kind] = learn(c.take(hint))
            elif kind == 4:
                parts[kind] = effects(c)
            elif kind == 5:
                parts[kind] = special(c)
            chunks.append(dict(kind=kind, version=ver, cpp_size_hint=hint, serialized_bytes=c.pos-start,
                               sha256=hashlib.sha256(c.data[start:c.pos]).hexdigest()))
        else:
            raise PieceError("Missing skill END")
        if set(parts) != set(range(1, 6)) or parts[1]["native_id"] in seen:
            raise PieceError("Missing skill chunk or duplicate native ID")
        row = parts[1]
        seen.add(row["native_id"])
        row.update(apply_data=parts[2], learn=parts[3], effects=parts[4], special=parts[5], chunks=chunks,
                   class_mask=parts[3]["class_mask"], min_level=parts[3]["levels"][0]["min_level"],
                   levels=parts[2]["levels"], inventory_file=parts[4]["inventory_file"],
                   icon_native_id=parts[4]["icon_native_id"],
                   name=(texts or {}).get(row["name_id"], row["name_id"]),
                   description=(texts or {}).get(parts[4]["description_id"], ""))
        row["name_resolved"] = row["name_id"] in (texts or {})
        rows.append(row)
    c.finish()
    return dict(schema=1, source=source, sha256=hashlib.sha256(raw).hexdigest(), file_version=file_version,
                skills=rows, skill_count=len(rows), status="SKILL_CATALOG_DECODED_GAMEPLAY_PENDING",
                original_parity_verified=False)
