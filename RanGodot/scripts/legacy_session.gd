extends RefCounted
## Observed native handshake, with no claim of authenticated interoperability.
## The reducer never grants GameState authority. Credentials are accepted only
## for the explicit login call, encoded immediately and not retained here.
const Requests := preload("res://scripts/legacy_requests.gd")
var profile: String = "PH"
var phase: String = "agent"
var state: String = "AWAITING_HANDSHAKE"
var crypt_received: bool = false
var version_info: Dictionary = {}
var servers: Array[Dictionary] = []
var server_list_complete: bool = false
var character_ids := PackedInt32Array()
var field_endpoint: Dictionary = {}
var login_result: int = -1
var stats: Dictionary = {}
var revision: int = 0
var _challenge := PackedByteArray()
var _heartbeat_field := PackedByteArray()


func configure(selected_profile: String, role: String) -> void:
    profile = selected_profile
    phase = role
    if role == "field":
        state = "OBSERVING_FIELD"
    elif role == "login":
        state = "AWAITING_DIRECTORY"


func observe(record: Dictionary) -> Array[PackedByteArray]:
    var responses: Array[PackedByteArray] = []
    match record.get("kind", ""):
        "version":
            version_info = {"patch_version": record.patch_version, "game_version": record.game_version}
        "crypt_key":
            crypt_received = true
        "encrypt_challenge":
            _challenge = record.challenge.duplicate()
            _heartbeat_field = _challenge.duplicate()
            _heartbeat_field.resize(13)
        "heartbeat_request":
            var response := Requests.heartbeat(phase, _heartbeat_field)
            if not response.is_empty():
                responses.append(response)
                if phase == "agent":
                    # Native SndHeartbeat encrypts its fixed field in place on
                    # every heartbeat; subsequent answers are chained.
                    _heartbeat_field = response.slice(8, 21)
        "server":
            if phase == "login" and not server_list_complete:
                var replaced := false
                for i in servers.size():
                    if servers[i].group == record.group and servers[i].channel == record.channel:
                        servers[i] = record.duplicate(true)
                        replaced = true
                        break
                if not replaced and servers.size() < 200:
                    servers.append(record.duplicate(true))
        "server_list_end":
            if phase == "login":
                server_list_complete = true
                state = "DIRECTORY_RECEIVED"
        "login_feedback":
            if phase == "agent" and state == "LOGIN_SENT":
                login_result = record.result
                state = "LOGIN_ACCEPTED_UNVERIFIED" if login_result == 0 else "LOGIN_REJECTED"
                if login_result == 0:
                    responses.append(Requests.character_list(profile))
        "character_ids":
            if phase == "agent" and state in ["LOGIN_ACCEPTED_UNVERIFIED", "ROSTER_RECEIVED"]:
                character_ids = record.ids.duplicate()
                state = "ROSTER_RECEIVED"
                for id in character_ids:
                    responses.append(Requests.character_detail(profile, id))
        "field_endpoint":
            if phase == "agent" and state == "JOIN_REQUESTED":
                field_endpoint = record.duplicate(true)
                state = "FIELD_ENDPOINT_RECEIVED"
        "money", "sp", "lp", "experience", "skill_points":
            # Separate observed snapshot, never an owned inventory or proof of
            # identity. GameState requires a verified adapter or explicit local
            # fixture mode to relay it to the HUD.
            if phase == "field" and record.value >= 0:
                stats[record.kind] = record.value
                revision += 1
        "field_reset":
            if phase == "field":
                stats.clear()
                revision += 1
    if phase == "agent" and state == "AWAITING_HANDSHAKE" and crypt_received and not _challenge.is_empty():
        state = "READY_FOR_LOGIN"
    return responses


func login_request(channel: int, user: String, password: String, random_password: String = "") -> PackedByteArray:
    if phase != "agent" or state not in ["READY_FOR_LOGIN", "LOGIN_REJECTED"]:
        return PackedByteArray()
    return Requests.login(profile, channel, user, password, random_password, _challenge)


func mark_login_sent() -> void:
    if state in ["READY_FOR_LOGIN", "LOGIN_REJECTED"]:
        state = "LOGIN_SENT"


func join_request(id: int) -> PackedByteArray:
    if state != "ROSTER_RECEIVED" or not character_ids.has(id):
        return PackedByteArray()
    return Requests.join_character(profile, id)


func mark_join_sent() -> void:
    if state == "ROSTER_RECEIVED":
        state = "JOIN_REQUESTED"


func snapshot() -> Dictionary:
    # Do not expose challenge material or credential buffers in status/UI data.
    return {"phase": phase, "state": state, "profile": profile,
        "crypt_received": crypt_received, "challenge_received": not _challenge.is_empty(),
        "version": version_info.duplicate(true), "servers": servers.duplicate(true),
        "server_list_complete": server_list_complete, "login_result": login_result,
        "character_ids": character_ids.duplicate(), "field_endpoint": field_endpoint.duplicate(true),
        "observed_revision": revision}


func ui_snapshot() -> Dictionary:
    return {"stats": stats.duplicate(true)}


func clear_secrets() -> void:
    _challenge.fill(0)
    _challenge.clear()
    _heartbeat_field.fill(0)
    _heartbeat_field.clear()
