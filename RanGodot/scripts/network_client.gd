extends Node
## Untrusted read-only RAN TCP frame splitter. Never sends auth/gameplay.
## Source: RanSource/Lib_Network/s_NetGlobal.h + RcvMsgBuffer.cpp

signal state_changed(value: String)
signal header_observed(opcode: int, byte_length: int)

const Messages := preload("res://scripts/legacy_messages.gd")
const LZO := preload("res://scripts/lzo1x.gd")
const HEADER_LENGTH: int = 8
const MAX_FRAME: int = 6144
const MAX_PENDING: int = 16384
const NET_MSG_COMPRESS: int = 170

var protocol_verified: bool = false
var status_text: String = "OFFLINE"
var frame_count: int = 0
var _tcp := StreamPeerTCP.new()
var _pending: PackedByteArray = PackedByteArray()


func probe_transport(host: String, port: int) -> Error:
    if host.is_empty() or port < 1 or port > 65535:
        return ERR_INVALID_PARAMETER
    disconnect_transport()
    var err: Error = _tcp.connect_to_host(host, port)
    if err == OK:
        _set_status("CONNECTING (NO AUTH)")
    return err


func _process(_delta: float) -> void:
    if status_text == "OFFLINE":
        return
    _tcp.poll()
    var state: StreamPeerTCP.Status = _tcp.get_status()
    if state == StreamPeerTCP.STATUS_CONNECTED:
        if status_text == "CONNECTING (NO AUTH)":
            _set_status("TCP OPEN / WIRE UNVERIFIED")
        _poll_frames()
    elif state == StreamPeerTCP.STATUS_ERROR or state == StreamPeerTCP.STATUS_NONE:
        disconnect_transport()


func _poll_frames() -> void:
    var available := _tcp.get_available_bytes()
    if available <= 0:
        return
    if _pending.size() + available > MAX_PENDING:
        _abort_invalid_frame()
        return
    var received: Array = _tcp.get_data(mini(available, 4096))
    if received[0] != OK or not received[1] is PackedByteArray:
        _abort_invalid_frame()
        return
    _pending.append_array(received[1])
    while _pending.size() >= HEADER_LENGTH:
        var frame_size: int = _pending.decode_u32(0)
        var opcode: int = _pending.decode_u32(4)
        if frame_size < HEADER_LENGTH or frame_size > MAX_FRAME:
            _abort_invalid_frame()
            return
        if _pending.size() < frame_size:
            break
        var frame_bytes: PackedByteArray = _pending.slice(0, frame_size)
        var children: Array[Vector2i] = []
        if opcode == NET_MSG_COMPRESS:
            children = _composite_headers(frame_bytes)
            if children.is_empty():
                _abort_invalid_frame()
                return
        frame_count += 1
        header_observed.emit(opcode, frame_size)
        for header in children:
            header_observed.emit(header.x, header.y)
        _pending = _pending.slice(frame_size, _pending.size())


func _composite_frames(frame: PackedByteArray) -> Array[PackedByteArray]:
    # Validate the whole batch before notifying any listeners. The original
    # NET_COMPRESS wrapper is 8 bytes of header, one flag and three pad bytes.
    var packets: Array[PackedByteArray] = []
    if frame.size() < 12 or frame.size() > MAX_FRAME or frame[8] > 1:
        return []
    if frame.decode_u32(0) != frame.size() or frame.decode_u32(4) != NET_MSG_COMPRESS:
        return []
    var body := frame.slice(12)
    if frame[8] == 1:
        var compressed_length := body.size()
        body = LZO.decode(body)
        if body.size() < compressed_length:
            return []
    var offset := 0
    while offset < body.size():
        if body.size() - offset < HEADER_LENGTH:
            return []
        var length := body.decode_u32(offset)
        var opcode := body.decode_u32(offset + 4)
        if length < HEADER_LENGTH or length > body.size() - offset or opcode == NET_MSG_COMPRESS or opcode > 0x7fffffff:
            return []
        packets.append(body.slice(offset, offset + length))
        offset += length
    return packets


func _composite_headers(frame: PackedByteArray) -> Array[Vector2i]:
    var headers: Array[Vector2i] = []
    for packet in _composite_frames(frame):
        headers.append(Vector2i(packet.decode_u32(4), packet.size()))
    return headers


func decode_fixture(frame: PackedByteArray, profile: String, slots: int, char_width: int) -> Array[Dictionary]:
    # Only accept an explicitly selected wire layout. Reject an unsupported
    # composite atomically, without emitting events or modifying GameState.
    if frame.size() < HEADER_LENGTH or frame.size() > MAX_FRAME:
        return []
    var packets: Array[PackedByteArray] = [frame]
    if frame.decode_u32(4) == NET_MSG_COMPRESS:
        packets = _composite_frames(frame)
    var records: Array[Dictionary] = []
    for packet in packets:
        var message := Messages.decode(packet, profile, slots, char_width)
        if message.is_empty():
            return []
        records.append(message)
    return records


func _abort_invalid_frame() -> void:
    _tcp.disconnect_from_host()
    _pending.clear()
    protocol_verified = false
    _set_status("REJECTED: INVALID LEGACY WIRE FRAME")


func disconnect_transport() -> void:
    _tcp.disconnect_from_host()
    _pending.clear()
    frame_count = 0
    protocol_verified = false
    _set_status("OFFLINE")


func _set_status(value: String) -> void:
    if value != status_text:
        status_text = value
        state_changed.emit(value)
