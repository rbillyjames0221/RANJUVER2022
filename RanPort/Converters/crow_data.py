"""Bounded offline GLCROW reader from the supplied Win32 serializers.

GLCrowData*.cpp defines these fields. This is a content catalog: native combat,
AI, regeneration, dialogue and vendor behavior are not executed by this reader.
Unknown versions fail closed; source padding and hashes remain inspectable.
"""
from collections import Counter
import hashlib
import struct

from .game_data import DataReader, END, database
from .skin_piece import PieceError


CROW_TYPES = {
    0: "player", 1: "npc", 2: "monster", 3: "item", 4: "money", 5: "pet",
    6: "summon", 7: "material", 8: "zone_name", 9: "gate_name",
}


def basic(raw, version):
    # GLCrowDataBasic.h SCROWBASIC, Win32 alignment 4, CHAR_SZNAME=33.
    # bool is 1 byte, WORD 2, enums/DWORD 4, SRESIST five signed WORDs.
    if version != 0x205 or len(raw) != 148:
        raise PieceError(f"Unsupported SCROWBASIC {version:04x}/{len(raw)}")
    c = DataReader(raw)
    out = dict(native_id=c.u32(), crow_type=c.u32(), tribe=c.u32(), alignment=c.u32(), name_id=c.fixed(33))
    c.take(1)  # align WORD after CHAR_SZNAME
    out["stats"] = dict(level=c.u16(), hp=c.u32(), mp=c.u16(), sp=c.u16(),
                        regeneration=c.floats(3), defense=c.u16(), view_range=c.u16(),
                        avoid_rate=c.u16(), hit_rate=c.u16(), bonus_exp=c.u32(), bonus_cp=c.u16(),
                        resistance=list(struct.unpack("<5h", c.take(10))))
    out["overlap_attack"] = c.boolean()
    c.take(3)
    out.update(generate_time=c.u32(), gather_time=[c.u16(), c.u16()], gather_rate=c.floats(1)[0],
               gather_animation=c.u16())
    c.take(2)
    out.update(pet_type=c.u32(), summon_type=c.u32(), npc_type=c.u32(), hide_name=c.boolean())
    c.take(3)
    out["notice"] = c.u32()
    out["reserved_hex"] = c.take(8).hex()  # dummy_var_0/1/2 and padding are not gameplay fields.
    out["ctf_flag_type"] = c.u32()
    c.finish()
    if out["crow_type"] not in CROW_TYPES:
        raise PieceError("Unknown EMCROW value")
    out.update(main_id=out["native_id"] & 65535, sub_id=out["native_id"] >> 16,
               kind=CROW_TYPES[out["crow_type"]])
    if out["main_id"] >= 1024 or out["sub_id"] >= 1024:
        raise PieceError("Crow native ID exceeds original manager bounds")
    return out


def action(raw, version):
    if version not in (0x200, 0x201):
        raise PieceError(f"Unsupported SCROWACTION {version:04x}")
    c = DataReader(raw)
    out = dict(flags=c.u32(), move_type=c.u32(), drift_height=c.floats(1)[0],
               walk_velocity=c.floats(1)[0], run=c.flag(), run_velocity=c.floats(1)[0],
               body_radius=c.u16(), skin_object=c.text(), dialogue=c.text(), after_fall_no_body=c.flag(),
               birth_effect=c.text(), falling_effect=c.text(), blow_effect=c.text(),
               sale_files=[c.text() for _ in range(3)], shop_file=c.text(), live_time=c.floats(1)[0],
               mob_link=c.flag(), mob_link_id=c.u32(), mob_link_scale=c.floats(1)[0],
               mob_link_delay=c.floats(1)[0])
    out["patterns"] = [dict(threshold=c.floats(1)[0], action=c.u32(), attack_set=c.u32())
                       for _ in range(c.count(1024))]
    out["item_exchange_file"] = c.text() if version >= 0x201 else ""
    c.finish()
    return out


def generation(c, version):
    # GLCrowData.cpp writes sizeof(SCROWGEN), NOT a serialized block length.
    # Consume the explicit SAVE fields, retaining the declared C++ size in the
    # enclosing chunk report. Never skip by that misleading number.
    if version != 0x200:
        raise PieceError(f"Unsupported SCROWGEN {version:04x}")
    return dict(item_rate=c.u16(), money_rate=c.u16(), item_native_id=c.u32(), money=c.u32(),
                quest_item_file=c.text(), item_drop_file=c.text(), money_luck_rate=c.floats(1)[0],
                money_luck_max=c.u16())


def attacks(raw, version):
    if version != 0x200:
        raise PieceError(f"Unsupported SCROWATTACK {version:04x}")
    c, out = DataReader(raw), []
    for index in range(10):  # SCROWACTION::ACTION_MAXATTACK
        row = dict(index=index, enabled=c.flag(), range_type=c.u32(), range=c.u16(), sp_cost=c.u16(),
                   damage=[c.u16(), c.u16()], delay=c.floats(1)[0], skill_native_id=c.u32(),
                   skill_level=c.u16(), skill_target=c.u32(), blow_type=c.u32(),
                   blow_rate=c.floats(1)[0], blow_life=c.floats(1)[0], blow_variables=c.floats(2),
                   animation=c.text())
        # DxSkinAniControl.h SANIATTACK: 6 DWORD, WORD count, WORD[ACF_DIV=8], 2 pad.
        info = dict(start=c.u32(), end=c.u32(), unit_time=c.u32(), flags=c.u32(), main_type=c.u32(), sub_type=c.u32())
        n = c.u16()
        frames = [c.u16() for _ in range(8)]
        info.update(division_count=n, division_frames=frames, padding_hex=c.take(2).hex())
        if n > 8:
            raise PieceError("SANIATTACK division count exceeds ACF_DIV")
        row.update(animation_info=info, self_body_effect=c.text(), target_body_effect=c.text(), target_effect=c.text())
        out.append(row)
    c.finish()
    return out


def decode_crows(raw, source="", cipher=None, texts=None):
    file_version, c = database(raw, b"GLCROW", "CROW", cipher)
    version, count = c.u32(), c.count(1024 * 1024)
    if file_version != 0x200 or version != 0x200:
        raise PieceError("Unsupported GLCrowDataMan file/payload version")
    rows, seen, versions = [], set(), Counter()
    for index in range(count):
        start = c.pos
        if c.u32() != 0x101:
            raise PieceError(f"Unsupported SCROWDATA at record {index}")
        row, kinds, chunks = {}, set(), []
        for _ in range(5):
            kind = c.u32()
            if kind == END:
                break
            if kind not in (1, 2, 3, 4) or kind in kinds:
                raise PieceError(f"Unknown or duplicate crow chunk {kind} at record {index}")
            kinds.add(kind)
            ver, declared = c.u32(), c.count(4 * 1024 * 1024)
            begin = c.pos
            if kind == 3:
                row["drops"] = generation(c, ver)
                block = c.data[begin:c.pos]
            else:
                block = c.take(declared)
                if kind == 1:
                    row.update(basic(block, ver))
                elif kind == 2:
                    row["action"] = action(block, ver)
                else:
                    row["attacks"] = attacks(block, ver)
            chunks.append(dict(kind=kind, version=ver, declared_size=declared, serialized_bytes=len(block),
                               sha256=hashlib.sha256(block).hexdigest()))
            versions[f"{kind}:{ver:04x}"] += 1
        else:
            raise PieceError("Crow record end marker absent")
        if kinds != {1, 2, 3, 4} or row["native_id"] in seen:
            raise PieceError("Missing crow chunk or duplicate native ID")
        seen.add(row["native_id"])
        row.update(source_chunks=chunks, source_offset=start, source_bytes=c.pos-start,
                   source_record_sha256=hashlib.sha256(c.data[start:c.pos]).hexdigest(),
                   name=(texts or {}).get(row["name_id"], row["name_id"]),
                   name_localized=row["name_id"] in (texts or {}), skin_object=row["action"]["skin_object"])
        rows.append(row)
    c.finish()
    return dict(schema_version=1, status="CROW_CATALOG_DECODED", source=source,
                source_sha256=hashlib.sha256(raw).hexdigest(), source_bytes=len(raw),
                file_version=file_version, version=version, entries=rows,
                counts=dict(total=len(rows), by_kind=dict(Counter(row["kind"] for row in rows)),
                            localized=sum(row["name_localized"] for row in rows),
                            unique_skin_objects=len({row["skin_object"].lower() for row in rows if row["skin_object"]}),
                            enabled_attacks=sum(sum(a["enabled"] for a in row["attacks"]) for row in rows),
                            chunk_versions=dict(versions)),
                original_runtime_parity_verified=False, native_simulation_implemented=False,
                blockers=["AI_AND_SERVER_AUTHORITY_NOT_PORTED", "DIALOGUE_AND_VENDOR_BEHAVIOR_NOT_PORTED"])
