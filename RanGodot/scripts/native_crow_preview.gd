extends Node3D
## Source-layout inspection only. No AI, spawn timers, rewards or server actors.
## GLCrow::CreateCrow uses affine translation and RotationY(vRotate.x).
## The serialized scale vector is retained but not used by ordinary native spawn.
const Driver := preload("res://scripts/clip_playback.gd")
const MAX_PREVIEWS := 64
const MAX_JSON_BYTES := 16 * 1024 * 1024
const DIALOGUE_PICK_LAYER := 1 << 9
var report: Dictionary = {}
var _definitions: Dictionary = {}
var _placements: Dictionary = {}
var _drivers: Array = []
var _models: Array[Node3D] = []


func _offline() -> bool:
    # SceneTree test scripts can preload this controller before autoload global
    # identifiers are registered. Resolve the actual state node at runtime.
    var state = get_node_or_null("/root/GameState")
    return state != null and state.stage == state.Stage.OFFLINE


func _ready() -> void:
    visible = _offline()
    var state = get_node_or_null("/root/GameState")
    if state != null and state.has_signal("stage_changed"):
        state.stage_changed.connect(_on_stage_changed)


func _on_stage_changed(_stage: String) -> void:
    visible = _offline()
    for anchor: Node3D in _models:
        var picker := anchor.get_node_or_null("OriginalDialoguePick") as Area3D
        if picker:
            picker.collision_layer = DIALOGUE_PICK_LAYER if visible else 0


func _document(path: String) -> Dictionary:
    var file := FileAccess.open(path, FileAccess.READ)
    if file == null or file.get_length() > MAX_JSON_BYTES:
        return {}
    var result: Variant = JSON.parse_string(file.get_as_text())
    return result if result is Dictionary else {}


func load_catalogs() -> bool:
    return configure(_document("res://generated/crow_previews.json"), _document("res://generated/crow_placements.json"))


func _integer(value: Variant) -> bool:
    return (value is int or value is float) and is_finite(float(value)) and float(value) == floorf(float(value)) and float(value) >= 0 and float(value) <= 4294967295.0


func _number(value: Variant) -> bool:
    return (value is int or value is float) and is_finite(float(value))


func _vector(value: Variant) -> bool:
    if not value is Array or value.size() != 3:
        return false
    for component: Variant in value:
        if not _number(component) or absf(float(component)) > 10000000.0:
            return false
    return true


func configure(previews: Dictionary, placements: Dictionary) -> bool:
    if not previews.get("entries") is Array or previews.entries.size() > 2048 or not placements.get("maps") is Array or placements.maps.size() > 4096:
        return false
    var definitions := {}
    for row: Variant in previews.entries:
        if not row is Dictionary or not _integer(row.get("native_id")) or definitions.has(int(row.native_id)):
            return false
        if not row.get("scene") is String or (row.has("name") and not row.name is String):
            return false
        if row.has("kind") and not row.kind is String:
            return false
        var scene := String(row.scene)
        if not scene.begins_with("res://generated/crows/") or scene.simplify_path() != scene or not scene.ends_with(".tscn"):
            return false
        for key: String in ["chf_scale", "preview_unit_scale"]:
            if not _number(row.get(key)) or float(row[key]) <= 0 or float(row[key]) > 100:
                return false
        if not row.get("stay_clip") is String or str(row.stay_clip).is_empty():
            return false
        if row.has("stay_loop_flag") and not row.stay_loop_flag is bool:
            return false
        definitions[int(row.native_id)] = row.duplicate(true)
    var maps := {}
    for row: Variant in placements.maps:
        if not row is Dictionary or not _integer(row.get("native_id")) or maps.has(int(row.native_id)):
            return false
        if not row.get("schedules") is Array or row.schedules.size() > MAX_PREVIEWS:
            return false
        # Validate everything converted during populate before replacing either
        # catalog. Invalid reporting fields must not fail after clear().
        for key: String in ["available_schedules", "exported_schedules", "omitted_schedules"]:
            if row.has(key) and not _integer(row[key]):
                return false
        if row.has("exported_schedules") and int(row.exported_schedules) != row.schedules.size():
            return false
        if row.has("available_schedules") and int(row.available_schedules) < row.schedules.size():
            return false
        if row.has("source_sha256") and not row.source_sha256 is String:
            return false
        var previous_index := -1
        for schedule: Variant in row.schedules:
            if not schedule is Dictionary or not _integer(schedule.get("native_id")) or not _integer(schedule.get("schedule_index")):
                return false
            if int(schedule.schedule_index) <= previous_index:
                return false
            previous_index = int(schedule.schedule_index)
            if not _vector(schedule.get("position")) or not _vector(schedule.get("rotation")) or not _vector(schedule.get("scale")):
                return false
        maps[int(row.native_id)] = row.duplicate(true)
    _definitions = definitions
    _placements = maps
    return true


func populate(native_map_id: int) -> int:
    clear()
    report = {"native_map_id": native_map_id, "status": "SOURCE_LAYOUT_PREVIEW", "instantiated": 0,
        "missing_scenes": [], "invalid_scenes": [], "omitted_schedules": 0, "native_simulation_implemented": false}
    if not _offline() or not _placements.has(native_map_id):
        return 0
    var map: Dictionary = _placements[native_map_id]
    report.source_sha256 = map.get("source_sha256", "")
    report.omitted_schedules = int(map.get("omitted_schedules", 0))
    for schedule: Dictionary in map.schedules:
        var id := int(schedule.native_id)
        var entry: Dictionary = _definitions.get(id, {})
        if entry.is_empty() or not ResourceLoader.exists(entry.scene):
            report.missing_scenes.append(id)
            continue
        var scene := load(entry.scene) as PackedScene
        var instance: Node = scene.instantiate() if scene else null
        var model := instance as Node3D
        var player := model.get_node_or_null("AnimationPlayer") as AnimationPlayer if model else null
        if not model or not player or not player.has_animation(entry.stay_clip):
            if instance:
                instance.free()
            report.invalid_scenes.append(id)
            continue
        var stay := player.get_animation(entry.stay_clip)
        if stay.loop_mode not in [Animation.LOOP_NONE, Animation.LOOP_LINEAR] or (entry.has("stay_loop_flag")
                and stay.loop_mode != (Animation.LOOP_LINEAR if bool(entry.stay_loop_flag) else Animation.LOOP_NONE)):
            instance.free()
            report.invalid_scenes.append(id)
            continue
        var anchor := Node3D.new()
        anchor.name = "Crow_%08x_Schedule_%d" % [id, int(schedule.schedule_index)]
        add_child(anchor)
        var point: Array = schedule.position
        var unit := float(entry.preview_unit_scale)
        anchor.position = Vector3(float(point[0]), float(point[1]), -float(point[2])) * unit
        anchor.rotation.y = -float(schedule.rotation[0])
        anchor.set_meta("native_id", id)
        anchor.set_meta("schedule", schedule.duplicate(true))
        anchor.set_meta("source_level_sha256", report.source_sha256)
        anchor.add_child(model)
        model.scale = Vector3.ONE * float(entry.chf_scale) * unit
        var driver := Driver.new(player)
        if not driver.play(entry.stay_clip, 0.0):
            anchor.free()
            report.invalid_scenes.append(id)
            continue
        _drivers.append(driver)
        _models.append(anchor)
        var height := 0.0
        var bounds := AABB()
        var has_bounds := false
        for child: Node in model.find_children("*", "MeshInstance3D", true, false):
            var mesh := child as MeshInstance3D
            var relative := anchor.global_transform.affine_inverse() * mesh.global_transform
            var mesh_bounds: AABB = relative * mesh.get_aabb()
            height = maxf(height, mesh_bounds.end.y)
            bounds = bounds.merge(mesh_bounds) if has_bounds else mesh_bounds
            has_bounds = true
        if str(entry.get("kind", "")) == "npc" and has_bounds and bounds.size.is_finite() and bounds.position.is_finite():
            # A separate ray-picking layer does not block player movement or
            # create an authoritative NPC. World bodies still occlude selection.
            var picker := Area3D.new()
            picker.name = "OriginalDialoguePick"
            picker.collision_layer = DIALOGUE_PICK_LAYER
            picker.collision_mask = 0
            picker.monitoring = false
            picker.monitorable = false
            picker.set_meta("dialogue_native_id", id)
            var hitbox := CollisionShape3D.new()
            var box := BoxShape3D.new()
            box.size = bounds.size.max(Vector3.ONE * 0.1)
            hitbox.shape = box
            hitbox.position = bounds.get_center()
            picker.add_child(hitbox)
            anchor.add_child(picker)
        var label := Label3D.new()
        label.name = "SourceName"
        label.text = str(entry.get("name", ""))
        label.font_size = 28
        label.pixel_size = 0.0075
        label.billboard = BaseMaterial3D.BILLBOARD_ENABLED
        label.position.y = height + 0.25
        anchor.add_child(label)
    report.instantiated = _models.size()
    return _models.size()


func clear() -> void:
    _drivers.clear()
    _models.clear()
    for child: Node in get_children():
        child.free()


func _process(delta: float) -> void:
    visible = _offline()
    if not visible:
        return
    for driver: RefCounted in _drivers:
        # Keep the exact native loop flag; a nonlooping stay holds its last pose.
        driver.advance(delta)
