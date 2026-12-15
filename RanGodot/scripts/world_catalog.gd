extends RefCounted
## Bounded, read-only view of source map metadata. It does not create levels.
const MAX_MAPS := 4096
const MAX_GATES := 1024
const PAGE_SIZE := 40
const FILTERS := ["All maps", "Installed previews", "Not installed", "Enabled maps", "Disabled maps"]
const RULE_LABELS := {"peace_zone": "Peace zone", "pk_zone": "PK zone", "free_pk": "Free PK",
    "instant_map": "Instanced map", "vehicle_activity": "Vehicles allowed",
    "pet_activity": "Pets allowed", "private_market": "Private market",
    "party_sparring": "Party sparring", "item_drop": "Item drops",
    "decrease_experience": "Experience loss", "block_hp_potion": "HP potions blocked",
    "block_recall": "Recall blocked", "block_teleport": "Teleport blocked",
    "block_taxi": "Taxi blocked", "block_friend_card": "Friend cards blocked"}
var last_error := ""
var _maps := {}
var _order: Array[int] = []


func load_catalog(path: String = "res://generated/world_catalog.json") -> bool:
    if not FileAccess.file_exists(path):
        return _reject("Original map catalog is not installed.")
    var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(path))
    if not parsed is Dictionary or not parsed.get("maps") is Array:
        return _reject("Original map catalog has an invalid format.")
    return set_maps(parsed.maps)


func set_maps(rows: Array) -> bool:
    if rows.size() > MAX_MAPS:
        return _reject("Original map catalog exceeds the supported entry limit.")
    var candidate := {}
    var order: Array[int] = []
    for raw: Variant in rows:
        if not raw is Dictionary or not _id(raw.get("native_id")) or not raw.get("used", false) is bool:
            return _reject("A map has an invalid identity or enabled flag.")
        var native_id := int(raw.native_id)
        if candidate.has(native_id):
            return _reject("Duplicate map ID %d." % native_id)
        var level: Variant = raw.get("level", {})
        if not level is Dictionary or not level.get("gates", []) is Array or level.get("gates", []).size() > MAX_GATES:
            return _reject("Map %d has invalid or excessive gate metadata." % native_id)
        var rules: Variant = raw.get("runtime_flags", raw.get("serialized_flags", {}))
        if not rules is Dictionary:
            return _reject("Map %d has invalid rule metadata." % native_id)
        for key: Variant in rules:
            if not key is String or not rules[key] is bool:
                return _reject("Map %d has invalid rule values." % native_id)
        var row := {"native_id": native_id, "name": str(raw.get("name", "Map %d" % native_id)),
            "used": bool(raw.get("used", false)), "world_file": str(raw.get("world_file", level.get("world_file", ""))),
            "level_file": str(raw.get("level_file", "")), "preview_scene": str(raw.get("preview_scene", "")),
            "level_status": str(level.get("status", "Not decoded")), "counts_known": level.has("spawn_schedule_count"),
            "rules": rules.duplicate(true), "gates": []}
        if String(row.name).strip_edges().is_empty():
            row.name = "Map #%d" % native_id
        for key: String in ["spawn_schedule_count", "effect_count", "landmark_count", "unsupported_spawn_count"]:
            var value: Variant = level.get(key, 0)
            if not _id(value):
                return _reject("Map %d has invalid level counts." % native_id)
            row[key] = int(value)
        for gate: Variant in level.get("gates", []):
            if not gate is Dictionary or not _id(gate.get("gate_id")) or not gate.get("can_enter", false) is bool or not gate.get("can_exit", false) is bool:
                return _reject("Map %d has an invalid gate." % native_id)
            if not _id(gate.get("target_map_id", 0)) or not _id(gate.get("target_gate_id", 0)) or not gate.get("spawn_positions", []) is Array:
                return _reject("Map %d has invalid gate destinations." % native_id)
            # Keep counts, not thousands of world-space coordinates, in the UI.
            row.gates.append({"gate_id": int(gate.gate_id), "name": str(gate.get("name", "")),
                "can_enter": bool(gate.get("can_enter", false)), "can_exit": bool(gate.get("can_exit", false)),
                "target_map_id": int(gate.get("target_map_id", 0)), "target_gate_id": int(gate.get("target_gate_id", 0)),
                "spawn_count": gate.get("spawn_positions", []).size()})
        row["_search"] = (row.name + " " + row.world_file + " " + row.level_file + " " + str(native_id)).to_lower()
        candidate[native_id] = row
        order.append(native_id)
    _maps = candidate
    _order = order
    last_error = ""
    return true


func count() -> int:
    return _order.size()


func entry(native_id: int) -> Dictionary:
    return _maps.get(native_id, {}).duplicate(true)


func map_name(native_id: int) -> String:
    return str(_maps.get(native_id, {}).get("name", "Unknown map #%d" % native_id))


func preview(native_id: int, roster: Array, exists: Callable = Callable()) -> Dictionary:
    var unavailable := {"index": -1, "scene": "", "installed": false, "reason": "Preview not installed"}
    var row: Dictionary = _maps.get(native_id, {})
    if row.is_empty():
        unavailable.reason = "Map is not in the original catalog"
        return unavailable
    var explicit_scene := str(row.preview_scene)
    if not explicit_scene.is_empty() and _scene_file(explicit_scene).is_empty():
        unavailable.reason = "Preview scene path is invalid"
        return unavailable
    var matches: Array[int] = []
    for index in roster.size():
        if not roster[index] is Dictionary:
            continue
        var scene := _scene_file(str(roster[index].get("scene", "")))
        if scene.is_empty():
            continue
        if not explicit_scene.is_empty():
            if scene == _scene_file(explicit_scene):
                matches.append(index)
        elif not str(row.world_file).is_empty() and _world_stem(str(roster[index].get("source", ""))) == _world_stem(row.world_file):
            matches.append(index)
    if matches.size() != 1:
        if matches.size() > 1:
            unavailable.reason = "Preview scene is ambiguous"
        return unavailable
    var index: int = matches[0]
    var scene := _scene_file(str(roster[index].scene))
    var path := "res://generated/" + scene
    var installed: bool = bool(exists.call(path)) if exists.is_valid() else ResourceLoader.exists(path, "PackedScene")
    if not installed:
        return unavailable
    return {"index": index, "scene": scene, "installed": true, "reason": "Installed preview"}


func can_preview(native_id: int, roster: Array, offline: bool, loading: bool, exists: Callable = Callable()) -> bool:
    return offline and not loading and _maps.has(native_id) and bool(_maps[native_id].used) and preview(native_id, roster, exists).installed


func browse(roster: Array, term: String = "", filter_index: int = 0, offset: int = 0, exists: Callable = Callable()) -> Dictionary:
    var result: Array[Dictionary] = []
    var total := 0
    var query := term.strip_edges().to_lower()
    for native_id: int in _order:
        var row: Dictionary = _maps[native_id]
        if not query.is_empty() and not String(row._search).contains(query):
            continue
        var available := preview(native_id, roster, exists)
        if (filter_index == 1 and not available.installed) or (filter_index == 2 and available.installed) or (filter_index == 3 and not row.used) or (filter_index == 4 and row.used):
            continue
        if total >= maxi(0, offset) and result.size() < PAGE_SIZE:
            result.append({"native_id": native_id, "name": row.name, "used": row.used, "preview": available})
        total += 1
    return {"items": result, "total": total}


func gate_description(native_id: int, gate_index: int) -> String:
    var row: Dictionary = _maps.get(native_id, {})
    var gates: Array = row.get("gates", [])
    if gate_index < 0 or gate_index >= gates.size():
        return "Select a gate to inspect its original destination."
    var gate: Dictionary = gates[gate_index]
    var lines := PackedStringArray(["Gate %d  •  %s" % [gate.gate_id, gate.name]])
    if gate.can_exit:
        var target := int(gate.target_map_id)
        lines.append("Exit to %s  /  Gate %d" % [map_name(target), gate.target_gate_id])
        if _maps.has(target) and not _maps[target].used:
            lines.append("Destination is disabled in the original map list.")
    else:
        lines.append("Spawn entrance; no outgoing destination." if gate.can_enter else "Closed gate; no transition available.")
    lines.append("%d saved spawn positions  •  %s" % [gate.spawn_count, "Accepts entry" if gate.can_enter else "Exit only"])
    return "\n".join(lines)


func rule_text(native_id: int) -> String:
    var row: Dictionary = _maps.get(native_id, {})
    var rules: Dictionary = row.get("rules", {})
    var labels := PackedStringArray()
    for key: String in RULE_LABELS:
        if bool(rules.get(key, false)):
            labels.append(RULE_LABELS[key])
    if rules.has("move") and not rules.move:
        labels.append("Movement disabled")
    return " • ".join(labels) if not labels.is_empty() else "No listed special rules"


static func _world_stem(path: String) -> String:
    return path.replace("\\", "/").get_file().get_basename().to_lower()


static func _scene_file(path: String) -> String:
    if path.begins_with("res://generated/"):
        path = path.trim_prefix("res://generated/")
    if path.is_empty() or path != path.get_file() or not path.ends_with(".tscn") or ":" in path or ".." in path:
        return ""
    return path


static func _id(value: Variant) -> bool:
    return (value is int or value is float) and is_finite(float(value)) and float(value) == floor(float(value)) and value >= 0 and value <= 4294967295


func _reject(message: String) -> bool:
    last_error = message
    return false
