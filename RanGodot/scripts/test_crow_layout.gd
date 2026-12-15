extends SceneTree
## Real original map/actor placement, native ID zero, isolation and lifetime.
const Preview := preload("res://scripts/native_crow_preview.gd")
var failures := 0

func _initialize() -> void:
    call_deferred("_run")

func check(value: bool, message: String) -> void:
    if not value:
        failures += 1
        push_error("CROW_LAYOUT: " + message)

func _run() -> void:
    var definitions: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://generated/crow_previews.json"))
    var placements: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://generated/crow_placements.json"))
    var preview := Preview.new()
    root.add_child(preview)
    check(preview.configure(definitions, placements), "Original placement catalogs rejected")
    check(preview.populate(2) == 64, "School exterior source-anchor cap changed")
    for model: Node3D in preview._models:
        check(model.get_meta("native_id") == 0, "Valid monster native ID zero lost")
        var schedule: Dictionary = model.get_meta("schedule")
        var point: Array = schedule.position
        var expected := Vector3(point[0], point[1], -point[2]) * 0.1
        check(model.position.distance_to(expected) < 0.0001, "Source anchor moved")
        check(absf(wrapf(model.rotation.y + float(schedule.rotation[0]), -PI, PI)) < 0.00001, "Source yaw reflection changed")
    var bad := placements.duplicate(true)
    bad.maps[0].schedules[0].position = [NAN, 0, 0]
    check(not preview.configure(definitions, bad), "Nonfinite source placement accepted")
    bad = placements.duplicate(true)
    while bad.maps[0].schedules.size() <= Preview.MAX_PREVIEWS:
        bad.maps[0].schedules.append(bad.maps[0].schedules[0].duplicate(true))
    check(not preview.configure(definitions, bad), "Unbounded scene instances accepted")
    var unsafe := definitions.duplicate(true)
    unsafe.entries[0].scene = "res://generated/crows/../world.tscn"
    check(not preview.configure(unsafe, placements), "Escaping scene reference accepted")
    bad = placements.duplicate(true)
    bad.maps[0].omitted_schedules = {"not": "a count"}
    check(not preview.configure(definitions, bad), "Invalid reporting metadata accepted")
    check(preview.populate(0) == 1, "Rejected config changed the last valid snapshot")
    var altered := definitions.duplicate(true)
    for entry: Dictionary in altered.entries:
        if int(entry.native_id) == 196616:
            entry.stay_loop_flag = not bool(entry.stay_loop_flag)
    check(preview.configure(altered, placements), "Structurally valid alternate metadata rejected too early")
    check(preview.populate(0) == 0 and preview.report.invalid_scenes == [196616], "Manifest overrode the original clip loop flag")
    check(preview.configure(definitions, placements) and preview.populate(0) == 1, "Original layout not restored")
    var former: WeakRef = weakref(preview.get_child(0))
    check(preview.populate(4) == 1, "Second interior source NPC missing")
    check(former.get_ref() == null, "Changing levels retained the prior source actor")
    var state = root.get_node("GameState")
    state.stage = state.Stage.LOGIN
    await process_frame
    await process_frame
    check(not preview.visible, "Offline actors remained visible during a network session")
    check(preview.populate(0) == 0 and preview.get_child_count() == 0, "Network session created offline source actors")
    state.reset_offline()
    preview.free()
    var main = load("res://scenes/main.tscn").instantiate()
    root.add_child(main)
    await process_frame
    var tested := 0
    var previous: WeakRef
    for native_id in [0, 4, 7]:
        var index := -1
        for i in main.maps.size():
            var ids: Array = main.maps[i].get("native_map_ids", [])
            if ids.size() == 1 and int(ids[0]) == native_id:
                index = i
                break
        check(index >= 0, "Required native school interior is not installed")
        if index < 0:
            continue
        check(await main.travel_world(index), "Native school map failed to load")
        for i in range(4):
            await physics_frame
        if previous:
            check(previous.get_ref() == null, "Previous world retained its NPC controller")
        var controller: Node3D = main._crow_preview
        check(controller != null and controller._models.size() == 1, "School did not bind its merchant layout")
        if controller:
            previous = weakref(controller)
            var merchant: Node3D = controller._models[0]
            check(merchant.get_meta("native_id") == 196616, "Incorrect merchant template")
            var query := PhysicsRayQueryParameters3D.create(merchant.global_position + Vector3.UP, merchant.global_position - Vector3.UP)
            var native_floor := main._world.get_node_or_null("NativeWalkSurface") as StaticBody3D
            if native_floor:
                # This assertion concerns the unchanged original render/static
                # floor under the source NPC, independently of native walk cells.
                query.exclude = [native_floor.get_rid()]
            var hit: Dictionary = main.get_world_3d().direct_space_state.intersect_ray(query)
            check(not hit.is_empty() and hit.collider.name == "SourceCollision", "Merchant source anchor has no original floor")
            if not hit.is_empty():
                check(absf(hit.position.y - merchant.global_position.y) < 0.1, "Merchant anchor does not match native floor")
            tested += 1
    main.free()
    await process_frame
    if previous:
        check(previous.get_ref() == null, "Closing world retained source actors")
    if not failures:
        print("CROW_LAYOUT_PASS interiors=", tested, " native_zero=64 exact_source_anchors offline_isolation lifetime")
    quit(1 if failures else 0)
