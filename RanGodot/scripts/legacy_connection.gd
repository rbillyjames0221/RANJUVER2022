extends RefCounted
## One nonblocking TCP stream. Separate instances preserve simultaneous Agent
## and Field connections like CNetClient::m_pNetAgent/m_pNetField.
const Wire := preload("res://scripts/legacy_wire.gd")
const MAX_SEND_QUEUE := 32768
const IO_BUDGET := 32768
var phase: String = "login"
var state: String = "OFFLINE"
var error_text: String = ""
var frame_count: int = 0
var bytes_sent: int = 0
var bytes_received: int = 0
var timeout_ms: int = 15000
var _tcp := StreamPeerTCP.new()
var _wire := Wire.new()
var _outgoing: Array[PackedByteArray] = []
var _send_offset: int = 0
var _queued_bytes: int = 0
var _started_ms: int = 0
var _last_receive_ms: int = 0
var _last_send_ms: int = 0


func connect_to(host: String, port: int, role: String) -> Error:
    if host.is_empty() or port < 1 or port > 65535 or role not in ["login", "agent", "field"]:
        return ERR_INVALID_PARAMETER
    close()
    phase = role
    _started_ms = Time.get_ticks_msec()
    _last_receive_ms = _started_ms
    _last_send_ms = _started_ms
    var result := _tcp.connect_to_host(host, port)
    if result == OK:
        state = "CONNECTING"
    else:
        _fail("TCP connection failed")
    return result


func queue_frame(frame: PackedByteArray) -> Error:
    if state != "CONNECTED":
        return ERR_UNCONFIGURED
    if not Wire.valid_frame(frame):
        return ERR_INVALID_DATA
    # Reserve worst-case marker size before advancing the marker cycle.
    if _queued_bytes + frame.size() + (9 if phase != "login" else 0) > MAX_SEND_QUEUE:
        return ERR_OUT_OF_MEMORY
    var encoded := _wire.client_frame(frame, phase)
    if encoded.is_empty():
        return ERR_INVALID_DATA
    if _outgoing.is_empty():
        _last_send_ms = Time.get_ticks_msec()
    _outgoing.append(encoded)
    _queued_bytes += encoded.size()
    return OK


func queued_bytes() -> int:
    return _queued_bytes


func buffered_bytes() -> int:
    return _wire.buffered_bytes()


func poll() -> Array[PackedByteArray]:
    var output: Array[PackedByteArray] = []
    if state not in ["CONNECTING", "CONNECTED"]:
        return output
    _tcp.poll()
    var socket_state := _tcp.get_status()
    var now := Time.get_ticks_msec()
    if socket_state == StreamPeerTCP.STATUS_CONNECTING:
        if now - _started_ms > timeout_ms:
            _fail("TCP connection timed out")
        return output
    if socket_state != StreamPeerTCP.STATUS_CONNECTED:
        _fail("truncated TCP frame" if _wire.buffered_bytes() > 0 else "TCP disconnected")
        return output
    state = "CONNECTED"
    var budget := IO_BUDGET
    while not _outgoing.is_empty() and budget > 0:
        var front := _outgoing[0]
        var end := mini(front.size(), _send_offset + budget)
        var sent: Array = _tcp.put_partial_data(front.slice(_send_offset, end))
        if sent[0] != OK:
            _fail("TCP send failed")
            return []
        var count: int = sent[1]
        if count < 0 or count > end - _send_offset:
            _fail("invalid TCP send count")
            return []
        if count == 0:
            break
        _send_offset += count
        _queued_bytes -= count
        bytes_sent += count
        _last_send_ms = now
        budget -= count
        if _send_offset == front.size():
            _outgoing.pop_front()
            _send_offset = 0
    if not _outgoing.is_empty() and now - _last_send_ms > timeout_ms:
        _fail("TCP send queue timed out")
        return []
    budget = IO_BUDGET
    while budget > 0 and _tcp.get_available_bytes() > 0:
        var wanted := mini(mini(_tcp.get_available_bytes(), 4096), budget)
        var received: Array = _tcp.get_data(wanted)
        if received[0] != OK or not received[1] is PackedByteArray:
            _fail("TCP receive failed")
            return []
        var chunk: PackedByteArray = received[1]
        if chunk.is_empty():
            break
        budget -= chunk.size()
        bytes_received += chunk.size()
        _last_receive_ms = now
        var frames := _wire.feed(chunk)
        if not _wire.error_text.is_empty():
            _fail(_wire.error_text)
            return []
        output.append_array(frames)
    if _wire.buffered_bytes() > 0 and now - _last_receive_ms > timeout_ms:
        _fail("partial frame timed out")
        return []
    frame_count += output.size()
    return output


func _fail(reason: String) -> void:
    _tcp.disconnect_from_host()
    _outgoing.clear()
    _queued_bytes = 0
    _send_offset = 0
    _wire.reset()
    error_text = reason
    state = "REJECTED"


func close() -> void:
    _tcp.disconnect_from_host()
    _wire.reset()
    _outgoing.clear()
    _queued_bytes = 0
    _send_offset = 0
    error_text = ""
    state = "OFFLINE"
    frame_count = 0
    bytes_sent = 0
    bytes_received = 0
