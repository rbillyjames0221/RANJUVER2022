extends SceneTree
## Source-compiled golden vectors, framing adversaries, and real loopback TCP.
const Tea := preload("res://scripts/legacy_tea.gd")
const Wire := preload("res://scripts/legacy_wire.gd")
const Requests := preload("res://scripts/legacy_requests.gd")
const Messages := preload("res://scripts/legacy_messages.gd")
const Session := preload("res://scripts/legacy_session.gd")
const UIState := preload("res://scripts/ui_state.gd")
var failures: Array[String] = []
var golden: Dictionary = {}
var net: Node
var state: Node
var ui := UIState.new()
var parsers: Dictionary = {}
var gauge_snapshots: Array[Dictionary] = []


func _initialize() -> void:
    call_deferred("_run")


func expect(value: bool, description: String) -> bool:
    if not value:
        failures.append(description)
        push_error("NATIVE_PROTOCOL: " + description)
    return value


func _run() -> void:
    net = root.get_node("NetworkClient")
    state = root.get_node("GameState")
    state.stats_changed.connect(func(data: Dictionary) -> void: gauge_snapshots.append(data.duplicate(true)))
    net.set_process(false)
    golden = JSON.parse_string(FileAccess.get_file_as_string("res://tests/fixtures/native_protocol.json"))
    _golden_tests()
    _wire_tests()
    _session_tests()
    await _tcp_tests()
    net.disconnect_transport()
    if failures.is_empty():
        print("NATIVE_PROTOCOL_PASS original C++ vectors; fragmented login/roster/Agent+Field TCP; HUD reducer; malformed input; authority remains locked")
        quit(0)
    else:
        quit(2)


func _golden_tests() -> void:
    for vector: Dictionary in golden.tea_fields:
        var plain: PackedByteArray = vector.plain_hex.hex_decode()
        var encrypted := Tea.encrypt_field(plain, int(vector.capacity))
        expect(encrypted.hex_encode() == vector.encrypted_hex, "native minTea fixed field capacity %d length %d" % [vector.capacity, plain.size()])
        if vector.native_return:
            var length := maxi(8, int((plain.size() + 3) / 4.0) * 4)
            var padded := plain.duplicate()
            padded.resize(length)
            expect(Tea.transform(encrypted.slice(0, length), true) == padded, "native field decryption")
    var challenge := "abcdefghijkl".to_ascii_buffer()
    expect(Requests.login("PH", 3, "fixtureuser", "fixturepw", "123456", challenge).hex_encode() == golden.login_hex, "76-byte native login fixture")
    expect(Requests.version(7, 411).hex_encode() == golden.version_hex, "native version fixture")
    expect(Requests.field_identity("PH", 0, 77, 19).hex_encode() == golden.identity_hex, "native field identity fixture")
    var heartbeat := Requests.heartbeat("agent", challenge)
    expect(heartbeat.hex_encode() == golden.heartbeat_first_hex, "native first heartbeat fixture")
    expect(Requests.heartbeat("agent", heartbeat.slice(8, 21)).hex_encode() == golden.heartbeat_second_hex, "native chained heartbeat fixture")
    expect(Requests.login("JP", 0, "u", "p", "", challenge).is_empty(), "regional login ABI must be selected")
    expect(Requests.login("PH", 10, "u", "p", "", challenge).is_empty(), "channel bounds")
    expect(Requests.login("PH", 0, "", "p", "", challenge).is_empty(), "empty user rejected")
    expect(Requests.login("PH", 0, "ユーザー", "p", "", challenge).is_empty(), "unselected ANSI codepage rejected")
    expect(Requests.login("PH", 0, "u".repeat(21), "p", "", challenge).is_empty(), "native credential field capacity")
    expect(Requests.inventory_cell("PH", "equip", 5, 29, 18).size() == 16, "native accessory slot survives UI mapping")
    expect(Requests.inventory_cell("PH", "equip", 5, 29, 19).is_empty(), "hold slot cannot be equipped")
    expect(Requests.inventory_cell("PH", "use_consumable", 6, 0).is_empty(), "inventory column bounds")
    expect(Requests.allocate_stat("PH", "dex").decode_u32(8) == 3, "native EMSTATS mapping")
    var move := Requests.movement("PH", 1, Vector3(1, 2, 3), Vector3(4, 5, 6))
    expect(move.size() == 36 and move.decode_float(12) == 10 and move.decode_float(20) == -30, "native movement coordinates")
    expect(Requests.movement("PH", 1, Vector3(NAN, 0, 0), Vector3.ZERO).is_empty(), "nonfinite movement rejected")
    var gate := Requests.packet(3049, 28)
    gate.encode_u16(12, 1)
    gate.encode_u16(14, 7)
    gate.encode_float(16, 100.0)
    gate.encode_float(20, 20.0)
    gate.encode_float(24, -30.0)
    var transition := Messages.decode(gate, "PH", 16, 1)
    expect(transition.get("native_map_id") == 458753 and transition.get("position") == Vector3(10, 2, 3), "native gate map ID and position")
    expect(Requests.gate_request("PH", 9).decode_u32(4) == 3047 and Requests.gate_request("PH", 9).decode_u32(8) == 9, "source gate request encoding")
    expect(Requests.land_in("PH").decode_u32(4) == 3050 and Requests.world_ready("PH").decode_u32(4) == 3051, "land-in then ready native opcodes")


func _wire_tests() -> void:
    var version: PackedByteArray = golden.version_hex.hex_decode()
    var combined := version + version + Requests.packet(160)
    for split in range(combined.size() + 1):
        var parser := Wire.new()
        var frames := parser.feed(combined.slice(0, split))
        frames.append_array(parser.feed(combined.slice(split)))
        expect(frames.size() == 3 and parser.buffered_bytes() == 0, "stream split offset %d" % split)
    var one_byte := Wire.new()
    var count := 0
    for byte in combined:
        count += one_byte.feed(PackedByteArray([byte])).size()
    expect(count == 3, "one-byte TCP fragmentation")
    var burst := PackedByteArray()
    for _i in 3000:
        burst.append_array(version)
    var burst_parser := Wire.new()
    expect(burst_parser.feed(burst).size() == 3000 and burst_parser.buffered_bytes() == 0, "large coalesced burst is drained within frame memory bound")
    var marker_codec := Wire.new()
    var prior: Array[PackedByteArray] = []
    for _i in 20:
        var marked := marker_codec.client_frame(version, "agent")
        expect(Wire.remove_client_marker(marked) == version, "native client marker removal")
        var marker := marked.slice(8, marked.size() - version.size() + 8)
        expect(not prior.has(marker), "native last-two marker nonrepetition")
        prior.append(marker)
        if prior.size() > 2:
            prior.pop_front()
    expect(marker_codec.client_frame(version, "login") == version, "login directory sends no marker")
    expect(Wire.remove_client_marker(version).is_empty(), "absent marker rejected by server fixture")
    for size in [0, 7, 6145, 0xffffffff]:
        var bad := Requests.packet(110)
        bad.encode_u32(0, size)
        var parser := Wire.new()
        expect(parser.feed(bad).is_empty() and not parser.error_text.is_empty(), "invalid declared frame length %d" % size)
    var corrupt := Requests.packet(110)
    corrupt.encode_u32(4, 0xffffffff)
    var parser := Wire.new()
    expect(parser.feed(corrupt).is_empty() and not parser.error_text.is_empty(), "negative native enum rejected")
    expect(parser.feed(version).is_empty(), "rejected stream cannot silently resume")
    var nested := _batch([_batch([version])])
    expect(Wire.composite_frames(nested).is_empty(), "nested compression rejected")
    var invalid_flag := _batch([version])
    invalid_flag[8] = 2
    expect(Wire.composite_frames(invalid_flag).is_empty(), "invalid compression bool rejected")


func _session_tests() -> void:
    var session := Session.new()
    session.configure("PH", "agent")
    expect(session.login_request(0, "u", "p").is_empty(), "login blocked before challenge")
    session.observe({"kind": "login_feedback", "result": 0})
    expect(session.state == "AWAITING_HANDSHAKE", "unsolicited success cannot advance session")
    session.observe({"kind": "encrypt_challenge", "challenge": "abcdefghijkl".to_ascii_buffer()})
    session.observe({"kind": "crypt_key", "key": 999, "direction": 3})
    expect(session.state == "READY_FOR_LOGIN", "native handshake reducer ready")
    expect(not session.snapshot().has("challenge"), "status does not expose raw challenge")
    session.mark_login_sent()
    var replies := session.observe({"kind": "login_feedback", "result": 0})
    expect(replies.size() == 1 and replies[0] == Requests.character_list("PH"), "accepted login requests native roster")
    session.observe({"kind": "character_ids", "ids": PackedInt32Array([91, 92])})
    expect(session.join_request(93).is_empty() and not session.join_request(91).is_empty(), "join requires received character ID")
    expect(not net.protocol_verified, "handshake fixtures never establish production authority")
    expect(net.send_gameplay_request(Requests.allocate_stat("PH", "pow")) == ERR_UNAUTHORIZED, "unverified gameplay remains blocked")
    expect(not state.apply_authoritative_ui_snapshot({"stats": {"money": 5}}, 1), "unverified UI state remains blocked")
    var rejected := Session.new()
    rejected.configure("PH", "agent")
    rejected.observe({"kind": "crypt_key", "key": 1, "direction": 1})
    rejected.observe({"kind": "encrypt_challenge", "challenge": "abcdefghijkl".to_ascii_buffer()})
    rejected.mark_login_sent()
    rejected.observe({"kind": "login_feedback", "result": 5})
    rejected.observe({"kind": "character_ids", "ids": PackedInt32Array([999])})
    rejected.observe({"kind": "field_endpoint", "host": "127.0.0.1", "port": 1234})
    expect(rejected.state == "LOGIN_REJECTED" and rejected.character_ids.is_empty() and rejected.field_endpoint.is_empty(), "failed login cannot accept stale roster or redirect")
    expect(not rejected.login_request(0, "fixtureuser", "fixturepw").is_empty(), "explicit retry after rejected login remains possible")


func _batch(frames: Array[PackedByteArray]) -> PackedByteArray:
    var output := Requests.packet(170, 12)
    for frame in frames:
        output.append_array(frame)
    output.encode_u32(0, output.size())
    return output


func _wait_for(condition: Callable, label: String) -> bool:
    var deadline := Time.get_ticks_msec() + 3000
    while Time.get_ticks_msec() < deadline:
        net._process(0.0)
        if condition.call():
            return true
        await process_frame
    return expect(false, label + " timed out")


func _receive(peer: StreamPeerTCP, wanted: int) -> Array[PackedByteArray]:
    var output: Array[PackedByteArray] = []
    if not parsers.has(peer.get_instance_id()):
        parsers[peer.get_instance_id()] = Wire.new()
    var parser: RefCounted = parsers[peer.get_instance_id()]
    var deadline := Time.get_ticks_msec() + 3000
    while output.size() < wanted and Time.get_ticks_msec() < deadline:
        net._process(0.0)
        peer.poll()
        if peer.get_available_bytes() > 0:
            var received := peer.get_data(peer.get_available_bytes())
            if received[0] == OK:
                output.append_array(parser.feed(received[1]))
        await process_frame
    expect(output.size() == wanted, "loopback received %d expected %d frames" % [output.size(), wanted])
    var plain: Array[PackedByteArray] = []
    for frame in output:
        plain.append(Wire.remove_client_marker(frame))
    return plain


func _tcp_tests() -> void:
    var agent_server := TCPServer.new()
    if not expect(agent_server.listen(0, "127.0.0.1") == OK, "loopback Agent listen"):
        return
    expect(net.connect_fixture(agent_server.get_local_port(), "agent") == OK, "loopback Agent connect")
    if not await _wait_for(func() -> bool: return agent_server.is_connection_available(), "Agent accept"):
        agent_server.stop()
        return
    var agent := agent_server.take_connection()
    var initial := await _receive(agent, 1)
    if not initial.is_empty():
        expect(initial[0] == Requests.random_key("PH"), "socket sends native random-key request")
    var crypt := Requests.packet(140, 12)
    crypt.encode_u16(8, 3)
    crypt.encode_u16(10, 777)
    var challenge := Requests.packet(2127, 24)
    for i in 12:
        challenge[8 + i] = "abcdefghijkl".to_ascii_buffer()[i]
    var welcome: PackedByteArray = golden.version_hex.hex_decode() + crypt + challenge
    # Deliver the whole native welcome as individual TCP writes/reads.
    for byte in welcome:
        expect(agent.put_data(PackedByteArray([byte])) == OK, "loopback fragmented welcome write")
        net._process(0.0)
        await process_frame
    if not await _wait_for(func() -> bool: return net.session_snapshot("agent").get("state") == "READY_FOR_LOGIN", "native handshake"):
        agent.disconnect_from_host()
        agent_server.stop()
        return
    expect(net.send_login(3, "fixtureuser", "fixturepw", "123456") == OK, "explicit fixture login")
    var login := await _receive(agent, 1)
    if not login.is_empty():
        expect(login[0].hex_encode() == golden.login_hex, "TCP login matches original C++ bytes")
    # Chained Agent heartbeat fields match native in-place encryption.
    for expected: String in [golden.heartbeat_first_hex, golden.heartbeat_second_hex]:
        agent.put_data(Requests.packet(160))
        var answer := await _receive(agent, 1)
        if not answer.is_empty():
            expect(answer[0].hex_encode() == expected, "TCP native heartbeat answer")
    var feedback := Requests.packet(2075, 56)
    feedback.encode_u16(32, 2)
    var roster := Requests.packet(2273, 76)
    roster.encode_s32(8, 2)
    roster.encode_s32(12, 91)
    roster.encode_s32(16, 92)
    agent.put_data(_batch([feedback, roster]))
    var details := await _receive(agent, 3)
    if details.size() == 3:
        expect(details[0] == Requests.character_list("PH"), "native roster request after login feedback")
        expect(details[1] == Requests.character_detail("PH", 91) and details[2] == Requests.character_detail("PH", 92), "native character detail requests")
    expect(net.select_character(91) == OK, "native character selection")
    var selection := await _receive(agent, 1)
    if not selection.is_empty():
        expect(selection[0] == Requests.join_character("PH", 91), "native character join packet")
    var field_server := TCPServer.new()
    if not expect(field_server.listen(0, "127.0.0.1") == OK, "loopback Field listen"):
        agent.disconnect_from_host()
        agent_server.stop()
        return
    var redirect := Requests.packet(2383, 48)
    redirect.encode_u32(12, 77)
    redirect.encode_u32(16, 19)
    redirect.encode_s32(20, field_server.get_local_port())
    var host := "127.0.0.1".to_ascii_buffer()
    for i in host.size():
        redirect[24 + i] = host[i]
    agent.put_data(redirect)
    await _wait_for(func() -> bool: return net.session_snapshot("agent").get("state") == "FIELD_ENDPOINT_RECEIVED", "field endpoint")
    expect(not field_server.is_connection_available(), "redirect never auto-connects")
    expect(net.connect_announced_field("127.0.0.1", field_server.get_local_port()) == OK, "explicit announced field connection")
    if not await _wait_for(func() -> bool: return field_server.is_connection_available(), "Field accept"):
        agent.disconnect_from_host()
        agent_server.stop()
        field_server.stop()
        return
    var field := field_server.take_connection()
    var identity := await _receive(field, 1)
    if not identity.is_empty():
        expect(identity[0].hex_encode() == golden.identity_hex, "TCP field identity matches original C++")
    agent.poll()
    expect(agent.get_status() == StreamPeerTCP.STATUS_CONNECTED, "Agent and Field sockets coexist")
    state.ui_snapshot_received.connect(ui.apply_snapshot)
    var money := Requests.packet(3073, 16)
    money.encode_s64(8, 123456)
    var sp := Requests.packet(3074, 10)
    sp.encode_u16(8, 45)
    field.put_data(_batch([money, sp]))
    await _wait_for(func() -> bool: return ui.stats().get("money", -1) == 123456, "native field stats reach UI model")
    expect(ui.stats().get("sp") == 45 and ui.inventory().is_empty(), "native stats update without fabricated inventory")
    expect(state.stats.get("sp") == 45 and state.ui_state.stats().get("sp") == 45 and gauge_snapshots[-1].get("sp") == 45,
        "native SP frame updates the sole presentation model and original gauge signal")
    expect(state.stats.get("max_sp") == 100, "scalar native packet preserves accepted gauge maximum")
    expect(state.stage_name() == "OFFLINE" and not net.protocol_verified, "loopback fixture keeps offline authority")
    var accepted_revision: int = ui.revision
    var gauge_count := gauge_snapshots.size()
    money.encode_s64(8, 999999)
    var malformed_sp := Requests.packet(3074, 12)
    field.put_data(_batch([money, malformed_sp]))
    await _wait_for(func() -> bool: return net.status_text.begins_with("REJECTED:"), "malformed known layout rejection")
    expect(ui.stats().money == 123456 and ui.revision == accepted_revision, "malformed composite cannot partially mutate HUD")
    expect(gauge_snapshots.size() == gauge_count and state.stats.sp == 45, "malformed batch cannot partially change original gauges")
    expect(not net.protocol_verified, "rejection cannot raise protocol trust")
    # An ordinary session on the same local socket does not inherit the
    # explicit fixture flag and cannot publish server-authored owned state.
    field.disconnect_from_host()
    expect(net.connect_session("127.0.0.1", field_server.get_local_port(), "PH", "field", 16, 1) == OK, "ordinary unverified field reconnect")
    if await _wait_for(func() -> bool: return field_server.is_connection_available(), "unverified Field accept"):
        var untrusted_field := field_server.take_connection()
        untrusted_field.put_data(money)
        await _wait_for(func() -> bool: return net.session_snapshot("field").get("observed_revision", 0) > 0, "unverified field observation")
        expect(ui.stats().money == 123456 and ui.revision == accepted_revision, "unverified or stale session cannot update actual UI")
        expect(gauge_snapshots.size() == gauge_count and state.stats.sp == 45, "unverified reconnect cannot mutate gauge presentation")
        expect(not net.protocol_verified, "ordinary handshake cannot grant world authority")
        untrusted_field.disconnect_from_host()
    state.ui_snapshot_received.disconnect(ui.apply_snapshot)
    field.disconnect_from_host()
    agent.disconnect_from_host()
    agent_server.stop()
    field_server.stop()
