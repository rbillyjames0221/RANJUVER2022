extends SceneTree
## Numeric gate on actual catalog characters, materials and native animation.
var _vertices := 0
var _clips := 0


func _initialize() -> void:
    call_deferred("_run")


func _check(ok: bool, message: String) -> bool:
    if not ok:
        push_error("CROW_PREVIEW_FAIL: " + message)
        quit(2)
    return ok


func _cloud(body: Node3D) -> PackedVector3Array:
    var points := PackedVector3Array()
    for node in body.find_children("*", "MeshInstance3D", true, false):
        var mesh := node as MeshInstance3D
        if mesh.mesh == null or mesh.skin == null:
            continue
        var rig := mesh.get_node(mesh.skeleton) as Skeleton3D
        rig.force_update_all_bone_transforms()
        var space := body.global_transform.affine_inverse() * rig.global_transform
        var transforms := []
        for i in range(mesh.skin.get_bind_count()):
            var bone := rig.find_bone(mesh.skin.get_bind_name(i))
            if not _check(bone >= 0, "Missing original skin joint"):
                return PackedVector3Array()
            transforms.append(space * rig.get_bone_global_pose(bone) * mesh.skin.get_bind_pose(i))
        for surface in range(mesh.mesh.get_surface_count()):
            var arrays := mesh.mesh.surface_get_arrays(surface)
            var positions: PackedVector3Array = arrays[Mesh.ARRAY_VERTEX]
            var stride := int(arrays[Mesh.ARRAY_BONES].size() / positions.size())
            for i in range(positions.size()):
                var point := Vector3.ZERO
                var total := 0.0
                for j in range(stride):
                    var index := i * stride + j
                    var weight: float = arrays[Mesh.ARRAY_WEIGHTS][index]
                    if weight > 0:
                        point += weight * (transforms[int(arrays[Mesh.ARRAY_BONES][index])] * positions[i])
                        total += weight
                if not _check(point.is_finite() and absf(total - 1.0) < 0.001, "Invalid posed vertex or weights"):
                    return PackedVector3Array()
                points.append(point)
    return points


func _bounds(points: PackedVector3Array) -> AABB:
    var box := AABB(points[0], Vector3.ZERO)
    for point in points:
        box = box.expand(point)
    return box


func _sample(entry: Dictionary) -> bool:
    var packed := load(entry.scene) as PackedScene
    if not _check(packed != null, "Missing compiled crow scene"):
        return false
    var body := packed.instantiate() as Node3D
    root.add_child(body)
    var player := body.get_node_or_null("AnimationPlayer") as AnimationPlayer
    if not _check(player != null and player.has_animation(entry.stay_clip), "Missing native stay clip"):
        body.free()
        return false
    player.callback_mode_process = AnimationMixer.ANIMATION_CALLBACK_MODE_PROCESS_MANUAL
    for node in body.find_children("*", "MeshInstance3D", true, false):
        var mesh := node as MeshInstance3D
        for surface in range(mesh.mesh.get_surface_count()):
            var material := mesh.get_active_material(surface) as StandardMaterial3D
            var arrays := mesh.mesh.surface_get_arrays(surface)
            if not _check(material != null and material.albedo_texture != null,
                    "Untextured source surface in " + str(entry.native_id)):
                body.free()
                return false
            if not _check(arrays[Mesh.ARRAY_TEX_UV] != null and arrays[Mesh.ARRAY_TEX_UV].size() == arrays[Mesh.ARRAY_VERTEX].size(),
                    "Missing original surface UVs"):
                body.free()
                return false
    for row in entry.animations:
        var name := String(row.name) + "/whole_body"
        if not _check(player.has_animation(name), "Missing source clip " + name):
            body.free()
            return false
        var clip := player.get_animation(name)
        player.play(name, 0)
        player.seek(0, true)
        player.advance(0)
        var start := _cloud(body)
        if not _check(start.size() >= 100, "No real source geometry"):
            body.free()
            return false
        var before := _bounds(start)
        var motion := 0.0
        for fraction in [0.37, 0.79]:
            player.seek(clip.length * fraction, true)
            player.advance(0)
            var posed := _cloud(body)
            var box := _bounds(posed)
            if not _check(posed.size() == start.size() and box.size.length() < 100.0
                    and box.size.length() > 1.0 and box.get_center().distance_to(before.get_center()) < 60.0,
                    "Deformed mesh outlier in " + name + " " + str(box)):
                body.free()
                return false
            for i in range(start.size()):
                motion = maxf(motion, posed[i].distance_to(start[i]))
        if not _check(motion > 0.001, "Native clip did not deform actual vertices: " + name):
            body.free()
            return false
        print("CROW_CLIP", entry.native_id, " ", name, " vertices=", start.size(), " motion=", motion, " bounds=", before)
        _clips += 1
    player.play(entry.stay_clip, 0)
    player.seek(0.2, true)
    player.advance(0)
    var standing := _cloud(body)
    var bounds := _bounds(standing)
    _vertices += standing.size()
    var valid := _check(bounds.size.y > 5.0 and bounds.size.y < 40.0 and bounds.position.y > -8.0,
                        "Standing body is displaced or incorrectly bound: " + str(bounds))
    body.free()
    return valid


func _run() -> void:
    var catalog: Variant = JSON.parse_string(FileAccess.get_file_as_string("res://generated/crow_previews.json"))
    if not _check(catalog is Dictionary and catalog.get("entries") is Array and catalog.entries.size() >= 2,
            "Missing original crow preview catalog"):
        return
    var ids := []
    for entry in catalog.entries:
        if not _check(not entry.native_simulation_implemented and not entry.original_runtime_parity_verified,
                "Offline sample was incorrectly labelled as gameplay parity") or not _sample(entry):
            return
        ids.append(int(entry.native_id))
    if not _check(0 in ids and 196616 in ids, "Required source NPC/monster samples absent"):
        return
    print("CROW_PREVIEW_PASS entries=", ids.size(), " vertices=", _vertices, " clips=", _clips)
    quit(0)
