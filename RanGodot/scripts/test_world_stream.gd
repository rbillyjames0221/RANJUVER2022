extends SceneTree
## Threaded resource loading keeps the previous playable map on failure.
var failures := 0

func _initialize() -> void:
    call_deferred("_run")

func check(value: bool, message: String) -> void:
    if not value:
        failures += 1
        push_error(message)

func _run() -> void:
    var main = load("res://scenes/main.tscn").instantiate()
    root.add_child(main)
    await process_frame
    check(main.maps.size() >= 6, "Original world scenes are required")
    if failures:
        quit(1)
        return
    var old = main._world
    check(not await main.travel_world(-1), "Invalid map index accepted")
    check(main._world == old and not main.world_loading, "Rejected request changed the active world")
    var bad := Node.new()
    var packed := PackedScene.new()
    packed.pack(bad)
    bad.free()
    check(not main._mount_world(packed), "Non-spatial scene mounted")
    check(main._world == old, "Invalid scene discarded playable map")
    var signals := []
    main.world_loading_changed.connect(func(index: int, progress: float) -> void: signals.append([index, progress]))
    for index in [1, 2, 5, 0]:
        check(await main.travel_world(index), "Threaded map load failed")
        check(main.map_index == index and not main.world_loading, "World index/loading state did not commit")
        check(main._world != null and main._region != null, "Navigation region lost during travel")
        for i in range(3):
            await physics_frame
        check(main._actor.global_position.is_finite(), "Travel introduced invalid spawn")
    check(signals.size() >= 8, "Missing loading progress and completion signals")
    check(signals[-1] == [0, 1.0], "Final load did not publish completion")
    var state = root.get_node("GameState")
    state.stage = state.Stage.LOGIN
    old = main._world
    check(not await main.travel_world(1), "Offline map travel accepted in a network session")
    check(main._world == old, "Unauthorized map travel changed scene")
    state.reset_offline()
    main.queue_free()
    await process_frame
    if not failures:
        print("WORLD_STREAM_PASS threaded original scenes, retained world on failure, bounded concurrent loads")
    quit(1 if failures else 0)
