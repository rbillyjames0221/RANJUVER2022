extends SceneTree
## Actual scene captures at unchanged native NPC anchors; no generated imagery.
var output := ""

func _initialize() -> void:
    call_deferred("_run")

func _run() -> void:
    var arguments := OS.get_cmdline_user_args()
    if DisplayServer.get_name() == "headless" or arguments.is_empty():
        push_error("CAMPUS_RENDER requires a rendering display and output directory")
        quit(77)
        return
    output = arguments[0]
    DirAccess.make_dir_recursive_absolute(output)
    var main = load("res://scenes/main.tscn").instantiate()
    root.add_child(main)
    await process_frame
    main.select_character(8)
    var expected := 3 if "--interiors-only" in arguments else 6
    var maps := [0, 4, 7] if expected == 3 else [0, 4, 7, 2, 5, 8]
    var captured := 0
    for id in maps:
        var index := -1
        for i in main.maps.size():
            var ids: Array = main.maps[i].get("native_map_ids", [])
            if ids.size() == 1 and int(ids[0]) == id:
                index = i
                break
        if index < 0 or not await main.travel_world(index):
            push_error("CAMPUS_RENDER required school scene missing: %d" % id)
            quit(2)
            return
        for i in range(4):
            await physics_frame
        main.set_physics_process(false)
        var preview: Node3D = main._crow_preview
        if preview == null or preview._models.is_empty():
            push_error("CAMPUS_RENDER original source actor is missing")
            quit(2)
            return
        var source_actor: Node3D = preview._models[0]
        var point := source_actor.global_position
        var rotation := source_actor.global_rotation.y
        var desired := point + Vector3(1.6, 0, 0).rotated(Vector3.UP, rotation)
        var grounded := NavigationServer3D.map_get_closest_point(main._region.get_navigation_map(), desired)
        main._actor.global_position = grounded + Vector3.UP * 0.9
        main._actor.rotation.y = rotation
        var state = root.get_node("GameState")
        state.set_preview_position(main._actor.global_position)
        main._playback.play(main._playback.find_clip("_stay"), 0.0)
        main._playback.advance(0.25)
        main._camera.global_position = point + Vector3(0.6, 2.5, 6.0).rotated(Vector3.UP, rotation)
        main._camera.look_at(point + Vector3(0.6, 1.0, 0).rotated(Vector3.UP, rotation))
        main._hud._toast_card.hide()
        for i in range(5):
            await RenderingServer.frame_post_draw
        var frame := root.get_texture().get_image()
        if frame == null or frame.is_empty() or frame.save_png(output.path_join("campus_%d.png" % id)) != OK:
            push_error("CAMPUS_RENDER frame write failed")
            quit(2)
            return
        captured += 1
    main.free()
    await process_frame
    print("CAMPUS_RENDER_PASS captures=", captured, " source_geometry source_actor_positions")
    quit(0 if captured == expected else 2)
