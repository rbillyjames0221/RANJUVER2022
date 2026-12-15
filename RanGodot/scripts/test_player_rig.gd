extends SceneTree
## Numeric regression guard against a shared inverse bind or an extra mesh offset.

func _initialize() -> void:
    call_deferred("_run")


func _bounds(mesh: MeshInstance3D, rig: Skeleton3D) -> AABB:
    var transforms := []
    for i in mesh.skin.get_bind_count():
        var bone := rig.find_bone(mesh.skin.get_bind_name(i))
        transforms.append(rig.get_bone_global_pose(bone) * mesh.skin.get_bind_pose(i))
    var box := AABB()
    for surface in mesh.mesh.get_surface_count():
        var data := mesh.mesh.surface_get_arrays(surface)
        var points: PackedVector3Array = data[Mesh.ARRAY_VERTEX]
        var stride := int(data[Mesh.ARRAY_BONES].size() / points.size())
        for i in points.size():
            var point := Vector3.ZERO
            for j in stride:
                var index := i * stride + j
                var weight: float = data[Mesh.ARRAY_WEIGHTS][index]
                if weight > 0.0:
                    var bind: int = data[Mesh.ARRAY_BONES][index]
                    point += weight * (transforms[bind] * points[i])
            if i == 0 and surface == 0:
                box.position = point
            box = box.expand(point)
    return box


func _check(body: Node3D) -> bool:
    var rig: Skeleton3D = body.get_node("Skeleton3D")
    rig.force_update_all_bone_transforms()
    var head := rig.get_bone_global_pose(rig.find_bone("Bip01_Head")).origin
    var slots := {}
    for part in body.get_children():
        if not part is MeshInstance3D or not part.visible:
            continue
        var slot: int = part.get_meta("slot")
        if slots.has(slot) or not part.transform.is_equal_approx(Transform3D.IDENTITY):
            return false
        var box := _bounds(part, rig)
        if not box.is_finite() or box.size.length() < 0.1:
            return false
        slots[slot] = box
    return (slots.size() == 6 and slots[0].get_center().distance_to(head) < 2.5
            and slots[7].get_center().distance_to(head) < 2.6
            and absf(slots[6].position.y) < 1.0 and slots[6].end.y < 7.0
            and slots[2].end.y > slots[1].position.y - 1.0)


func _run() -> void:
    var main: Variant = (load("res://scenes/main.tscn") as PackedScene).instantiate()
    root.add_child(main)
    main.set_physics_process(false)
    var scenes := {}
    for index in main.roster.size():
        var row: Dictionary = main.roster[index]
        if scenes.has(row.scene):
            continue
        if not main.select_character(index):
            push_error("Cannot load " + row.source)
            quit(2)
            return
        main._playback.advance(0.21)
        for style in main.OUTFITS:
            if not main.wear(style) or not _check(main._avatar):
                push_error("Inconsistent player pose " + row.source + " " + style)
                quit(2)
                return
        if not main.play_action(0):
            push_error("Missing action")
            quit(2)
            return
        main._playback.advance(0.25)
        main._playback.locomotion(true, true)
        if not str(main._playback.current).ends_with("_walk/whole_body"):
            push_error("Walk transition failed")
            quit(2)
            return
        var footfall := "02000624.wav" if row.source.begins_with("o_w") else "02000632.wav"
        main._playback.advance(0.25)
        if not main._voices.has(footfall) or not main._voices[footfall].stream is AudioStreamWAV:
            push_error("No imported footstep " + footfall)
            quit(2)
            return
        main._playback.advance(0.8)
        if main._playback.player.current_animation_position > 0.2:
            push_error("Walk cycle exceeded its source CFG boundary")
            quit(2)
            return
        scenes[row.scene] = true
        await process_frame
    if scenes.size() < 4 or main.roster.size() < 17:
        push_error("Missing player scenes")
        quit(2)
        return
    print("PLAYER_RIG_PASS scenes=", scenes.size(), " roster=", main.roster.size())
    main.queue_free()
    await process_frame
    await create_timer(0.25).timeout
    quit(0)
