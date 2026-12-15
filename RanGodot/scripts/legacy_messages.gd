extends RefCounted
## Receive-only decoders for decrypted client-bound messages. No session trust.
## RanSource/Lib_Network/s_NetGlobal.h, DxLobyStage.cpp, OuterInterfaceMsg.cpp,
## GLContrlBaseMsg.h, GLContrlPcMsg.h and GLContrlServerMsg.h.
const BASE := {"CH": 1019, "HK": 1007, "ID": 977, "JP": 1031, "KR": 996, "KRT": 971,
    "MY": 969, "MYE": 1005, "PH": 1017, "VN": 1021, "TW": 997, "TH": 989, "GS": 1004,
    "default": 995}
const LOBBY := 950
const FIELD := 1900
const Coord := preload("res://scripts/coord_math.gd")


static func _vector(bytes: PackedByteArray, offset: int) -> Vector3:
    var raw := Vector3(bytes.decode_float(offset), bytes.decode_float(offset + 4), bytes.decode_float(offset + 8))
    return Coord.position_to_godot(raw, 0.1)


static func decode(frame: PackedByteArray, profile: String, slots: int, char_width: int) -> Dictionary:
    if not BASE.has(profile) or not slots in [4, 16] or not char_width in [1, 2]:
        return {}
    var size := frame.size()
    if size < 8 or size > 6144 or frame.decode_u32(0) != size:
        return {}
    var op: int = frame.decode_u32(4) - BASE[profile]
    if op == LOBBY + 108:
        # NET_LOGIN_FEEDBACK_DATA. Skip the 21 TCHAR account field entirely.
        # Natural Win32 alignment here, pack(1) for the field messages below.
        var result_at := 30 if char_width == 1 else 50
        var flags_at := 36 if char_width == 1 else 56
        if size != flags_at + 20:
            return {}
        return {"kind": "login_feedback", "result": frame.decode_u16(result_at),
            "remaining": frame.decode_u16(result_at + 2),
            "patch_version": frame.decode_s32(flags_at + 12),
            "game_version": frame.decode_s32(flags_at + 16)}
    if op == LOBBY + 306:
        if size != 12 + slots * 4:
            return {}
        var count := frame.decode_s32(8)
        if count < 0 or count > slots:
            return {}
        var ids := PackedInt32Array()
        for i in count:
            var id := frame.decode_s32(12 + 4 * i)
            if id <= 0 or ids.has(id):
                return {}
            ids.append(id)
        return {"kind": "character_ids", "ids": ids}
    match op - FIELD:
        143:
            # SNETPC_GOTO_BRD extends SNETPC_BROAD.
            if size != 44:
                return {}
            var start := _vector(frame, 16)
            var goal := _vector(frame, 28)
            var delay := frame.decode_float(40)
            if not start.is_finite() or not goal.is_finite() or not is_finite(delay):
                return {}
            return {"kind": "movement", "actor_id": frame.decode_u32(8),
                "state": frame.decode_u32(12), "start": start, "goal": goal, "delay": delay}
        155, 156:
            if size == 16:
                return {"kind": "experience" if op == FIELD + 155 else "money", "value": frame.decode_s64(8)}
        157:
            if size == 10:
                return {"kind": "sp", "value": frame.decode_u16(8)}
        158:
            if size == 12:
                return {"kind": "lp", "value": frame.decode_s32(8)}
        922:
            if size == 12:
                return {"kind": "weather", "value": frame.decode_u32(8)}
        924:
            if size == 8:
                return {"kind": "field_reset"}
    return {}
