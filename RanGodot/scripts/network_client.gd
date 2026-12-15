extends Node
## Untrusted read-only RAN TCP frame splitter. Never sends auth/gameplay.
## Source: RanSource/Lib_Network/s_NetGlobal.h + RcvMsgBuffer.cpp

signal state_changed(value: String)
signal header_observed(opcode: int, byte_length: int)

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
        frame_count += 1
        header_observed.emit(opcode, frame_size)
        if opcode == NET_MSG_COMPRESS:
            if not _inspect_composite(frame_bytes):
                _abort_invalid_frame()
                return
        _pending = _pending.slice(frame_size, _pending.size())




func _inspect_composite(frame: PackedByteArray) -> bool:
    # The native C++ NET_COMPRESS has 8-byte NET_MSG_GENERIC, a bool at offset
    # 8 and 3 bytes of struct padding (sizeof=12). No LZO decode is attempted.
    if frame.size() < 12:
        return false
    var compression_flag: int = frame[8]
    if compression_flag == 1:
        return true  # Opaque, blocked LZO mode. Never interpret as plaintext.
    if compression_flag != 0:
        return false
    var offset := 12
    var subframe_count := 0
    while offset + 8 <= frame.size():
        var child_length := frame.decode_u32(offset)
        var child_opcode := frame.decode_u32(offset + 4)
        if child_length < HEADER_LENGTH or child_length > MAX_FRAME:
            return false
        if child_length > frame.size() - offset or child_opcode == NET_MSG_COMPRESS:
            return false  # no nesting or incomplete fragments
        offset += child_length
        subframe_count += 1
        # Source-enveloped packet metadata only: never expose client credentials.
        header_observed.emit(child_opcode, child_length)
    return offset == frame.size() and subframe_count > 0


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
