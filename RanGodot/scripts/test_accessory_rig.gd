extends SceneTree
## Source-backed render-resource, exact affine, bone following and mask regressions.
const Rig := preload("res://scripts/accessory_rig.gd")
const Driver := preload("res://scripts/clip_playback.gd")
var _animated := 0
var _vertices := 0
var _masks := 0
var _weapons := 0


func _initialize() -> void:
    call_deferred("_run")


func _check(condition: bool, message: String) -> bool:
    if not condition:
        push_error("ACCESSORY_RIG_FAILED: " + message)
        quit(2)
    return condition


func _d3dx_point(source: Vector3, affine: Dictionary, rig_scale: float) -> Vector3:
    # Independent row-vector evaluation: scale, roll Z, pitch X, yaw Y, translate,
    # then the coordinate reflection used by the original X/BIN conversion.
    var point := source * Vector3(affine.scale[0], affine.scale[1], affine.scale[2]) * rig_scale
    var pitch := deg_to_rad(float(affine.rotation[0]))
    var yaw := deg_to_rad(float(affine.rotation[1]))
    var roll := deg_to_rad(float(affine.rotation[2]))
    point = Vector3(point.x * cos(roll) - point.y * sin(roll), point.x * sin(roll) + point.y * cos(roll), point.z)
    point = Vector3(point.x, point.y * cos(pitch) - point.z * sin(pitch), point.y * sin(pitch) + point.z * cos(pitch))
    point = Vector3(point.x * cos(yaw) + point.z * sin(yaw), point.y, -point.x * sin(yaw) + point.z * cos(yaw))
    point += Vector3(affine.translation[0], affine.translation[1], affine.translation[2])
    return Vector3(point.x, point.y, -point.z)


func _geometry(model: Node3D, expected_rig: Skeleton3D) -> bool:
    var count := 0
    for node in model.find_children("*", "MeshInstance3D", true, false):
        var mesh := node as MeshInstance3D
        if not _check(mesh.mesh != null and mesh.skin != null, "Missing original mesh/skin"):
            return false
        var rig := mesh.get_node_or_null(mesh.skeleton) as Skeleton3D
        if not _check(rig == expected_rig, "Mesh bound to the wrong rig"):
            return false
        for i in range(mesh.skin.get_bind_count()):
            if not _check(rig.find_bone(mesh.skin.get_bind_name(i)) >= 0, "Unknown original joint"):
                return false
        for surface in range(mesh.mesh.get_surface_count()):
            var arrays := mesh.mesh.surface_get_arrays(surface)
            var positions: PackedVector3Array = arrays[Mesh.ARRAY_VERTEX]
            var uv: PackedVector2Array = arrays[Mesh.ARRAY_TEX_UV]
            var weights: PackedFloat32Array = arrays[Mesh.ARRAY_WEIGHTS]
            var material := mesh.get_active_material(surface) as BaseMaterial3D
            if not _check(positions.size() > 2 and uv.size() == positions.size() and weights.size() >= positions.size() * 4,
                    "Missing original positions, UVs or skin weights"):
                return false
            if not _check(material != null and material.albedo_texture != null, "Missing embedded original texture"):
                return false
            _vertices += positions.size()
        count += 1
    return _check(count > 0, "No original accessory geometry")


func _attachment(controller: Node3D, host_rig: Skeleton3D, entry: Dictionary, peace: bool) -> bool:
    var item: Dictionary = controller._equipped[int(entry.slot)]
    var source := Vector3(0.31, 0.72, -0.19)
    var bone: int = host_rig.find_bone(entry.back_bone if peace else entry.bone)
    var affine: Dictionary = entry.peace_transform if peace else entry.bone_transform
    var local := source * float(entry.scale)
    if entry.has("bind_reference"):
        var m: Array = entry.bind_reference.matrix.original_d3dx_row_major
        local = Vector3(local.x * m[0] + local.y * m[4] + local.z * m[8] + m[12],
            local.x * m[1] + local.y * m[5] + local.z * m[9] + m[13],
            local.x * m[2] + local.y * m[6] + local.z * m[10] + m[14])
    var expected := host_rig.global_transform * host_rig.get_bone_global_pose(bone) * _d3dx_point(local, affine, 1.0)
    var actual: Vector3 = item.model.global_transform * Vector3(source.x, source.y, -source.z)
    return _check(actual.distance_to(expected) < 0.0001, "D3DX host/affine mismatch: " + entry.id)


func _posed_bounds(mesh: MeshInstance3D, host: Node3D) -> AABB:
    var rig := mesh.get_node(mesh.skeleton) as Skeleton3D
    rig.force_update_all_bone_transforms()
    var space := host.global_transform.affine_inverse() * rig.global_transform
    var transforms := []
    for i in range(mesh.skin.get_bind_count()):
        transforms.append(space * rig.get_bone_global_pose(rig.find_bone(mesh.skin.get_bind_name(i))) * mesh.skin.get_bind_pose(i))
    var box := AABB()
    for surface in range(mesh.mesh.get_surface_count()):
        var arrays := mesh.mesh.surface_get_arrays(surface)
        var positions: PackedVector3Array = arrays[Mesh.ARRAY_VERTEX]
        var stride := int(arrays[Mesh.ARRAY_BONES].size() / positions.size())
        for i in range(positions.size()):
            var point := Vector3.ZERO
            for j in range(stride):
                var index := i * stride + j
                var weight: float = arrays[Mesh.ARRAY_WEIGHTS][index]
                if weight > 0.0:
                    point += weight * (transforms[int(arrays[Mesh.ARRAY_BONES][index])] * positions[i])
            if surface == 0 and i == 0:
                box.position = point
            box = box.expand(point)
    return box


func _sample(entry: Dictionary) -> bool:
    var female: bool = String(entry.host_skeleton).to_lower() == "b_w.x"
    var body := (load("res://generated/o_w1.tscn" if female else "res://generated/character.tscn") as PackedScene).instantiate() as Node3D
    root.add_child(body)
    body.transform = Transform3D(Basis.from_euler(Vector3(0.31, 0.52, -0.2)) * Basis.from_scale(Vector3(0.12, 0.095, 0.108)), Vector3(3, 1, -2))
    var host_rig := body.get_node("Skeleton3D") as Skeleton3D
    var driver := Driver.new(body.get_node("AnimationPlayer"))
    driver.locomotion(false)
    driver.advance(0.21)
    var controller := Rig.new()
    if not _check(controller.setup(body, entry.host_skeleton) and controller.equip(entry), controller.last_error):
        return false
    var item: Dictionary = controller._equipped[int(entry.slot)]
    var own_rig := item.model.get_node("Skeleton3D") as Skeleton3D
    if not _geometry(item.model, own_rig):
        return false
    var before := []
    own_rig.force_update_all_bone_transforms()
    for bone in range(own_rig.get_bone_count()):
        before.append(own_rig.get_bone_global_pose(bone))
    controller.advance(0.18)
    own_rig.force_update_all_bone_transforms()
    for bone in range(own_rig.get_bone_count()):
        if not before[bone].is_equal_approx(own_rig.get_bone_global_pose(bone)):
            _animated += 1
            break
    for peace in [true, false]:
        controller.set_attack_mode(not peace)
        if not _attachment(controller, host_rig, entry, peace and int(entry.slot) in [4, 5]):
            return false
    driver.advance(0.35)
    controller.advance(0.11)
    if not _attachment(controller, host_rig, entry, false):
        return false
    # A rejected mismatched host must preserve currently equipped geometry.
    var rejected := entry.duplicate(true)
    rejected.host_skeleton = "b_m.x" if female else "b_w.x"
    if not _check(not controller.equip(rejected) and controller._equipped[int(entry.slot)].model == item.model,
            "Failed equip replaced visible geometry"):
        return false
    if entry.has("bind_reference"):
        rejected = entry.duplicate(true)
        rejected.bind_reference.matrix.origin[0] += 2.0
        if not _check(not controller.equip(rejected), "Mismatched legacy reference accepted"):
            return false
    var hidden := [int(entry.slot)]
    if int(entry.mask_slot) >= 0:
        hidden.append(int(entry.mask_slot))
        if not _check(is_instance_valid(item.mask), "Original replacement mask absent") or not _geometry(item.mask, host_rig):
            return false
        var bounds := _posed_bounds(item.mask.get_children()[0], body)
        var chest := host_rig.get_bone_global_pose(host_rig.find_bone("Bip01_Spine2")).origin
        if not _check(bounds.is_finite() and bounds.position.y > 5.0 and bounds.end.y < 22.0
                and bounds.size.length() < 17.0 and bounds.get_center().distance_to(chest) < 5.0,
                "Deformed CPS mask is displaced from host torso: " + str(bounds)):
            return false
        for mesh in item.model.find_children("*", "MeshInstance3D", true, false):
            var cape_bounds := _posed_bounds(mesh, body)
            var anchor: Vector3 = body.global_transform.affine_inverse() * own_rig.global_transform * own_rig.get_bone_global_pose(0).origin
            if not _check(cape_bounds.is_finite() and cape_bounds.position.y > -1.0 and cape_bounds.end.y < 22.0
                    and cape_bounds.size.x < 18.0 and cape_bounds.size.z < 18.0
                    and cape_bounds.get_center().distance_to(chest) < 12.0 and anchor.distance_to(chest) < 4.0,
                    "Deformed cloak is displaced from host back: " + str(cape_bounds)):
                return false
        _masks += 1
    if int(entry.slot) == 4:
        hidden.append(5)
        controller.select_animation(1)
        if not _check(String(item.driver.current).contains("_attack/"), "Native ABF attack clip not selected"):
            return false
        controller.advance(5.0)
        if not _check(String(item.driver.current).contains("_stay/"), "Native attack did not return to stay"):
            return false
        _weapons += 1
    var selected := {}
    for node in body.get_children():
        if node is MeshInstance3D and node.has_meta("slot"):
            var slot := int(node.get_meta("slot"))
            if slot in hidden and not _check(not node.visible, "Original replaced slot still visible"):
                return false
            # Choose another real garment while a mask is hiding that slot.
            if slot == 1:
                node.visible = node.get_meta("style") == "badschoollook"
            selected[node] = node.visible if slot == 1 else controller._base_visibility[node]
    controller.refresh_base_visibility([1])
    controller.unequip(int(entry.slot))
    for node in selected:
        if not _check(node.visible == selected[node], "Unequip did not restore selected original clothes"):
            return false
    body.free()
    return true


func _run() -> void:
    var affine := {"translation": [2.0, -3.0, 4.0], "rotation": [21.0, 37.0, -63.0], "scale": [1.2, 0.7, 2.3]}
    var source := Vector3(0.19, 2.7, -0.51)
    if not _check((Rig.native_affine(affine, 1.7) * Vector3(source.x, source.y, -source.z)).distance_to(_d3dx_point(source, affine, 1.7)) < 0.00001,
            "Noncommuting three-axis D3DX affine failed"):
        return
    var catalog: Variant = JSON.parse_string(FileAccess.get_file_as_string("res://generated/accessories.json"))
    if not _check(catalog is Dictionary and catalog.get("entries") is Array and catalog.entries.size() >= 6, "Missing compiled source accessory catalog"):
        return
    for entry in catalog.entries:
        if not _sample(entry):
            return
        await process_frame
    if not _check(_animated >= 4 and _masks >= 2 and _weapons >= 2, "Missing native animation/mask/weapon coverage"):
        return
    print("ACCESSORY_RIG_PASS entries=", catalog.entries.size(), " vertices=", _vertices, " animated=", _animated, " masks=", _masks, " weapons=", _weapons)
    quit(0)
