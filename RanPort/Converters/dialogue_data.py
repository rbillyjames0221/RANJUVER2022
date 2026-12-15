"""Original offline NPC dialogue graphs, without executing conditions/actions.

NpcDialogueSet, NpcDialogue, NpcDialogueCase, NpcTalkControl, NpcTalk and
NpcTalkCondition define the exact serializers. Unknown layouts fail closed.
"""
from collections import Counter
import hashlib
import struct

from .bytecrypt import OriginalByteCrypt
from .game_data import DataReader
from .skin_piece import PieceError


FEATURES = ("storage", "market", "cure", "start_point", "character_reset", "item_trade", "bus_station",
            "club_new", "club_rank_up", "cd_certify", "commission", "club_storage", "item_rebuild",
            "odd_even", "experience_recovery", "random_page", "item_search", "attendance", "item_mix",
            "npc_shop", "item_exchange")
ACTIONS = {0: "none", 1: "page_move", 2: "basic", 3: "quest_start", 4: "quest_step"}
BASIC_ACTIONS = dict(enumerate(FEATURES[:19]))
BASIC_ACTIONS.update({29: "npc_shop", 30: "item_exchange"})


class NarrativeReader(DataReader):
    def __init__(self, data):
        super().__init__(data)
        self.non_ascii_strings = []
        self.nodes = 0

    def text(self):
        offset = self.pos
        result = self.string()
        raw = bytes.fromhex(result["raw_hex"])
        if any(b >= 128 for b in raw):
            self.non_ascii_strings.append(dict(payload_offset=offset, raw_hex=result["raw_hex"], encoding="cp1252"))
        return result["text"]

    def i32(self):
        return struct.unpack("<i", self.take(4))[0]

    def i64(self):
        return struct.unpack("<q", self.take(8))[0]

    def node(self):
        self.nodes += 1
        if self.nodes > 100000:
            raise PieceError("Narrative node budget exceeded")


def native_header(raw):
    if not 134 <= len(raw) <= 16 * 1024 * 1024 or raw[:128].split(b"\0", 1)[0] != b"default":
        raise PieceError("Missing or oversized native narrative header")
    return struct.unpack_from("<I", raw, 128)[0]


def _item(c, key="count"):
    # SNPC_ITEM / SSkillCondition / SNPC_BUFF: DWORD, WORD, Win32 2-byte pad.
    return dict(native_id=c.u32(), **{key: c.u16()}, padding_hex=c.take(2).hex())


def condition(c):
    c.node()
    version = c.u16()
    if version != 0x10:
        raise PieceError(f"Unsupported SNpcTalkCondition {version:04x}")
    out = dict(version=version, enabled_native=c.boolean(), level_comparison=c.u32(), level=c.u16(),
               class_mask=c.u32(), school=c.u16(), alignment_comparison=c.u32(), alignment=c.i32(),
               activity_comparison=c.u32(), activity=c.i32(), time_enabled=c.flag(), time_begin=c.u32(),
               time_end=c.u32(), money=c.u32(), party_members=c.u32(), quest_id=c.u32(), quest_step=c.u32())
    out["completed_quest_ids"] = [c.u32() for _ in range(c.count(65536))]
    out["items"] = [_item(c) for _ in range(c.count(65536))]
    out["learned_skills"] = [_item(c, "level") for _ in range(c.count(65536))]
    out["disallowed_quest_ids"] = [c.u32() for _ in range(c.count(65536))]
    out["disallowed_skill_ids"] = [c.u32() for _ in range(c.count(65536))]
    out["buffs"] = [_item(c, "level") for _ in range(c.count(65536))]
    return out


def talk(c):
    c.node()
    version = c.u16()
    if version != 0x200:
        raise PieceError(f"Unsupported SNpcTalk {version:04x}")
    out = dict(version=version, native_id=c.u32(), text=c.text(), action=c.i32(), action_number=c.u32(),
               action_param1=c.u32(), action_param2=c.u32())
    out["action_kind"] = ACTIONS.get(out["action"], "unknown")
    out["basic_kind"] = BASIC_ACTIONS.get(out["action_number"], "reserved_or_unknown") if out["action"] == 2 else None
    out["required_items"] = [_item(c) for _ in range(5)]
    out["result_items"] = [_item(c) for _ in range(5)]
    out["quest_start_ids"] = [c.u32() for _ in range(5)]
    out["random_page_ids"] = [c.u32() for _ in range(5)]
    out.update(random_time=c.u32(), bus_file=c.text())
    out["condition"] = condition(c) if c.flag() else None
    return out


def case(c):
    c.node()
    version = c.u16()
    if version != 3:
        raise PieceError(f"Unsupported CNpcDialogueCase {version:04x}")
    out = dict(version=version, text=c.text())
    out["condition"] = condition(c) if c.flag() else None
    out["talks"] = []
    if c.flag():
        ver = c.u16()
        if ver != 2:
            raise PieceError(f"Unsupported CNpcTalkControl {ver:04x}")
        seen = set()
        for _ in range(c.count(65536)):
            row = talk(c)
            if row["native_id"] in seen:
                raise PieceError("Duplicate talk native ID")
            seen.add(row["native_id"])
            out["talks"].append(row)
        out["control_version"] = ver
    return out


def decode_dialogue(raw, source="", cipher=None):
    file_id = native_header(raw)
    version = struct.unpack_from("<H", raw, 132)[0]
    if version not in (0x201, 0x202, 0x203):
        raise PieceError(f"Unsupported CNpcDialogueSet {version:04x}")
    c = NarrativeReader((cipher or OriginalByteCrypt()).decode("NPCTALK", raw[134:]))
    feature_count = {0x201: 19, 0x202: 20, 0x203: 21}[version]
    features, invalid_flags = {}, []
    for key in FEATURES[:feature_count]:
        offset = c.pos
        value = c.take(1)[0]
        # Five supplied files contain uninitialized m_bCommission bytes.
        # CNpcDialogueSet's constructor omits that member. Preserve the byte
        # and unknown truth value; it must never enable an offline action.
        features[key] = bool(value) if value in (0, 1) else None
        if value not in (0, 1):
            invalid_flags.append(dict(feature=key, payload_offset=offset, raw_value=value))
    pages, seen = [], set()
    for _ in range(c.count(65536)):
        c.node()
        ver = c.u16()
        if ver != 3:
            raise PieceError(f"Unsupported CNpcDialogue {ver:04x}")
        page = dict(version=ver, native_id=c.u32())
        if page["native_id"] in seen:
            raise PieceError("Duplicate dialogue page native ID")
        seen.add(page["native_id"])
        page["cases"] = [case(c) for _ in range(c.count(65536))]
        pages.append(page)
    c.finish()
    # AssignTalkGlobID traverses the sorted page map, ordered cases and sorted
    # talk maps. Retain source arrays, adding this independently derived index.
    global_id, actions, missing_pages = 0, Counter(), []
    for page in sorted(pages, key=lambda p: p["native_id"]):
        for index, item in enumerate(page["cases"]):
            for choice in sorted(item["talks"], key=lambda t: t["native_id"]):
                choice["global_id"] = global_id
                global_id += 1
                actions[choice["action_kind"]] += 1
                targets = []
                if choice["action"] in (1, 3, 4):
                    targets = [choice["action_number"]]
                elif choice["action"] == 2 and choice["action_number"] == 15:
                    # TranslateBasicMessage stops at the first UINT_MAX.
                    for target in choice["random_page_ids"]:
                        if target == 0xffffffff:
                            break
                        targets.append(target)
                choice["target_page_ids"] = targets
                choice["missing_target_page_ids"] = [target for target in targets if target not in seen]
                for target in choice["missing_target_page_ids"]:
                    missing_pages.append(dict(page_id=page["native_id"], case_index=index,
                                              talk_id=choice["native_id"], target=target))
    return dict(schema_version=1, status="NPC_DIALOGUE_GRAPH_DECODED", source=source,
                source_sha256=hashlib.sha256(raw).hexdigest(), source_bytes=len(raw), file_id=file_id, version=version,
                # CDialogueWindow::nSTARTINDEX is explicitly 1, not the first
                # page in a file and not the smallest available page ID.
                entry_page_id=1, entry_page_present=1 in seen,
                features=features, invalid_feature_flags=invalid_flags,
                pages=pages, counts=dict(pages=len(pages), cases=sum(len(p["cases"]) for p in pages),
                                                         talks=global_id, actions=dict(actions)),
                missing_page_references=missing_pages, non_ascii_strings=c.non_ascii_strings,
                encoding="cp1252", text_encoding_verified=False,
                native_simulation_implemented=False, original_runtime_parity_verified=False)
