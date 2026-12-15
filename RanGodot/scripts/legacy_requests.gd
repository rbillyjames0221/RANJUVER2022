extends RefCounted
## Native Win32 layouts from Lib_Network/s_NetGlobal.h and
## s_NetClientMsg{,Login}.cpp. Credential buffers never enter log messages.
const Messages := preload("res://scripts/legacy_messages.gd")
const Tea := preload("res://scripts/legacy_tea.gd")


static func packet(opcode: int, length: int = 8) -> PackedByteArray:
    var bytes := PackedByteArray()
    if opcode < 0 or opcode > 0x7fffffff or length < 8 or length > 6144:
        return bytes
    bytes.resize(length)
    bytes.encode_u32(0, length)
    bytes.encode_u32(4, opcode)
    return bytes


static func _opcode(profile: String, offset: int) -> int:
    return int(Messages.BASE[profile]) + offset if Messages.BASE.has(profile) else -1


static func version(patch_version: int, game_version: int) -> PackedByteArray:
    if patch_version < 0 or game_version < 0 or patch_version > 0x7fffffff or game_version > 0x7fffffff:
        return PackedByteArray()
    var bytes := packet(110, 16)
    bytes.encode_s32(8, patch_version)
    bytes.encode_s32(12, game_version)
    return bytes


static func server_list(profile: String) -> PackedByteArray:
    return packet(_opcode(profile, 450 + 100))


static func random_key(profile: String) -> PackedByteArray:
    return packet(_opcode(profile, 950 + 150))


static func character_list(profile: String) -> PackedByteArray:
    return packet(_opcode(profile, 950 + 305))


static func character_detail(profile: String, id: int) -> PackedByteArray:
    return _id_request(profile, 950 + 302, id)


static func join_character(profile: String, id: int) -> PackedByteArray:
    return _id_request(profile, 950 + 411, id)


static func _id_request(profile: String, offset: int, id: int) -> PackedByteArray:
    if id <= 0 or id > 0x7fffffff:
        return PackedByteArray()
    var bytes := packet(_opcode(profile, offset), 12)
    if not bytes.is_empty():
        bytes.encode_s32(8, id)
    return bytes


static func login(profile: String, channel: int, user: String, password: String, random_password: String, challenge: PackedByteArray) -> PackedByteArray:
    # LoginPage.cpp selects other structs for China/Japan/Thailand/Global.
    # Do not accidentally send NET_LOGIN_DATA to those regional services.
    if profile in ["CH", "JP", "TH", "GS"] or channel < 0 or channel >= 10 or user.is_empty() or password.is_empty() or challenge.is_empty():
        return PackedByteArray()
    var fields: Array[PackedByteArray] = []
    for text in [random_password, password, user]:
        for index in text.length():
            if text.unicode_at(index) == 0 or text.unicode_at(index) > 127:
                return PackedByteArray()
        var bytes: PackedByteArray = text.to_ascii_buffer()
        # Windows ANSI code pages are regional; explicitly support ASCII until
        # a deployment's code page is supplied instead of corrupting Unicode.
        if bytes.get_string_from_ascii() != text or bytes.has(0):
            return PackedByteArray()
        fields.append(bytes)
    fields.append(challenge)
    var output := packet(_opcode(profile, 950 + 107), 76)
    if output.is_empty():
        return output
    output.encode_s32(8, channel)
    var capacities := [7, 21, 21, 13]
    var offsets := [12, 19, 40, 61]
    for i in 4:
        var encrypted := Tea.encrypt_field(fields[i], capacities[i])
        if encrypted.is_empty():
            return PackedByteArray()
        for j in encrypted.size():
            output[offsets[i] + j] = encrypted[j]
    return output


static func inventory_cell(profile: String, operation: String, x: int, y: int, slot: int = -1) -> PackedByteArray:
    # GLContrlInvenMsg.h, pack(1). Native drag/drop is a hold/ack sequence;
    # there is deliberately no invented one-packet "move_item" operation.
    const OPERATIONS := {"take_to_hand": 303, "put_from_hand": 308,
        "equip": 311, "use_consumable": 400, "learn_book": 401}
    if not OPERATIONS.has(operation) or x < 0 or x >= 6 or y < 0 or y >= 30:
        return PackedByteArray()
    if operation == "equip" and (slot < 0 or slot >= 19):
        return PackedByteArray()
    var length := 16 if operation in ["equip", "put_from_hand"] else 12
    var output := packet(_opcode(profile, 1900 + OPERATIONS[operation]), length)
    if output.is_empty():
        return output
    output.encode_u16(8, x)
    output.encode_u16(10, y)
    if operation == "equip":
        output.encode_u32(12, slot)
    # bUseVietnamInven remains explicitly FALSE for standard inventory.
    return output


static func allocate_stat(profile: String, stat: String) -> PackedByteArray:
    # GLCharDefine.h::EMSTATS includes INT even when the current UI hides it.
    const STATS := {"pow": 0, "str": 1, "spi": 2, "dex": 3, "int": 4, "sta": 5}
    if not STATS.has(stat):
        return PackedByteArray()
    var output := packet(_opcode(profile, 1900 + 385), 12)
    if not output.is_empty():
        output.encode_u32(8, STATS[stat])
    return output


static func upgrade_skill(profile: String, native_id: int) -> PackedByteArray:
    # GLContrlSkillMsg.h::SNETPC_REQ_SKILLUP; SNATIVEID is two packed WORDs.
    if native_id < 0 or native_id >= 0xffffffff:
        return PackedByteArray()
    var output := packet(_opcode(profile, 1900 + 403), 12)
    if not output.is_empty():
        output.encode_u32(8, native_id)
    return output


static func heartbeat(phase: String, challenge: PackedByteArray = PackedByteArray()) -> PackedByteArray:
    if phase not in ["login", "agent", "field"]:
        return PackedByteArray()
    var output := packet(161, 24)
    if phase == "agent":
        if challenge.is_empty():
            return PackedByteArray()
        var encrypted := Tea.encrypt_fixed(challenge) if challenge.size() == 13 else Tea.encrypt_field(challenge, 13)
        if encrypted.is_empty():
            return PackedByteArray()
        for i in encrypted.size():
            output[8 + i] = encrypted[i]
    return output


static func field_identity(profile: String, join_type: int, actor_id: int, field_slot: int) -> PackedByteArray:
    if join_type < 0 or join_type > 2 or actor_id <= 0 or actor_id > 0xffffffff or field_slot < 0 or field_slot > 0xffffffff:
        return PackedByteArray()
    var output := packet(_opcode(profile, 950 + 417), 24)
    if output.is_empty():
        return output
    output.encode_u32(8, join_type)
    output.encode_u32(12, actor_id)
    output.encode_u32(16, field_slot)
    # CNetClient::MsgCryptKey hard-codes both fields to one in this revision.
    output.encode_u16(20, 1)
    output.encode_u16(22, 1)
    return output


static func movement(profile: String, state: int, start: Vector3, goal: Vector3) -> PackedByteArray:
    # GLContrlPcMsg.h::SNETPC_GOTO is pack(1), 36 bytes. Inverse of
    # coord_math.position_to_godot: current source-unit factor 0.1, Z flip.
    if not start.is_finite() or not goal.is_finite() or state < 0 or state > 0xffffffff:
        return PackedByteArray()
    var output := packet(_opcode(profile, 1900 + 142), 36)
    if output.is_empty():
        return output
    output.encode_u32(8, state)
    var offset := 12
    for p: Vector3 in [start, goal]:
        output.encode_float(offset, p.x * 10.0)
        output.encode_float(offset + 4, p.y * 10.0)
        output.encode_float(offset + 8, -p.z * 10.0)
        offset += 12
    return output


static func gate_request(profile: String, gate_id: int) -> PackedByteArray:
    # GLContrlCharJoinMsg.h::SNETREQ_GATEOUT_REQ carries the SOURCE gate ID.
    if gate_id < 0 or gate_id >= 0xffffffff:
        return PackedByteArray()
    var output := packet(_opcode(profile, 1900 + 130), 12)
    if not output.is_empty():
        output.encode_u32(8, gate_id)
    return output


static func land_in(profile: String) -> PackedByteArray:
    return packet(_opcode(profile, 1900 + 133))


static func world_ready(profile: String) -> PackedByteArray:
    return packet(_opcode(profile, 1900 + 134))
