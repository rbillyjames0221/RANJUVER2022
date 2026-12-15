extends RefCounted
## Direction-aware native framing. The server sends no marker; clients insert
## a marker for Agent/Field only. CNetClient::SendMsgAddGarbageValue,
## CRcvMsgBuffer::getMsg/getOneMsg, CNetUser::CheckGarbageMsg.
const LZO := preload("res://scripts/lzo1x.gd")
const HEADER := 8
const MAX_FRAME := 6144
const MAX_FEED := 65536
const COMPRESS := 170
const MARKERS := ["K9IHANA", "L8IDUL", "M7HSET", "N6GNET", "O5FDASEOT"]
var error_text: String = ""
var _pending := PackedByteArray()
var _marker_index: int = 0


func reset() -> void:
    error_text = ""
    _pending.clear()
    _marker_index = 0


func buffered_bytes() -> int:
    return _pending.size()


func feed(chunk: PackedByteArray) -> Array[PackedByteArray]:
    # Drain complete frames while appending; a valid coalesced TCP burst is not
    # rejected just because it exceeds the maximum size of one partial frame.
    var frames: Array[PackedByteArray] = []
    if not error_text.is_empty():
        return frames
    if chunk.size() > MAX_FEED:
        return _reject("read budget exceeded")
    var offset := 0
    while offset < chunk.size():
        var need := HEADER - _pending.size()
        if _pending.size() >= HEADER:
            var declared := _pending.decode_u32(0)
            if declared < HEADER or declared > MAX_FRAME or _pending.decode_u32(4) > 0x7fffffff:
                return _reject("invalid frame header")
            need = declared - _pending.size()
        var take := mini(need, chunk.size() - offset)
        _pending.append_array(chunk.slice(offset, offset + take))
        offset += take
        if _pending.size() >= HEADER:
            var length := _pending.decode_u32(0)
            if length < HEADER or length > MAX_FRAME or _pending.decode_u32(4) > 0x7fffffff:
                return _reject("invalid frame header")
            if _pending.size() == length:
                if _pending.decode_u32(4) == COMPRESS and composite_frames(_pending).is_empty():
                    return _reject("invalid compression envelope")
                frames.append(_pending)
                _pending = PackedByteArray()
    return frames


func _reject(reason: String) -> Array[PackedByteArray]:
    error_text = reason
    _pending.clear()
    return []


func client_frame(frame: PackedByteArray, phase: String) -> PackedByteArray:
    if not valid_frame(frame) or phase not in ["login", "agent", "field"]:
        return PackedByteArray()
    if phase == "login":
        return frame.duplicate()
    var marker: PackedByteArray = MARKERS[_marker_index].to_ascii_buffer()
    if frame.size() + marker.size() > MAX_FRAME:
        return PackedByteArray()
    # A deterministic cycle satisfies the original no-repeat-within-two rule.
    _marker_index = (_marker_index + 1) % MARKERS.size()
    var output := frame.slice(0, HEADER)
    output.append_array(marker)
    output.append_array(frame.slice(HEADER))
    output.encode_u32(0, output.size())
    return output


static func remove_client_marker(frame: PackedByteArray) -> PackedByteArray:
    if not valid_frame(frame):
        return PackedByteArray()
    for text in MARKERS:
        var marker: PackedByteArray = text.to_ascii_buffer()
        if frame.size() >= HEADER + marker.size() and frame.slice(HEADER, HEADER + marker.size()) == marker:
            var output := frame.slice(0, HEADER)
            output.append_array(frame.slice(HEADER + marker.size()))
            output.encode_u32(0, output.size())
            return output
    return PackedByteArray()


static func valid_frame(frame: PackedByteArray) -> bool:
    return frame.size() >= HEADER and frame.size() <= MAX_FRAME and frame.decode_u32(0) == frame.size() and frame.decode_u32(4) <= 0x7fffffff


static func composite_frames(frame: PackedByteArray) -> Array[PackedByteArray]:
    var packets: Array[PackedByteArray] = []
    if not valid_frame(frame) or frame.size() < 12 or frame.decode_u32(4) != COMPRESS or frame[8] > 1:
        return packets
    var body := frame.slice(12)
    if frame[8] == 1:
        body = LZO.decode(body)
    if body.is_empty() or body.size() > MAX_FRAME:
        return []
    var offset := 0
    while offset < body.size():
        if body.size() - offset < HEADER:
            return []
        var length := body.decode_u32(offset)
        if length < HEADER or length > body.size() - offset:
            return []
        var packet := body.slice(offset, offset + length)
        if not valid_frame(packet) or packet.decode_u32(4) == COMPRESS:
            return []
        packets.append(packet)
        offset += length
    return packets
