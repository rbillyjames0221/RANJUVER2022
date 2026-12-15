extends SceneTree
## Real source NPC selection, original dialogue binding, occlusion and isolation.
var failures := 0

func _initialize() -> void:
    call_deferred("_run")

func check(value: bool, message: String) -> void:
    if not value:
        failures += 1
        push_error("CROW_PICK: " + message)

func _run() -> void:
    var main = load("res://scenes/main.tscn").instantiate()
    root.add_child(main)
    await process_frame
    var index := -1
    for i in main.maps.size():
        var ids: Array = main.maps[i].get("native_map_ids", [])
        if ids.size() == 1 and int(ids[0]) == 0:
            index = i
            break
    if index < 0 or not await main.travel_world(index):
        push_error("CROW_PICK: original Sacred Gate interior unavailable")
        main.free()
        quit(2)
        return
    main.set_physics_process(false)
    var controller: Node3D = main._crow_preview
    var merchant: Node3D = controller._models[0]
    var area := merchant.get_node_or_null("OriginalDialoguePick") as Area3D
    check(area != null, "Original NPC has no separate selection area")
    if area == null:
        main.free()
        quit(2)
        return
    check(area.collision_layer == (1 << 9) and area.collision_mask == 0, "Selection area blocks ordinary character physics")
    var hitbox := area.get_child(0) as CollisionShape3D
    var shape := hitbox.shape as BoxShape3D
    var target := hitbox.global_position + Vector3.UP * shape.size.y * 0.32
    var camera: Camera3D = main._camera
    camera.global_position = target + Vector3(0, 0, 5).rotated(Vector3.UP, merchant.global_rotation.y)
    camera.look_at(target)
    for frame in range(4):
        await physics_frame
    var screen_point := camera.unproject_position(target)
    check(main.inspect_crow_at(screen_point), "Picking original merchant did not open its original dialogue")
    main._hud.close_panel()
    check(main._hud.open_native_dialogue(196616), "Original merchant dialogue cannot open directly")
    main._hud.close_panel()
    check(not main.inspect_crow_at(Vector2(NAN, 0)), "Nonfinite screen position accepted")
    var wall := StaticBody3D.new()
    var blocker := CollisionShape3D.new()
    var box := BoxShape3D.new()
    box.size = Vector3(2, 2, 2)
    blocker.shape = box
    wall.add_child(blocker)
    main.add_child(wall)
    wall.global_position = target.lerp(camera.global_position, 0.5)
    for frame in range(2):
        await physics_frame
    check(not main.inspect_crow_at(screen_point), "NPC behind a world body remained selectable")
    wall.free()
    for frame in range(2):
        await physics_frame
    check(main.inspect_crow_at(screen_point), "Removing occlusion did not restore selection")
    main._hud.close_panel()
    var state = root.get_node("GameState")
    state.stage = state.Stage.LOGIN
    check(not main.inspect_crow_at(screen_point), "Live-mode state opened an offline NPC dialogue")
    check(area.collision_layer == 0, "Leaving offline left the NPC selection layer active")
    state.reset_offline()
    check(area.collision_layer == (1 << 9), "Offline reset did not restore the isolated selection layer")
    # Malformed native map identity cannot coerce itself to the valid ID zero.
    var original_ids: Array = main.maps[index].native_map_ids.duplicate()
    for invalid: Variant in ["0", ["garbage"], [NAN], [0.25], [-1], [4294967296.0]]:
        main.maps[index].native_map_ids = invalid
        main._place_crows(index)
        check(main._crow_preview == null, "Malformed map identity created a native ID-zero layout")
    main.maps[index].native_map_ids = original_ids
    main._place_crows(index)
    check(main._crow_preview != null and main._crow_preview._models.size() == 1, "Valid native ID-zero layout could not be restored")
    var lifetime: WeakRef = weakref(main._crow_preview._models[0].get_node("OriginalDialoguePick"))
    main.free()
    await process_frame
    check(lifetime.get_ref() == null, "Closing the world retained a selection collider")
    if failures == 0:
        print("CROW_PICK_PASS original_dialogue occlusion offline_isolation native_zero lifetime")
    quit(1 if failures else 0)
