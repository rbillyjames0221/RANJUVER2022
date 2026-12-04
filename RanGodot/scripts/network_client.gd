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
        frame_count += 1
        header_observed.emit(opcode, frame_size)
        _pending = _pending.slice(frame_size, _pending.size())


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
