extends Node
## Mirrored CLIENT state only. Servers remain authoritative.
## Offline sandbox movement must never be committed as a live game update.

signal stage_changed(stage: String)
signal stats_changed(stats: Dictionary)
signal position_changed(world_position: Vector3)

enum Stage { OFFLINE, LOGIN, LOBBY, WORLD, RECONNECT }
var stage: Stage = Stage.OFFLINE
var stats: Dictionary = {
    "name": "RAN PREVIEW", "level": 1, "hp": 100, "max_hp": 100,
    "mp": 100, "max_mp": 100, "sp": 100, "max_sp": 100
}
var actor_position: Vector3 = Vector3.ZERO
var quests: Array[Dictionary] = []
var inventory: Array[Dictionary] = []
var _last_snapshot_tick: int = -1


func stage_name() -> String:
    return Stage.keys()[stage]


func reset_offline() -> void:
    stage = Stage.OFFLINE
    _last_snapshot_tick = -1
    stage_changed.emit(stage_name())


func apply_authoritative_snapshot(data: Dictionary, tick: int) -> bool:
    # This intentionally cannot accept mock/unframed packets as proof of protocol
    # compatibility. Only a future verified adapter may set protocol_verified.
    if not NetworkClient.protocol_verified:
        return false
    if tick <= _last_snapshot_tick or not data.has("position"):
        return false
    var p: Variant = data["position"]
    if not p is Vector3:
        return false
    _last_snapshot_tick = tick
    actor_position = p
    position_changed.emit(actor_position)
    for key in ["name", "level", "hp", "max_hp", "mp", "max_mp", "sp", "max_sp"]:
        if data.has(key):
            stats[key] = data[key]
    stats_changed.emit(stats.duplicate(true))
    return true


func set_preview_position(p: Vector3) -> void:
    # Cosmetic/offline only, never an accepted server mutation.
    if stage == Stage.OFFLINE:
        actor_position = p
        position_changed.emit(actor_position)
