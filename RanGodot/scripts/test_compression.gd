extends SceneTree
const Decoder := preload("res://scripts/lzo1x.gd")

func _initialize() -> void:
    call_deferred("_run")

func check() -> bool:
    var net := root.get_node("NetworkClient")
    # lzokay 2.1.0 encodes 24 empty 110 headers followed by one 120 header.
    var blob := "16080000006e4c00209b1d00784c00110000".hex_decode()
    var frame := "1e000000aa00000001000000".hex_decode() + blob
    var headers: Array = net.call("_composite_headers", frame)
    if headers.size() != 25 or headers.count(Vector2i(110, 8)) != 24 or headers[-1] != Vector2i(120, 8):
        return false
    for n in range(blob.size()):
        if not Decoder.decode(blob.slice(0, n)).is_empty():
            return false
    if not Decoder.decode(blob + PackedByteArray([0])).is_empty():
        return false
    # Input overrun, invalid match distance and output overrun.
    for broken in ["1f020000", "4000110000", "12002000000000000000000000000000000000000000000000000000010000110000"]:
        if not Decoder.decode(broken.hex_decode()).is_empty():
            return false
    var plain := "14000000aa00000000000000080000006e000000".hex_decode()
    if net.call("_composite_headers", plain).size() != 1:
        return false
    plain.encode_u32(16, 170)
    if not net.call("_composite_headers", plain).is_empty():
        return false
    return not net.get("protocol_verified")

func _run() -> void:
    if not check():
        push_error("RAN_COMPRESSION_FAILURE")
        quit(2)
        return
    print("RAN_COMPRESSION_PASS bounded offline LZO1X and plain envelopes")
    quit(0)
