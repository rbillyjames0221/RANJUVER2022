extends SceneTree
## Actual source meshes on original male/female bodies, captured by the renderer.
const Rig := preload("res://scripts/accessory_rig.gd")
const Driver := preload("res://scripts/clip_playback.gd")
var _world: Node3D
var _camera: Camera3D
var _label: Label
var _destination := ""


func _initialize() -> void:
    call_deferred("_run")


func _save(name: String) -> bool:
    for i in range(4):
        await RenderingServer.frame_post_draw
    var frame := root.get_texture().get_image()
    if frame == null or frame.save_png(_destination.path_join(name + ".png")) != OK:
        push_error("Accessory render capture failed: " + name)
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
    root.size = Vector2i(1280, 840)
    _world = Node3D.new()
    root.add_child(_world)
    var environment := WorldEnvironment.new()
    environment.environment = Environment.new()
    environment.environment.background_mode = Environment.BG_COLOR
    environment.environment.background_color = Color(0.035, 0.045, 0.065)
    environment.environment.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
    environment.environment.ambient_light_color = Color(0.85, 0.88, 1.0)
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
    floor_mesh.position.y = -0.02
    _world.add_child(floor_mesh)
    _camera = Camera3D.new()
    _world.add_child(_camera)
    _camera.position = Vector3(0, 1.13, 4.4)
    _camera.fov = 41
    _camera.look_at(Vector3(0, 0.88, 0))
    _camera.current = true
    var layer := CanvasLayer.new()
    _world.add_child(layer)
    _label = Label.new()
    _label.position = Vector2(28, 22)
    _label.add_theme_font_size_override("font_size", 22)
    layer.add_child(_label)
    var catalog: Variant = JSON.parse_string(FileAccess.get_file_as_string("res://generated/accessories.json"))
    if not catalog is Dictionary or not catalog.get("entries") is Array:
        push_error("No source accessory catalog")
        quit(2)
        return
    var sets := {"cloaks": [], "wings": [], "weapons": []}
    for entry in catalog.entries:
        if int(entry.mask_slot) >= 0:
            sets.cloaks.append(entry)
        elif int(entry.slot) in [4, 5]:
            sets.weapons.append(entry)
        elif "wing" in String(entry.id).to_lower():
            sets.wings.append(entry)
    for group in sets:
        var bodies := []
        var controllers := []
        for entry in sets[group]:
            var female: bool = String(entry.host_skeleton).to_lower() == "b_w.x"
            var body := (load("res://generated/o_w1.tscn" if female else "res://generated/character.tscn") as PackedScene).instantiate() as Node3D
            _world.add_child(body)
            body.scale = Vector3.ONE * 0.1
            body.position.x = 0.68 if female else -0.68
            var driver := Driver.new(body.get_node("AnimationPlayer"))
            driver.locomotion(false)
            driver.advance(0.21)
            var controller := Rig.new()
            if not controller.setup(body, entry.host_skeleton) or not controller.equip(entry):
                push_error("Accessory render equip failed: " + controller.last_error)
                quit(2)
                return
            controller.set_attack_mode(true)
            controller.advance(0.18)
            bodies.append(body)
            controllers.append(controller)
        if bodies.size() != 2:
            push_error("Expected original male/female " + group)
            quit(2)
            return
        _label.text = "Original %s · male and female · front\nSource geometry, skin, texture and native animation" % group
        if not await _save(group + "_front"):
            return
        for body in bodies:
            body.rotation.y = PI
        _label.text = "Original %s · male and female · back\nSource geometry, skin, texture and native animation" % group
        if not await _save(group + "_back"):
            return
        if group == "weapons":
            for controller in controllers:
                controller.set_attack_mode(false)
            _label.text = "Original weapons · native peace-zone back attachment\nSource ABL back bone and peace affine"
            if not await _save("weapons_back_sheathed"):
                return
        for body in bodies:
            body.free()
    print("ACCESSORY_RENDER_PASS captures=7")
    quit(0)
