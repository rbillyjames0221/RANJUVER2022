extends Node
## Mirrored CLIENT state only. Servers remain authoritative.
## Offline sandbox movement must never be committed as a live game update.

signal stage_changed(stage: String)
signal stats_changed(stats: Dictionary)
signal position_changed(world_position: Vector3)
signal ui_snapshot_received(data: Dictionary, revision: int)
signal actor_movement_received(data: Dictionary)
signal map_transition_received(data: Dictionary)

enum Stage { OFFLINE, LOGIN, LOBBY, WORLD, RECONNECT }
const UIState := preload("res://scripts/ui_state.gd")
const PREVIEW_STATS := {
    "name": "RAN PREVIEW", "level": 1, "hp": 100, "max_hp": 100,
    "mp": 100, "max_mp": 100, "sp": 100, "max_sp": 100
}
const NUMERIC_STATS := ["level", "hp", "max_hp", "mp", "max_mp", "sp", "max_sp", "cp", "max_cp", "exp", "max_exp", "money",
    "pow", "dex", "spi", "str", "sta", "stat_points", "skill_points", "experience", "max_experience",
    "class_mask", "school_mask", "alignment", "user_num", "activity", "contribution"]
var ui_state := UIState.new()
var stage: Stage = Stage.OFFLINE:
    set(value):
        if value == stage:
            return
        stage = value
        if stage in [Stage.OFFLINE, Stage.LOGIN]:
            _reset_presentation(stage == Stage.OFFLINE)
        stage_changed.emit(stage_name())
var stats: Dictionary:
    get:
        return ui_state.stats()
var actor_position: Vector3 = Vector3.ZERO
var quests: Array[Dictionary] = []
var inventory: Array[Dictionary] = []
var _last_snapshot_tick: int = -1
var _last_ui_revision: int = -1
var _applying_snapshot := false


func _ready() -> void:
    ui_state.load_catalog()
    ui_state.load_skill_catalog()
    _reset_presentation(true)
    NetworkClient.state_snapshot_received.connect(_on_protocol_snapshot)
    NetworkClient.message_received.connect(_on_protocol_message)
    NetworkClient.fixture_started.connect(reset_offline)


func stage_name() -> String:
    return Stage.keys()[stage]


func reset_offline() -> void:
    if stage != Stage.OFFLINE:
        stage = Stage.OFFLINE
        return
    _reset_presentation(true)
    stage_changed.emit(stage_name())


func _reset_presentation(offline: bool) -> void:
    _applying_snapshot = true
    _last_snapshot_tick = -1
    _last_ui_revision = -1
    ui_state.set_block_signals(true)
    ui_state.reset()  # Catalogs survive; owned items, skills and command sinks do not.
    if offline:
        ui_state.apply_snapshot({"stats": PREVIEW_STATS.duplicate(true)}, 0)
    ui_state.set_block_signals(false)
    ui_state.changed.emit()
    actor_position = Vector3.ZERO
    quests.clear()
    inventory.clear()
    stats_changed.emit(stats)
    position_changed.emit(actor_position)
    _applying_snapshot = false


func apply_authoritative_snapshot(data: Dictionary, tick: int) -> bool:
    # This intentionally cannot accept mock/unframed packets as proof of protocol
    # compatibility. Only a future verified adapter may set protocol_verified.
    if _applying_snapshot or not NetworkClient.protocol_verified or stage != Stage.WORLD:
        return false
    if tick <= _last_snapshot_tick or not data.has("position"):
        return false
    var p: Variant = data["position"]
    if not p is Vector3 or not p.is_finite():
        return false
    var incoming := {}
    for key in ["name", "level", "hp", "max_hp", "mp", "max_mp", "sp", "max_sp"]:
        if data.has(key):
            incoming[key] = data[key]
    if not incoming.is_empty():
        # Native server ticks and adapter UI ordinals are separate input clocks.
        # Both publish on the shared UIState's monotonic presentation revision.
        return _commit_presentation({"stats": incoming}, ui_state.revision + 1, -1, tick, p)
    _last_snapshot_tick = tick
    actor_position = p
    position_changed.emit(actor_position)
    return true


func set_preview_position(p: Vector3) -> void:
    # Cosmetic/offline only, never an accepted server mutation.
    if stage == Stage.OFFLINE and p.is_finite():
        actor_position = p
        position_changed.emit(actor_position)


func apply_preview_ui_snapshot(data: Dictionary, revision: int) -> bool:
    # Explicit offline fixture entry point. Owned inventory must not be
    # inferred from the browse catalog or populated with fabricated items.
    if stage != Stage.OFFLINE:
        return false
    return _relay_ui_snapshot(data, revision)


func apply_authoritative_ui_snapshot(data: Dictionary, revision: int) -> bool:
    if not NetworkClient.protocol_verified or stage != Stage.WORLD:
        return false
    return _relay_ui_snapshot(data, revision)


func _relay_ui_snapshot(data: Dictionary, revision: int) -> bool:
    if revision < 0 or revision <= _last_ui_revision or data.is_empty():
        return false
    return _commit_presentation(data, maxi(revision, ui_state.revision + 1), revision)


func _commit_presentation(data: Dictionary, presentation_revision: int, input_revision: int = -1,
        tick: int = -1, position: Variant = null) -> bool:
    if _applying_snapshot:
        return false
    var normalized := data.duplicate(true)
    if normalized.has("stats"):
        if not normalized.stats is Dictionary:
            return false
        for key in NUMERIC_STATS:
            if normalized.stats.has(key):
                var value: Variant = normalized.stats[key]
                if not (value is int or value is float) or not is_finite(float(value)) or value < 0:
                    return false
        if normalized.stats.has("name") and not normalized.stats.name is String:
            return false
        # Native scalar packets are patches; absent gauges must retain their
        # accepted maxima. UIState remains the sole owned presentation state.
        var merged := ui_state.stats()
        merged.merge(normalized.stats, true)
        normalized.stats = merged
    _applying_snapshot = true
    if not ui_state.apply_snapshot(normalized, presentation_revision):
        _applying_snapshot = false
        return false
    if input_revision >= 0:
        _last_ui_revision = input_revision
    if tick >= 0:
        _last_snapshot_tick = tick
    if position != null:
        actor_position = position
        position_changed.emit(actor_position)
    if normalized.has("stats"):
        stats_changed.emit(stats)
    ui_snapshot_received.emit(normalized.duplicate(true), presentation_revision)
    _applying_snapshot = false
    return true


func _on_protocol_snapshot(data: Dictionary, revision: int, is_local_fixture: bool) -> void:
    if is_local_fixture and stage == Stage.OFFLINE:
        apply_preview_ui_snapshot(data, revision)
    elif NetworkClient.protocol_verified:
        apply_authoritative_ui_snapshot(data, revision)


func _on_protocol_message(record: Dictionary, phase: String, is_local_fixture: bool) -> void:
    if phase != "field":
        return
    if (is_local_fixture and stage == Stage.OFFLINE) or (NetworkClient.protocol_verified and stage == Stage.WORLD):
        if record.get("kind", "") == "movement":
            actor_movement_received.emit(record.duplicate(true))
        elif record.get("kind", "") == "map_transition" and record.get("result", -1) == 0:
            map_transition_received.emit(record.duplicate(true))
