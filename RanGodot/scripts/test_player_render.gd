extends SceneTree
## Deterministic reference captures from the actual generated rigs and world.
const Driver := preload("res://scripts/clip_playback.gd")

func _initialize() -> void:
    call_deferred("_capture")

func _save_frame(name: String) -> void:
    for i in range(4):
        await RenderingServer.frame_post_draw
    var frame := root.get_texture().get_image()
    if frame == null or frame.save_png(OS.get_cmdline_user_args()[0].path_join(name + ".png")) != OK:
        push_error("Failed to capture " + name)
        quit(2)

func _capture() -> void:
    var main := (load("res://scenes/main.tscn") as PackedScene).instantiate()
    root.add_child(main)
    for i in range(35):
        await physics_frame
    main.get("_hud")._toast_card.hide()
    await _save_frame("field")
    main.get("_hud")._open_panel("Inventory")
    await _save_frame("wardrobe")
    main.get("_hud").close_panel()
    main.get("_hud")._open_panel("Map")
    await _save_frame("map")
    main.get("_hud").close_panel()
    main.set_physics_process(false)
    var hud: CanvasLayer = main.get("_hud")
    hud.visible = false
    var actor: CharacterBody3D = main.get("_actor")
    actor.visible = false
    var camera: Camera3D = main.get("_camera")
    var origin := actor.global_position - Vector3.UP * 0.9
    camera.global_position = origin + Vector3(0, 1.18, 3.1)
    camera.fov = 46.0
    camera.look_at(origin + Vector3.UP * 0.92)
    var actors := []
    for scene in ["character", "o_w1"]:
        var body := (load("res://generated/" + scene + ".tscn") as PackedScene).instantiate() as Node3D
        main.add_child(body)
        body.global_position = origin + Vector3.RIGHT * (-0.65 if actors.is_empty() else 0.65)
        body.scale = Vector3.ONE * 0.1
        var driver := Driver.new(body.get_node("AnimationPlayer"))
        driver.locomotion(false)
        driver.advance(0.21)
        actors.append(body)
    await _save_frame("front")
    for body in actors:
        body.rotate_y(PI)
    await _save_frame("back")
    for body in actors:
        body.free()
    actor.visible = true
    hud.visible = true
    main.set_physics_process(true)
    if not main.call("switch_world", 1) or not main.call("select_character", 8) or not main.call("wear", "badschoollook"):
        push_error("Could not switch map and outfit")
        quit(2)
        return
    for i in range(35):
        await physics_frame
    await _save_frame("player")
    main.call("set_lighting", 17.75, 0.27)
    await _save_frame("dusk")
    print("PLAYER_RENDER_PASS")
    quit(0)
