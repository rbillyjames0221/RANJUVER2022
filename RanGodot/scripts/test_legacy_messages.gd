extends SceneTree
## Synthetic Win32 layouts derived from the repository headers. No credentials.
func _initialize() -> void:
    call_deferred("_run")


func packet(size: int, opcode: int) -> PackedByteArray:
    var data := PackedByteArray()
    data.resize(size)
    data.encode_u32(0, size)
    data.encode_u32(4, opcode)
    return data


func check() -> bool:
    var net: Variant = root.get_node("NetworkClient")
    var state: Variant = root.get_node("GameState")
    var before: Dictionary = state.stats.duplicate()
    for width in [1, 2]:
        var login := packet(56 if width == 1 else 76, 2075)
        login.encode_u16(30 if width == 1 else 50, 12)
        login.encode_s32(login.size() - 4, 411)
        var messages: Array = net.decode_fixture(login, "PH", 16, width)
        if messages.size() != 1 or messages[0].result != 12 or messages[0].game_version != 411:
            return false
        if not net.decode_fixture(login, "PH", 16, 3 - width).is_empty():
            return false
    var roster := packet(76, 2273)
    roster.encode_u32(8, 2)
    roster.encode_u32(12, 91)
    roster.encode_u32(16, 92)
    var rows: Array = net.decode_fixture(roster, "PH", 16, 1)
    if rows.size() != 1 or rows[0].ids != PackedInt32Array([91, 92]):
        return false
    for invalid in [-1, 17]:
        roster.encode_s32(8, invalid)
        if not net.decode_fixture(roster, "PH", 16, 1).is_empty():
            return false
    var move := packet(44, 3060)
    move.encode_u32(8, 81)
    move.encode_float(16, 20)
    move.encode_float(36, 30)
    var sp := packet(10, 3074)
    sp.encode_u16(8, 200)
    var money := packet(16, 3073)
    money.encode_s64(8, 9876543210)
    var body := move + sp + money + packet(16, 3072) + packet(12, 3075) + packet(12, 3839) + packet(8, 3841)
    var batch := packet(12, 170) + body
    batch.encode_u32(0, batch.size())
    var events: Array = net.decode_fixture(batch, "PH", 16, 1)
    if events.size() != 7 or events[0].start != Vector3(2, 0, 0) or events[0].goal != Vector3(0, 0, -3):
        return false
    if events[1].value != 200 or events[2].value != 9876543210 or events[6].kind != "field_reset":
        return false
    if not net.decode_fixture(batch, "unknown", 16, 1).is_empty():
        return false
    for i in range(batch.size()):
        if not net.decode_fixture(batch.slice(0, i), "PH", 16, 1).is_empty():
            return false
    batch.encode_u32(batch.size() - 4, 0)
    if not net.decode_fixture(batch, "PH", 16, 1).is_empty():
        return false
    move.encode_float(16, NAN)
    return net.decode_fixture(move, "PH", 16, 1).is_empty() and not net.protocol_verified and before == state.stats


func _run() -> void:
    if not check():
        push_error("Legacy message fixture failed")
        quit(2)
        return
    print("LEGACY_MESSAGES_PASS nine receive layouts, invalid input rejected, no state changes")
    quit(0)
