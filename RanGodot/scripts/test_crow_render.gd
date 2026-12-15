extends SceneTree
## Actual source NPC/monster raster captures; invoke with a real display/Mesa.
var _destination := ""
var _world: Node3D
var _camera: Camera3D
var _label: Label
var _bodies := {}


func _initialize() -> void:
    call_deferred("_run")


func _save(name: String) -> bool:
    for frame in range(4):
        await RenderingServer.frame_post_draw
    var image := root.get_texture().get_image()
    if image == null or image.save_png(_destination.path_join(name + ".png")) != OK:
        push_error("CROW_RENDER_FAIL: capture " + name)
        quit(2)
        return false
    return true


func _run() -> void:
    var args := OS.get_cmdline_user_args()
    if args.size() != 1:
        push_error("Expected existing absolute screenshot directory")
        quit(2)
        return
    _destination = args[0]
    root.size = Vector2i(1280, 720)
    _world = Node3D.new()
    root.add_child(_world)
    var environment := WorldEnvironment.new()
    environment.environment = Environment.new()
    environment.environment.background_mode = Environment.BG_COLOR
    environment.environment.background_color = Color(0.035, 0.045, 0.065)
    environment.environment.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
    environment.environment.ambient_light_color = Color(0.85, 0.88, 1)
    environment.environment.ambient_light_energy = 0.65
    _world.add_child(environment)
    var light := DirectionalLight3D.new()
    light.rotation_degrees = Vector3(-55, -28, 0)
    light.light_energy = 1.3
    _world.add_child(light)
    var floor_mesh := MeshInstance3D.new()
    var plane := PlaneMesh.new()
    plane.size = Vector2(7, 7)
    floor_mesh.mesh = plane
    var material := StandardMaterial3D.new()
    material.albedo_color = Color(0.13, 0.16, 0.21)
    material.roughness = 0.95
    floor_mesh.material_override = material
    floor_mesh.position.y = -0.04
    _world.add_child(floor_mesh)
    _camera = Camera3D.new()
    _world.add_child(_camera)
    _camera.position = Vector3(0, 1.1, 4.4)
    _camera.fov = 38
    _camera.look_at(Vector3(0, 0.9, 0))
    _camera.current = true
    var layer := CanvasLayer.new()
    _world.add_child(layer)
    _label = Label.new()
    _label.position = Vector2(28, 22)
    _label.add_theme_font_size_override("font_size", 22)
    layer.add_child(_label)
    var catalog: Variant = JSON.parse_string(FileAccess.get_file_as_string("res://generated/crow_previews.json"))
    if not catalog is Dictionary or not catalog.get("entries") is Array:
        push_error("CROW_RENDER_FAIL: source preview catalog missing")
        quit(2)
        return
    for entry in catalog.entries:
        if int(entry.native_id) not in [196616, 0]:
            continue
        var body := (load(entry.scene) as PackedScene).instantiate() as Node3D
        _world.add_child(body)
        body.scale = Vector3.ONE * float(entry.preview_unit_scale) * float(entry.chf_scale)
        body.position.x = -0.67 if int(entry.native_id) == 196616 else 0.67
        var player := body.get_node("AnimationPlayer") as AnimationPlayer
        player.callback_mode_process = AnimationMixer.ANIMATION_CALLBACK_MODE_PROCESS_MANUAL
        if not player.has_animation(entry.stay_clip):
            push_error("CROW_RENDER_FAIL: native stay clip missing")
            quit(2)
            return
        player.play(entry.stay_clip, 0)
        player.seek(0.2, true)
        player.advance(0)
        _bodies[int(entry.native_id)] = body
    if _bodies.size() != 2:
        push_error("CROW_RENDER_FAIL: required source IDs absent")
        quit(2)
        return
    _label.text = "Grocery Merchant (8/3) and Little Hooligan (0/0)\nOriginal CHF, CPS, textures and native stay animation · offline preview"
    if not await _save("crow_stay_front"):
        return
    _camera.position.z = -4.4
    _camera.look_at(Vector3(0, 0.9, 0))
    if not await _save("crow_stay_back"):
        return
    var attacker := _bodies[0].get_node("AnimationPlayer") as AnimationPlayer
    var action := "a_mob_chain_att01/whole_body"
    if not attacker.has_animation(action):
        push_error("CROW_RENDER_FAIL: native attack animation missing")
        quit(2)
        return
    attacker.play(action, 0)
    attacker.seek(0.70, true)
    attacker.advance(0)
    _camera.position.z = 4.4
    _camera.look_at(Vector3(0, 0.9, 0))
    _label.text = "Little Hooligan · original attack clip at 0.70 seconds\nSource animation rendering only; AI, combat, dialogue and vendor behavior are not implemented"
    if not await _save("crow_attack"):
        return
    print("CROW_RENDER_PASS captures=3")
    quit(0)
