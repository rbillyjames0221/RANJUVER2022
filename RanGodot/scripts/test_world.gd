extends SceneTree
## Run after installing a converted WLD0 scene at generated/world.tscn.
func _initialize() -> void:
    call_deferred("_run")

func _run() -> void:
    var main := (load("res://scenes/main.tscn") as PackedScene).instantiate()
    root.add_child(main)
    var args := OS.get_cmdline_user_args()
    if "--map" in args:
        var index := int(args[args.find("--map") + 1])
        if not main.call("switch_world", index):
            push_error("Failed to load requested map")
            quit(2)
            return
    for i in range(30):
        await physics_frame
    var actor: CharacterBody3D = main.get("_actor")
    var region: NavigationRegion3D = main.get("_region")
    if not region or not actor.is_on_floor() or actor.get_slide_collision_count() == 0:
        push_error("Converted world missing or spawn is not grounded")
        quit(2)
        return
    var floor_body := actor.get_slide_collision(0).get_collider() as StaticBody3D
    if not floor_body or floor_body.name != "SourceCollision":
        push_error("Player did not land on source collision")
        quit(2)
        return
    var origin := actor.global_position
    var goal := Vector3.ZERO
    var found := false
    for direction in [Vector3.FORWARD, Vector3.RIGHT, Vector3.BACK, Vector3.LEFT]:
        goal = NavigationServer3D.map_get_closest_point(region.get_navigation_map(), origin + direction * 3.0)
        if goal.distance_to(origin) >= 2.5 and main.call("navigate_to", goal):
            found = true
            break
    for i in range(100):
        await physics_frame
    var end := actor.global_position
    var miss := Vector2(end.x - goal.x, end.z - goal.z).length()
    if not found or miss > 0.3 or not actor.is_on_floor() or origin.distance_to(end) < 2:
        push_error("Route failed from %s to %s at %s" % [origin, goal, end])
        quit(2)
        return
    if "--require-avatar" in OS.get_cmdline_user_args():
        var avatar: Node3D = main.get("_avatar")
        var playback: Variant = main.get("_playback")
        if avatar == null or playback == null or not String(playback.current).ends_with("_stay/whole_body"):
            push_error("Textured preview avatar did not return to idle")
            quit(2)
            return
    print("WORLD_WALK_PASS start=", origin, " goal=", goal, " end=", end, " polygons=", region.navigation_mesh.get_polygon_count())
    quit(0)
