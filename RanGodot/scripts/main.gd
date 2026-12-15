extends Node3D
## Executable offline 3D/client UI slice, NOT the original RAN gameplay.
## Imported models remain optional in a source-only checkout.
signal appearance_changed
var _voices := {}
var hour := 12.0
var mist := 0.0
var _environment: Environment
var _sun: DirectionalLight3D
var _sky: ProceduralSkyMaterial
var roster: Array = []
var maps: Array = []
var map_index := 0
var _world: Node3D
signal world_changed
var selected := -1
var walking := false
var _zoom := 4.9
var _pitch := 0.29
var _fallback: MeshInstance3D
const OUTFITS := ["vestschoollook", "badschoollook"]
const ACTIONS := ["_att01", "_att02", "_att03", "_strock", "_stemina"]


const HUD_SCRIPT = preload("res://scripts/hud.gd")
const RIG_PREVIEW_SCRIPT = preload("res://scripts/legacy_rig_preview.gd")

const Playback := preload("res://scripts/clip_playback.gd")
var _playback: Playback
var _avatar: Node3D
var _region: NavigationRegion3D
var _spawn := Vector3(0, 1, 0)
var _route := PackedVector3Array()
var _next := 0
var _actor: CharacterBody3D
var _camera: Camera3D
var _hud
var _shown_model: Node3D
var _rig_preview: Node3D
var _camera_angle: float = 0.0
const MOVE_SPEED := 4.0
const GRAVITY := 22.0


func _ready() -> void:
    const MANIFEST := "res://generated/roster.json"
    if FileAccess.file_exists(MANIFEST):
        var data: Variant = JSON.parse_string(FileAccess.get_file_as_string(MANIFEST))
        if data is Dictionary and data.get("roster") is Array:
            roster = data.roster
            maps = data.get("maps", [])
    _build_environment()
    _build_actor()
    _build_camera()
    _build_rig_preview()
    _hud = HUD_SCRIPT.new()
    add_child(_hud)
    _hud.model_requested.connect(_show_model)
    GameState.reset_offline()


func _build_environment() -> void:
    _environment = Environment.new()
    _environment.background_mode = Environment.BG_SKY
    _environment.sky = Sky.new()
    _sky = ProceduralSkyMaterial.new()
    _environment.sky.sky_material = _sky
    _environment.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
    _environment.reflected_light_source = Environment.REFLECTION_SOURCE_DISABLED
    var world_env := WorldEnvironment.new()
    world_env.environment = _environment
    add_child(world_env)
    _sun = DirectionalLight3D.new()
    _sun.shadow_enabled = true
    _sun.directional_shadow_max_distance = 24.0
    add_child(_sun)
    set_lighting(hour, mist)

    if _load_world():
        return

    var ground := MeshInstance3D.new()
    var plane := PlaneMesh.new()
    plane.size = Vector2(160, 160)
    ground.mesh = plane
    var floor_material := StandardMaterial3D.new()
    floor_material.albedo_color = Color(0.12, 0.19, 0.23)
    floor_material.roughness = 0.92
    ground.material_override = floor_material
    add_child(ground)

    var floor_body := StaticBody3D.new()
    var shape := CollisionShape3D.new()
    var box := BoxShape3D.new()
    box.size = Vector3(160, 0.5, 160)
    shape.shape = box
    shape.position.y = -0.25
    floor_body.add_child(shape)
    add_child(floor_body)

    # Geometry here is an explicitly artificial calibration grid, not a
    # converted map. Only used when no navigable world scene is installed.
    var grid_material := StandardMaterial3D.new()
    grid_material.albedo_color = Color(0.19, 0.30, 0.34)
    for n in range(-10, 11):
        var z_mark := MeshInstance3D.new()
        var z_box := BoxMesh.new()
        z_box.size = Vector3(0.025, 0.012, 40)
        z_mark.mesh = z_box
        z_mark.position = Vector3(float(n) * 2.0, 0.009, 0.0)
        z_mark.material_override = grid_material
        add_child(z_mark)
        var x_mark := MeshInstance3D.new()
        var x_box := BoxMesh.new()
        x_box.size = Vector3(40, 0.012, 0.025)
        x_mark.mesh = x_box
        x_mark.position = Vector3(0.0, 0.009, float(n) * 2.0)
        x_mark.material_override = grid_material
        add_child(x_mark)


func set_lighting(clock: float, fog: float) -> void:
    if not is_finite(clock) or not is_finite(fog):
        return
    hour = clampf(clock, 0, 24)
    mist = clampf(fog, 0.0, 1.0)
    var elevation := sin((hour - 6) * PI / 12)
    var daylight := smoothstep(-0.23, 0.5, elevation)
    var twilight := 1.0 - smoothstep(0.0, 0.42, absf(elevation))
    _sky.sky_top_color = Color("101731").lerp(Color("3975b4"), daylight)
    _sky.sky_horizon_color = Color("263650").lerp(Color("c4e0f0"), daylight).lerp(Color("f09863"), twilight)
    _sky.ground_horizon_color = _sky.sky_horizon_color
    _sky.ground_bottom_color = Color("233045")
    _environment.ambient_light_color = Color("7a91ca").lerp(Color("c1cde2"), daylight)
    _environment.ambient_light_energy = lerpf(0.28, 0.57, daylight)
    _environment.fog_enabled = mist > 0.0
    _environment.fog_density = mist * 0.012
    _environment.fog_light_color = _sky.sky_horizon_color
    _sun.rotation_degrees = Vector3(-12.0 - 44.0 * absf(elevation), -24.0 + (hour - 12) * 12, 0)
    _sun.light_color = Color("a6bafb").lerp(Color("fff5e7"), daylight).lerp(Color("ff9c62"), twilight)
    _sun.light_energy = lerpf(0.16, 0.63, daylight) * (1.0 - mist * 0.45)


func switch_world(index: int) -> bool:
    if index < 0 or index >= maps.size() or GameState.stage != GameState.Stage.OFFLINE:
        return false
    if not _load_world(maps[index].scene):
        return false
    map_index = index
    _route.clear()
    _actor.global_position = _spawn
    _actor.velocity = Vector3.ZERO
    _camera.global_position = _spawn + _camera_offset()
    world_changed.emit()
    return true


func _load_world(file := "world.tscn") -> bool:
    if file != file.get_file() or not file.ends_with(".tscn"):
        return false
    var source := "res://generated/" + file
    if not ResourceLoader.exists(source):
        return false
    var scene := load(source) as PackedScene
    if not scene:
        return false
    var map := scene.instantiate() as Node3D
    var body := map.get_node_or_null("SourceCollision/TreeFaces") as CollisionShape3D
    var nav := map.get_node_or_null("DerivedNavigation") as NavigationRegion3D
    if not body or not body.shape is ConcavePolygonShape3D or not nav or not nav.navigation_mesh:
        map.free()
        return false
    var mesh := nav.navigation_mesh
    # A polygon centre near the origin is an offline spawn until the original
    # field entry point can be selected by the server.
    var vertices := mesh.get_vertices()
    var distance := INF
    for i in range(mesh.get_polygon_count()):
        var polygon := mesh.get_polygon(i)
        if polygon.size() < 3:
            continue
        var center := Vector3.ZERO
        for index in polygon:
            center += vertices[index]
        center /= polygon.size()
        if center.length_squared() < distance:
            _spawn = center + Vector3.UP * 1.0
            distance = center.length_squared()
    if not is_finite(distance):
        map.free()
        return false
    if _world:
        remove_child(_world)
        _world.queue_free()
    _world = map
    _region = nav
    add_child(map)
    return true


func navigate_to(point: Vector3) -> bool:
    if _region == null or GameState.stage != GameState.Stage.OFFLINE or not point.is_finite():
        return false
    var map := _region.get_navigation_map()
    if NavigationServer3D.map_get_iteration_id(map) == 0:
        return false
    var path := NavigationServer3D.map_get_path(map, _actor.global_position, point, true)
    if path.size() < 2 or path[-1].distance_to(point) > 1.25:
        return false
    _route = path
    _next = 1
    return true


func _route_direction() -> Vector3:
    while _next < _route.size():
        var offset := _route[_next] - _actor.global_position
        offset.y = 0
        if offset.length() > 0.18:
            return offset.normalized()
        _next += 1
    return Vector3.ZERO


func _build_actor() -> void:
    _actor = CharacterBody3D.new()
    _actor.name = "OfflinePreviewAvatar"
    _actor.position = _spawn
    add_child(_actor)

    var mesh_instance := MeshInstance3D.new()
    var capsule_mesh := CapsuleMesh.new()
    capsule_mesh.radius = 0.35
    capsule_mesh.height = 1.8
    mesh_instance.mesh = capsule_mesh
    var material := StandardMaterial3D.new()
    material.albedo_color = Color(0.78, 0.85, 0.98)
    material.metallic = 0.15
    material.roughness = 0.34
    mesh_instance.material_override = material
    _actor.add_child(mesh_instance)

    var hitbox := CollisionShape3D.new()
    var capsule := CapsuleShape3D.new()
    capsule.radius = 0.35
    capsule.height = 1.8
    hitbox.shape = capsule
    _actor.add_child(hitbox)
    _fallback = mesh_instance
    if not roster.is_empty() and select_character(0):
        return
    _install("character.tscn", 1.0)


func _install(file: String, factor: float) -> bool:
    if file != file.get_file() or not file.ends_with(".tscn") or factor < 0.5 or factor > 2.0:
        return false
    var path := "res://generated/" + file
    if not ResourceLoader.exists(path):
        return false
    var scene := load(path) as PackedScene
    if scene == null:
        return false
    var model := scene.instantiate() as Node3D
    var player := model.get_node_or_null("AnimationPlayer") as AnimationPlayer
    if not player or not model.has_node("Skeleton3D"):
        model.free()
        return false
    var driver := Playback.new(player)
    driver.cue.connect(_on_cue)
    model.scale = Vector3.ONE * 0.1 * factor
    model.position.y = -0.9
    _actor.add_child(model)
    driver.locomotion(false)
    if driver.current.is_empty():
        model.free()
        return false
    if _avatar:
        model.rotation.y = _avatar.rotation.y
        _avatar.visible = false
        _avatar.queue_free()
    for voice in _voices.values():
        voice.stop()
    _avatar = model
    _playback = driver
    _fallback.visible = false
    return true


func _on_cue(kind: String, data: Dictionary) -> void:
    if kind != "sound" or data.get("loop", false):
        return
    var file := String(data.get("file", "")).to_lower()
    if file.length() != 12 or not file.ends_with(".wav") or not file.left(8).is_valid_int():
        return
    if not _voices.has(file):
        var path := "res://generated/sfx/" + file
        if not ResourceLoader.exists(path):
            return
        var stream := load(path) as AudioStreamWAV
        if not stream:
            return
        var audio := AudioStreamPlayer.new()
        audio.max_polyphony = 3
        audio.stream = stream
        audio.volume_db = -8
        add_child(audio)
        _voices[file] = audio
    _voices[file].play()


func select_character(index: int) -> bool:
    if GameState.stage != GameState.Stage.OFFLINE or index < 0 or index >= roster.size():
        return false
    var entry: Dictionary = roster[index]
    if not _install(entry.scene, entry.scale):
        return false
    selected = index
    appearance_changed.emit()
    return true


func garment(slot: int) -> String:
    if _avatar:
        for part in _avatar.get_children():
            if part is MeshInstance3D and part.visible and part.get_meta("slot", -1) == slot:
                return part.get_meta("style")
    return ""


func wear(style: String, slot := -1) -> bool:
    if selected < 0 or not style in OUTFITS or GameState.stage != GameState.Stage.OFFLINE:
        return false
    var slots := [1, 2, 6] if slot == -1 else [slot]
    var matches := {}
    for part in _avatar.get_children():
        if part is MeshInstance3D and part.get_meta("slot", -2) in slots and part.get_meta("style") == style:
            matches[part.get_meta("slot")] = part
    if matches.size() != slots.size():
        return false
    for part in _avatar.get_children():
        if part is MeshInstance3D and part.get_meta("slot", -2) in slots:
            part.visible = matches[part.get_meta("slot")] == part
    appearance_changed.emit()
    return true


func play_action(index: int) -> bool:
    if selected < 0 or index < 0 or index >= ACTIONS.size() or GameState.stage != GameState.Stage.OFFLINE:
        return false
    _route.clear()
    if index == 4 and String(_playback.current).ends_with("_stemina/whole_body"):
        _playback.play(_playback.find_clip("_stay"))
        return true
    return _playback.action(ACTIONS[index])


func zoom_by(amount: float) -> void:
    _zoom = clampf(_zoom + amount, 2.5, 13.0)


func _camera_offset() -> Vector3:
    return Vector3(0, sin(_pitch), cos(_pitch)).rotated(Vector3.UP, _camera_angle) * _zoom


func _build_camera() -> void:
    _camera = Camera3D.new()
    _camera.current = true
    _camera.fov = 49.0
    _camera.near = 0.05
    _camera.far = 800.0
    _camera.position = _spawn + _camera_offset()
    add_child(_camera)
    _camera.look_at(_actor.global_position + Vector3(0, 0.4, 0))


func _build_rig_preview() -> void:
    _rig_preview = RIG_PREVIEW_SCRIPT.new()
    _rig_preview.name = "OptionalOriginal29FrameRigGizmo"
    _rig_preview.position = Vector3(-3.5, 0, 0)
    add_child(_rig_preview)
    _rig_preview.load_source("res://generated/rigs/b_3lvl_f.rig.json")
    _rig_preview.visible = false


func _physics_process(delta: float) -> void:
    var movement := Vector2.ZERO
    if Input.is_key_pressed(KEY_W) or Input.is_key_pressed(KEY_UP):
        movement.y -= 1.0
    if Input.is_key_pressed(KEY_S) or Input.is_key_pressed(KEY_DOWN):
        movement.y += 1.0
    if Input.is_key_pressed(KEY_A) or Input.is_key_pressed(KEY_LEFT):
        movement.x -= 1.0
    if Input.is_key_pressed(KEY_D) or Input.is_key_pressed(KEY_RIGHT):
        movement.x += 1.0
    movement += _hud.touch_direction
    movement = movement.limit_length(1.0)

    if GameState.stage == GameState.Stage.OFFLINE:
        # Offline-only navigation; deliberately no network messages.
        var dir := Vector3(movement.x, 0, movement.y).rotated(Vector3.UP, _camera_angle)
        if movement.is_zero_approx():
            dir = _route_direction()
        else:
            _route.clear()
        var speed := MOVE_SPEED * (0.46 if walking else 1.0)
        _actor.velocity.x = dir.x * speed
        _actor.velocity.z = dir.z * speed
        if not _actor.is_on_floor():
            _actor.velocity.y -= GRAVITY * delta
        else:
            _actor.velocity.y = -0.2
        _actor.move_and_slide()
        if _playback:
            var moving := not dir.is_zero_approx()
            if moving:
                _avatar.rotation.y = atan2(dir.x, dir.z) if selected >= 0 else atan2(-dir.x, -dir.z)
            _playback.locomotion(moving, walking)
            _playback.advance(delta)
        if _actor.global_position.y < _spawn.y - 200:
            _actor.global_position = _spawn
            _actor.velocity = Vector3.ZERO
            _route.clear()
        GameState.set_preview_position(_actor.global_position)
    var offset := _camera_offset()
    _camera.global_position = _camera.global_position.lerp(
        _actor.global_position + offset, minf(delta * 6.0, 1.0))
    _camera.look_at(_actor.global_position + Vector3(0, 0.03, 0), Vector3.UP)


func _unhandled_input(event: InputEvent) -> void:
    if event is InputEventMouseButton and event.pressed and event.button_index in [MOUSE_BUTTON_WHEEL_UP, MOUSE_BUTTON_WHEEL_DOWN]:
        zoom_by(-0.5 if event.button_index == MOUSE_BUTTON_WHEEL_UP else 0.5)
    elif _region != null and event is InputEventMouseButton and event.pressed and event.button_index == MOUSE_BUTTON_LEFT:
        var start := _camera.project_ray_origin(event.position)
        var end := start + _camera.project_ray_normal(event.position) * _camera.far
        var query := PhysicsRayQueryParameters3D.create(start, end, 1, [_actor.get_rid()])
        var hit := get_world_3d().direct_space_state.intersect_ray(query)
        if not hit.is_empty():
            navigate_to(hit.position)
    elif event is InputEventMouseMotion and Input.is_mouse_button_pressed(MOUSE_BUTTON_RIGHT):
        _camera_angle -= event.relative.x * 0.006
        _pitch = clampf(_pitch + event.relative.y * 0.004, 0.06, 1.23)
    elif event is InputEventScreenDrag:
        _camera_angle -= event.relative.x * 0.005
    elif event is InputEventKey and event.pressed and not event.echo and event.keycode == KEY_F9:
        if _rig_preview.has_original_rig:
            _rig_preview.visible = not _rig_preview.visible
            _hud.notify("29-frame original-source rest preview (no mesh/animation parity)" if _rig_preview.visible else "Rest preview hidden")
        else:
            _hud.notify("No original X rig IR. Run RanPort x_skeleton converter after LFS hydration")
    elif event is InputEventKey and event.pressed and not event.echo and event.keycode == KEY_ESCAPE:
        _hud.close_panel()


func _show_model(path: String) -> void:
    var instance: Node3D = AssetCatalog.load_model_preview(path)
    if instance == null:
        _hud.notify("Model is missing, not yet imported, or not a GLB scene")
        return
    if _shown_model != null:
        _shown_model.queue_free()
    _shown_model = instance
    add_child(_shown_model)
    _shown_model.position = _actor.global_position + Vector3(2, 0, 0)
    _hud.notify("Experimental model preview (not original-client parity)")
