extends Node3D
## Executable offline 3D/client UI slice, NOT the original RAN gameplay.
## Imported models remain optional until RanClient .x + animation parity is proven.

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
    _build_environment()
    _build_actor()
    _build_camera()
    _build_rig_preview()
    _hud = HUD_SCRIPT.new()
    add_child(_hud)
    _hud.model_requested.connect(_show_model)
    GameState.reset_offline()


func _build_environment() -> void:
    var env := Environment.new()
    env.background_mode = Environment.BG_COLOR
    env.background_color = Color(0.065, 0.093, 0.14)
    env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
    env.ambient_light_color = Color(0.64, 0.75, 0.95)
    env.ambient_light_energy = 0.85
    var world_env := WorldEnvironment.new()
    world_env.environment = env
    add_child(world_env)

    var sun := DirectionalLight3D.new()
    sun.rotation_degrees = Vector3(-56, -24, 0)
    sun.light_energy = 1.15
    add_child(sun)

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


func _load_world() -> bool:
    const SOURCE := "res://generated/world.tscn"
    if not ResourceLoader.exists(SOURCE):
        return false
    var scene := load(SOURCE) as PackedScene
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
    const AVATAR := "res://generated/character.tscn"
    if ResourceLoader.exists(AVATAR):
        var scene := load(AVATAR) as PackedScene
        if scene:
            var model := scene.instantiate() as Node3D
            var player := model.get_node_or_null("AnimationPlayer") as AnimationPlayer
            if player and model.has_node("Skeleton3D"):
                _playback = Playback.new(player)
                _playback.locomotion(false)
                if not _playback.current.is_empty():
                    _avatar = model
                    model.scale = Vector3.ONE * 0.1
                    model.position.y = -0.9
                    _actor.add_child(model)
                    mesh_instance.visible = false
                    return
                _playback = null
            model.free()


func _build_camera() -> void:
    _camera = Camera3D.new()
    _camera.current = true
    _camera.fov = 65.0
    _camera.near = 0.05
    _camera.far = 800.0
    _camera.position = _spawn + Vector3(0, 5.8, 9.0)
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
        _actor.velocity.x = dir.x * MOVE_SPEED
        _actor.velocity.z = dir.z * MOVE_SPEED
        if not _actor.is_on_floor():
            _actor.velocity.y -= GRAVITY * delta
        else:
            _actor.velocity.y = -0.2
        _actor.move_and_slide()
        if _playback:
            var moving := not dir.is_zero_approx()
            if moving:
                _avatar.rotation.y = atan2(-dir.x, -dir.z)
            _playback.locomotion(moving)
            _playback.advance(delta)
        if _actor.global_position.y < _spawn.y - 200:
            _actor.global_position = _spawn
            _actor.velocity = Vector3.ZERO
            _route.clear()
        GameState.set_preview_position(_actor.global_position)
    var offset := Vector3(0, 5.8, 9.0).rotated(Vector3.UP, _camera_angle)
    _camera.global_position = _camera.global_position.lerp(
        _actor.global_position + offset, minf(delta * 6.0, 1.0))
    _camera.look_at(_actor.global_position + Vector3(0, 0.35, 0), Vector3.UP)


func _unhandled_input(event: InputEvent) -> void:
    if _region != null and event is InputEventMouseButton and event.pressed and event.button_index == MOUSE_BUTTON_LEFT:
        var start := _camera.project_ray_origin(event.position)
        var end := start + _camera.project_ray_normal(event.position) * _camera.far
        var query := PhysicsRayQueryParameters3D.create(start, end, 1, [_actor.get_rid()])
        var hit := get_world_3d().direct_space_state.intersect_ray(query)
        if not hit.is_empty():
            navigate_to(hit.position)
    elif event is InputEventMouseMotion and Input.is_mouse_button_pressed(MOUSE_BUTTON_RIGHT):
        _camera_angle -= event.relative.x * 0.006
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
