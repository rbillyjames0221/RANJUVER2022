extends Node
## Native TCP adapter. Source/fixture compatibility does not grant authenticated
## gameplay authority, and never sets protocol_verified to true.
signal state_changed(value: String)
signal header_observed(opcode: int, byte_length: int)
signal session_changed(snapshot: Dictionary)
signal message_received(record: Dictionary, phase: String, is_local_fixture: bool)
signal state_snapshot_received(snapshot: Dictionary, revision: int, is_local_fixture: bool)
signal fixture_started()

const Messages := preload("res://scripts/legacy_messages.gd")
const Wire := preload("res://scripts/legacy_wire.gd")
const Connection := preload("res://scripts/legacy_connection.gd")
const Session := preload("res://scripts/legacy_session.gd")
const Requests := preload("res://scripts/legacy_requests.gd")
const HEADER_LENGTH := 8
const MAX_FRAME := 6144
const MAX_PENDING := 16384
const NET_MSG_COMPRESS := 170
var protocol_verified: bool = false
var status_text: String = "OFFLINE"
var frame_count: int = 0
var _connections: Dictionary = {}
var _sessions: Dictionary = {}
var _layouts: Dictionary = {}
var _fixtures: Dictionary = {}
var _connected: Dictionary = {}
var _pending_identity := PackedByteArray()


func probe_transport(host: String, port: int) -> Error:
    # Existing UI probe remains read-only and emits headers only.
    if host.is_empty() or port < 1 or port > 65535:
        return ERR_INVALID_PARAMETER
    disconnect_transport()
    var connection := Connection.new()
    var error := connection.connect_to(host, port, "login")
    if error == OK:
        _connections["probe"] = connection
        _set_status("CONNECTING (NO AUTH)")
    return error


func connect_session(host: String, port: int, profile: String, phase: String, slots: int, char_width: int) -> Error:
    # Explicit native build layout; never infer TCHAR width/roster capacity.
    if not Messages.BASE.has(profile) or phase not in ["login", "agent", "field"] or slots not in [4, 16] or char_width not in [1, 2]:
        return ERR_INVALID_PARAMETER
    if host.is_empty() or port < 1 or port > 65535:
        return ERR_INVALID_PARAMETER
    _close_role(phase)
    var connection := Connection.new()
    var error := connection.connect_to(host, port, phase)
    if error != OK:
        return error
    var session := Session.new()
    session.configure(profile, phase)
    _connections[phase] = connection
    _sessions[phase] = session
    _layouts[phase] = {"profile": profile, "slots": slots, "char_width": char_width}
    protocol_verified = false
    _set_status("%s CONNECTING / UNVERIFIED" % phase.to_upper())
    return OK


func connect_fixture(port: int, phase: String = "field", profile: String = "PH", slots: int = 16, char_width: int = 1) -> Error:
    # Explicit local development path: no host parameter, no trust elevation.
    var error := connect_session("127.0.0.1", port, profile, phase, slots, char_width)
    if error == OK:
        _fixtures[phase] = true
        fixture_started.emit()
    return error


func connect_announced_field(host: String, port: int) -> Error:
    # Receiving a redirect alone never opens another connection. The caller
    # selects the announced endpoint; the Agent socket stays connected.
    if not _sessions.has("agent") or not _layouts.has("agent"):
        return ERR_UNCONFIGURED
    var endpoint: Dictionary = _sessions.agent.field_endpoint
    if endpoint.is_empty() or endpoint.host != host or endpoint.port != port:
        return ERR_INVALID_PARAMETER
    var layout: Dictionary = _layouts.agent
    var local_fixture := _fixtures.has("agent")
    if local_fixture and host != "127.0.0.1":
        return ERR_UNAUTHORIZED
    var error := connect_session(host, port, layout.profile, "field", layout.slots, layout.char_width)
    if error == OK:
        if local_fixture:
            _fixtures.field = true
        _pending_identity = Requests.field_identity(layout.profile, endpoint.join_type, endpoint.actor_id, endpoint.field_slot)
    return error


func send_login(channel: int, user: String, password: String, random_password: String = "") -> Error:
    if not _sessions.has("agent"):
        return ERR_UNCONFIGURED
    var request: PackedByteArray = _sessions.agent.login_request(channel, user, password, random_password)
    if request.is_empty():
        return ERR_INVALID_DATA
    var error := _queue("agent", request)
    request.fill(0)
    if error == OK:
        _sessions.agent.mark_login_sent()
        _emit_session("agent")
    return error


func select_character(id: int) -> Error:
    if not _sessions.has("agent"):
        return ERR_UNCONFIGURED
    var request: PackedByteArray = _sessions.agent.join_request(id)
    if request.is_empty():
        return ERR_INVALID_DATA
    var error := _queue("agent", request)
    if error == OK:
        _sessions.agent.mark_join_sent()
        _emit_session("agent")
    return error


func send_gameplay_request(request: PackedByteArray) -> Error:
    # A tested encoder alone cannot unlock production gameplay sends.
    if not protocol_verified:
        return ERR_UNAUTHORIZED
    if not _sessions.has("field") or _pending_identity.size() > 0:
        return ERR_UNCONFIGURED
    return _queue("field", request)


func session_snapshot(phase: String) -> Dictionary:
    return _sessions[phase].snapshot() if _sessions.has(phase) else {}


func _queue(role: String, frame: PackedByteArray) -> Error:
    if not _connections.has(role):
        return ERR_UNCONFIGURED
    return _connections[role].queue_frame(frame)


func _process(_delta: float) -> void:
    for role: String in _connections.keys():
        if not _connections.has(role):
            continue
        var connection: RefCounted = _connections[role]
        var frames: Array = connection.poll()
        if connection.state == "REJECTED":
            var reason: String = connection.error_text
            _close_role(role)
            protocol_verified = false
            _set_status("REJECTED: %s" % reason.to_upper())
            continue
        if connection.state != "CONNECTED":
            continue
        if not _connected.has(role):
            _connected[role] = true
            _set_status("TCP OPEN / WIRE UNVERIFIED" if role == "probe" else "%s TCP OPEN / UNVERIFIED" % role.to_upper())
            if role == "login":
                _queue(role, Requests.server_list(_layouts[role].profile))
            elif role == "agent":
                _queue(role, Requests.random_key(_layouts[role].profile))
            elif role == "field" and not _pending_identity.is_empty():
                _queue(role, _pending_identity)
                _pending_identity.clear()
        for frame: PackedByteArray in frames:
            if not _consume(role, frame):
                _close_role(role)
                protocol_verified = false
                _set_status("REJECTED: INVALID LEGACY MESSAGE LAYOUT")
                break


func _consume(role: String, frame: PackedByteArray) -> bool:
    var packets: Array[PackedByteArray] = [frame]
    if frame.decode_u32(4) == NET_MSG_COMPRESS:
        packets = Wire.composite_frames(frame)
        if packets.is_empty():
            return false
    var records: Array[Dictionary] = []
    if _sessions.has(role):
        var layout: Dictionary = _layouts[role]
        for packet in packets:
            var record := Messages.decode(packet, layout.profile, layout.slots, layout.char_width)
            if record.is_empty() and Messages.recognizes(packet.decode_u32(4), layout.profile):
                return false
            records.append(record)
    # Validate every known message in an envelope before any state update.
    frame_count += 1
    header_observed.emit(frame.decode_u32(4), frame.size())
    if frame.decode_u32(4) == NET_MSG_COMPRESS:
        for packet in packets:
            header_observed.emit(packet.decode_u32(4), packet.size())
    if not _sessions.has(role):
        return true
    var session: RefCounted = _sessions[role]
    var before_revision: int = session.revision
    for record in records:
        if record.is_empty():
            continue
        var responses: Array = session.observe(record)
        for response: PackedByteArray in responses:
            if _queue(role, response) != OK:
                return false
        if record.kind != "encrypt_challenge":
            message_received.emit(record.duplicate(true), role, _fixtures.has(role))
    _emit_session(role)
    if session.revision != before_revision:
        state_snapshot_received.emit(session.ui_snapshot(), session.revision, _fixtures.has(role))
    return true


func _emit_session(role: String) -> void:
    if _sessions.has(role):
        var snapshot: Dictionary = _sessions[role].snapshot()
        snapshot["local_fixture"] = _fixtures.has(role)
        session_changed.emit(snapshot)
        _set_status("%s %s / %s" % [role.to_upper(), snapshot.state, "LOCAL FIXTURE" if _fixtures.has(role) else "UNVERIFIED"])


func _composite_frames(frame: PackedByteArray) -> Array[PackedByteArray]:
    return Wire.composite_frames(frame)


func _composite_headers(frame: PackedByteArray) -> Array[Vector2i]:
    var headers: Array[Vector2i] = []
    for packet in _composite_frames(frame):
        headers.append(Vector2i(packet.decode_u32(4), packet.size()))
    return headers


func decode_fixture(frame: PackedByteArray, profile: String, slots: int, char_width: int) -> Array[Dictionary]:
    # Read-only fixture API; unknown records reject the entire decoded batch.
    if not Wire.valid_frame(frame):
        return []
    var packets: Array[PackedByteArray] = [frame]
    if frame.decode_u32(4) == NET_MSG_COMPRESS:
        packets = Wire.composite_frames(frame)
    var records: Array[Dictionary] = []
    for packet in packets:
        var message := Messages.decode(packet, profile, slots, char_width)
        if message.is_empty():
            return []
        records.append(message)
    return records


func _close_role(role: String) -> void:
    if _connections.has(role):
        _connections[role].close()
        _connections.erase(role)
    if _sessions.has(role):
        _sessions[role].clear_secrets()
        _sessions.erase(role)
    _layouts.erase(role)
    _fixtures.erase(role)
    _connected.erase(role)
    if role == "field":
        _pending_identity.fill(0)
        _pending_identity.clear()


func disconnect_transport() -> void:
    for role: String in _connections.keys():
        _close_role(role)
    frame_count = 0
    protocol_verified = false
    _set_status("OFFLINE")


func _set_status(value: String) -> void:
    if value != status_text:
        status_text = value
        state_changed.emit(value)
