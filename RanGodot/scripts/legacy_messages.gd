extends RefCounted
## Native client-bound messages. Decoding grants no session/gameplay trust.
## RanSource/Lib_Network/s_NetGlobal.h, DxLobyStage.cpp, OuterInterfaceMsg.cpp,
## GLContrlBaseMsg.h, GLContrlPcMsg.h and GLContrlServerMsg.h.
const BASE := {"CH": 1019, "HK": 1007, "ID": 977, "JP": 1031, "KR": 996, "KRT": 971,
    "MY": 969, "MYE": 1005, "PH": 1017, "VN": 1021, "TW": 997, "TH": 989, "GS": 1004,
    "default": 995}
const LOBBY := 950
const FIELD := 1900
const Coord := preload("res://scripts/coord_math.gd")


static func recognizes(opcode: int, profile: String) -> bool:
    if not BASE.has(profile):
        return false
    if opcode in [110, 140, 141, 160]:
        return true
    var op: int = opcode - BASE[profile]
    return op in [450 + 110, 450 + 120, LOBBY + 108, LOBBY + 160,
        LOBBY + 306, LOBBY + 416, FIELD + 132, FIELD + 143, FIELD + 155, FIELD + 156,
        FIELD + 157, FIELD + 158, FIELD + 160, FIELD + 386, FIELD + 402, FIELD + 922, FIELD + 924]


static func _c_string(bytes: PackedByteArray, offset: int, capacity: int) -> PackedByteArray:
    var field := bytes.slice(offset, offset + capacity)
    var terminator := field.find(0)
    if terminator < 0:
        return PackedByteArray()
    return field.slice(0, terminator)


static func _vector(bytes: PackedByteArray, offset: int) -> Vector3:
    var raw := Vector3(bytes.decode_float(offset), bytes.decode_float(offset + 4), bytes.decode_float(offset + 8))
    return Coord.position_to_godot(raw, 0.1)


static func decode(frame: PackedByteArray, profile: String, slots: int, char_width: int) -> Dictionary:
    if not BASE.has(profile) or not slots in [4, 16] or not char_width in [1, 2]:
        return {}
    var size := frame.size()
    if size < 8 or size > 6144 or frame.decode_u32(0) != size:
        return {}
    var opcode := frame.decode_u32(4)
    match opcode:
        110:
            if size != 16 or frame.decode_s32(8) < 0 or frame.decode_s32(12) < 0:
                return {}
            return {"kind": "version", "patch_version": frame.decode_s32(8), "game_version": frame.decode_s32(12)}
        140:
            if size != 12:
                return {}
            return {"kind": "crypt_key", "direction": frame.decode_u16(8), "key": frame.decode_u16(10)}
        141:
            if size != 12:
                return {}
            return {"kind": "random_number", "value": frame.decode_s32(8)}
        160:
            return {"kind": "heartbeat_request"} if size == 8 else {}
    var op: int = opcode - BASE[profile]
    if op == LOBBY + 160:
        if size != 24:
            return {}
        var challenge := _c_string(frame, 8, 13)
        if challenge.is_empty():
            return {}
        return {"kind": "encrypt_challenge", "challenge": challenge}
    if op == 450 + 120:
        return {"kind": "server_list_end"} if size == 8 else {}
    if op == 450 + 110:
        # NET_CUR_INFO_LOGIN = header + 48-byte G_SERVER_CUR_INFO_LOGIN.
        if size != 56 or frame[52] > 1:
            return {}
        var host := _c_string(frame, 8, 21).get_string_from_ascii()
        var port := frame.decode_s32(32)
        var group := frame.decode_s32(36)
        var channel := frame.decode_s32(40)
        var current := frame.decode_s32(44)
        var maximum := frame.decode_s32(48)
        if not host.is_valid_ip_address() or port < 1 or port > 65535 or group < 0 or group >= 20 or channel < 0 or channel >= 10 or current < 0 or maximum < 0:
            return {}
        return {"kind": "server", "host": host, "port": port, "group": group,
            "channel": channel, "current": current, "maximum": maximum, "pk": frame[52] == 1}
    if op == LOBBY + 416:
        if size != 48:
            return {}
        var host := _c_string(frame, 24, 21).get_string_from_ascii()
        var port := frame.decode_s32(20)
        var join_type := frame.decode_u32(8)
        var actor_id := frame.decode_u32(12)
        if not host.is_valid_ip_address() or port < 1 or port > 65535 or join_type > 2 or actor_id == 0:
            return {}
        return {"kind": "field_endpoint", "host": host, "port": port, "join_type": join_type,
            "actor_id": actor_id, "field_slot": frame.decode_u32(16)}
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
        132:
            # GLContrlCharJoinMsg.h::SNETREQ_GATEOUT_FB, pack(1).
            if size != 28 or frame.decode_u32(8) > 12:
                return {}
            var position := _vector(frame, 16)
            var result := frame.decode_u32(8)
            var main_id := frame.decode_u16(12)
            var sub_id := frame.decode_u16(14)
            if not position.is_finite() or (result == 0 and (main_id == 65535 or sub_id == 65535)):
                return {}
            return {"kind": "map_transition", "result": result, "native_map_id": frame.decode_u32(12),
                "main_id": main_id, "sub_id": sub_id, "position": position}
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
        160:
            if size == 12:
                return {"kind": "skill_points", "value": frame.decode_u32(8)}
        386:
            if size == 16 and frame.decode_u32(8) < 6:
                return {"kind": "stat_increment", "stat": frame.decode_u32(8), "remaining": frame.decode_u32(12)}
        402:
            if size == 16:
                return {"kind": "skill_learn_result", "native_id": frame.decode_u32(8), "result": frame.decode_u32(12)}
        922:
            if size == 12:
                return {"kind": "weather", "value": frame.decode_u32(8)}
        924:
            if size == 8:
                return {"kind": "field_reset"}
    return {}
