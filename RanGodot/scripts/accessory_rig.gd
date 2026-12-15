extends Node3D
## Original ABL affine/bone binding, independent ABF animation and CPS body masks.
## APS trails/effects and original shader parity are reported by the catalog.
signal cue(accessory_id: String, kind: String, data: Dictionary)

const Driver := preload("res://scripts/clip_playback.gd")

var last_error := ""
var _host: Node3D
var _skeleton: Skeleton3D
var _host_name := ""
var _attack_mode := false
var _equipped: Dictionary = {}
var _base_visibility: Dictionary = {}
var _sequence := 0


func setup(host: Node3D, original_host_skeleton_name: String) -> bool:
    if host == null or is_instance_valid(_host):
        return _fail("An accessory controller requires one host")
    _skeleton = host.get_node_or_null("Skeleton3D") as Skeleton3D
    if _skeleton == null or original_host_skeleton_name.is_empty():
        return _fail("Host has no identified original skeleton")
    if get_parent() == null:
        host.add_child(self)
    elif get_parent() != host:
        return _fail("Controller must be a direct child of its host")
    _host = host
    _host_name = original_host_skeleton_name.replace("\\", "/").get_file().to_lower()
    transform = Transform3D.IDENTITY
    for node in host.get_children():
        if node is MeshInstance3D and node.has_meta("slot"):
            _base_visibility[node] = node.visible
    return true


func _fail(message: String) -> bool:
    last_error = message
    return false


static func _valid_affine(value: Variant) -> bool:
    if not value is Dictionary:
        return false
    for key in ["translation", "rotation", "scale"]:
        if not value.get(key) is Array or value[key].size() != 3:
            return false
        for number in value[key]:
            if not (number is int or number is float) or not is_finite(float(number)):
                return false
            if key == "scale" and float(number) <= 0.0:
                return false
    return true


static func native_affine(value: Dictionary, rig_scale := 1.0) -> Transform3D:
    # D3DX row-vector S * YawPitchRoll * T becomes column-vector T * R * S.
    # The X/BIN exporter reflects Z, so F * R * F reverses pitch and yaw.
    var angles := Vector3(-float(value.rotation[0]), -float(value.rotation[1]), float(value.rotation[2])) * (PI / 180.0)
    var basis := Basis.from_euler(angles, EULER_ORDER_YXZ)
    basis = basis * Basis.from_scale(Vector3(float(value.scale[0]), float(value.scale[1]), float(value.scale[2])) * rig_scale)
    var offset := Vector3(float(value.translation[0]), float(value.translation[1]), -float(value.translation[2]))
    return Transform3D(basis, offset)


static func _reference_transform(entry: Dictionary) -> Transform3D:
    if not entry.has("bind_reference"):
        return Transform3D.IDENTITY
    var matrix: Dictionary = entry.bind_reference.matrix
    var columns: Array = matrix.basis_columns
    return Transform3D(Basis(Vector3(columns[0][0], columns[0][1], columns[0][2]),
        Vector3(columns[1][0], columns[1][1], columns[1][2]),
        Vector3(columns[2][0], columns[2][1], columns[2][2])),
        Vector3(matrix.origin[0], matrix.origin[1], matrix.origin[2]))


func _valid_reference(entry: Dictionary) -> bool:
    if not entry.has("bind_reference"):
        return true
    var reference: Variant = entry.bind_reference
    if not reference is Dictionary or not reference.get("matrix") is Dictionary:
        return false
    var matrix: Dictionary = reference.matrix
    if not matrix.get("basis_columns") is Array or matrix.basis_columns.size() != 3:
        return false
    var vectors: Array = matrix.basis_columns.duplicate()
    vectors.append(matrix.get("origin"))
    for vector in vectors:
        if not vector is Array or vector.size() != 3:
            return false
        for number in vector:
            if not (number is int or number is float) or not is_finite(float(number)):
                return false
    var product := _skeleton.get_bone_global_rest(_skeleton.find_bone(entry.bone)) * _reference_transform(entry)
    return (product.basis.x.distance_to(Vector3.RIGHT) < 0.0002
        and product.basis.y.distance_to(Vector3.UP) < 0.0002
        and product.basis.z.distance_to(Vector3.BACK) < 0.0002
        and maxf(absf(product.origin.x), maxf(absf(product.origin.y), absf(product.origin.z))) <= 0.25)


static func _branch_transform(node: Node3D, ancestor: Node3D) -> Transform3D:
    var result := Transform3D.IDENTITY
    var cursor: Node = node
    while cursor != ancestor and cursor != null:
        if cursor is Node3D:
            result = cursor.transform * result
        cursor = cursor.get_parent()
    return result


func _scene(path: String) -> PackedScene:
    if not path.begins_with("res://generated/accessories/") or ".." in path or not path.ends_with(".tscn"):
        _fail("Invalid generated accessory scene")
        return null
    if not ResourceLoader.exists(path):
        _fail("Accessory scene has not been built")
        return null
    return load(path) as PackedScene


func _prepare_mask(packed: PackedScene) -> Node3D:
    var source := packed.instantiate() as Node3D
    if source == null:
        _fail("Mask root is not spatial")
        return null
    if not source.get_meta("native_skinweights_verified", false):
        source.free()
        _fail("Mask has no verified original SkinWeights offsets")
        return null
    var container := Node3D.new()
    container.name = "BodyMask"
    var count := 0
    for old in source.find_children("*", "MeshInstance3D", true, false):
        if old.mesh == null or old.skin == null:
            continue
        var old_rig := old.get_node_or_null(old.skeleton) as Skeleton3D
        if old_rig == null:
            _fail("Mask has no source skeleton")
            source.free()
            container.free()
            return null
        var binds := Skin.new()
        for i in range(old.skin.get_bind_count()):
            var bone := String(old.skin.get_bind_name(i))
            var old_index: int = old.skin.get_bind_bone(i)
            if not bone.is_empty():
                old_index = old_rig.find_bone(bone)
            elif old_index >= 0 and old_index < old_rig.get_bone_count():
                bone = String(old_rig.get_bone_name(old_index))
            var new_index := _skeleton.find_bone(bone)
            if old_index < 0 or old_index >= old_rig.get_bone_count() or new_index < 0:
                _fail("Mask joint is absent on host: " + bone)
                source.free()
                container.free()
                return null
            var previous: Transform3D = old.skin.get_bind_pose(i)
            # These are the verified original X SkinWeights matrices. Import
            # frames synthesized from their inverses are transport scaffolding,
            # not an alternate rest pose to retarget onto the native host.
            binds.add_bind(new_index, previous)
            binds.set_bind_name(i, StringName(bone))
        if binds.get_bind_count() == 0:
            _fail("Mask has an empty skin")
            source.free()
            container.free()
            return null
        var mesh := MeshInstance3D.new()
        mesh.name = "Mask_%d" % count
        mesh.mesh = old.mesh
        mesh.skin = binds
        mesh.material_override = old.material_override
        for i in range(old.mesh.get_surface_count()):
            mesh.set_surface_override_material(i, old.get_surface_override_material(i))
        container.add_child(mesh)
        count += 1
    source.free()
    if count != 1:
        _fail("Expected one exact CPS mask mesh")
        container.free()
        return null
    return container


func equip(entry: Dictionary) -> bool:
    last_error = ""
    if not is_instance_valid(_host) or not is_instance_valid(_skeleton):
        return _fail("Accessory host is unavailable")
    for key in ["id", "host_skeleton", "bone", "scene", "mask_scene", "back_bone"]:
        if not entry.get(key) is String:
            return _fail("Incomplete accessory catalog entry")
    if entry.host_skeleton.replace("\\", "/").get_file().to_lower() != _host_name:
        return _fail("Accessory requires a different original host skeleton")
    var slot := int(entry.get("slot", -1))
    var mask_slot := int(entry.get("mask_slot", -1))
    if slot < 0 or slot >= 26 or mask_slot < -1 or mask_slot >= 26:
        return _fail("Invalid original piece slot")
    if not _valid_affine(entry.get("bone_transform")) or not _valid_affine(entry.get("peace_transform")):
        return _fail("Invalid source affine transform")
    if not is_finite(float(entry.get("scale", 0.0))) or float(entry.get("scale", 0.0)) <= 0.0:
        return _fail("Invalid accessory rig scale")
    if _skeleton.find_bone(entry.bone) < 0 or (slot in [4, 5] and _skeleton.find_bone(entry.back_bone) < 0):
        return _fail("Accessory bone is absent on host")
    if not _valid_reference(entry):
        return _fail("Legacy reference does not match this host bind pose")
    var packed := _scene(entry.scene)
    if packed == null:
        return false
    var model := packed.instantiate() as Node3D
    if model == null:
        return _fail("Accessory scene has no spatial root")
    var player := model.get_node_or_null("AnimationPlayer") as AnimationPlayer
    if player == null or model.get_node_or_null("Skeleton3D") == null:
        model.free()
        return _fail("Accessory scene has no native animated rig")
    var mask: Node3D
    if not entry.mask_scene.is_empty():
        var mask_packed := _scene(entry.mask_scene)
        if mask_packed == null or mask_slot < 0:
            model.free()
            return _fail("Mask scene or original piece slot is unavailable")
        mask = _prepare_mask(mask_packed)
        if mask == null:
            model.free()
            return false
    # Validate every resource and joint before replacing currently visible gear.
    unequip(slot)
    if slot == 4:
        unequip(5)
    add_child(model)
    if mask != null:
        add_child(mask)
        for mesh in mask.get_children():
            mesh.skeleton = mesh.get_path_to(_skeleton)
            mesh.set_meta("slot", mask_slot)
            mesh.set_meta("accessory_mask", entry.id)
    var driver := Driver.new(player)
    var id := String(entry.id)
    driver.cue.connect(func(kind: String, data: Dictionary) -> void: cue.emit(id, kind, data))
    _sequence += 1
    var item := {"entry": entry.duplicate(true), "model": model, "mask": mask,
                 "driver": driver, "order": _sequence}
    _equipped[slot] = item
    _play(item, 0, 0)
    _apply_visibility()
    advance(0.0)
    return true


func unequip(slot: int) -> void:
    if _equipped.has(slot):
        var item: Dictionary = _equipped[slot]
        item.model.free()
        if is_instance_valid(item.mask):
            item.mask.free()
        _equipped.erase(slot)
    _apply_visibility()


func clear() -> void:
    for slot in _equipped.keys():
        unequip(int(slot))


func entries() -> Array:
    var result := []
    for item in _equipped.values():
        result.append(item.entry.duplicate(true))
    return result


func base_style(slot: int) -> String:
    for node in _base_visibility:
        if is_instance_valid(node) and _base_visibility[node] and int(node.get_meta("slot")) == slot:
            return String(node.get_meta("style", ""))
    return ""


func refresh_base_visibility(slots: Array) -> void:
    # Call after changing base clothes. Keep the new selection even if an ABL
    # currently hides that slot, so removing the ABL restores the selected set.
    for node in _base_visibility:
        if is_instance_valid(node) and int(node.get_meta("slot")) in slots:
            _base_visibility[node] = node.visible
    _apply_visibility()


func _apply_visibility() -> void:
    var hidden := {}
    var mask_owners := {}
    for item in _equipped.values():
        hidden[int(item.entry.slot)] = true
        if int(item.entry.slot) == 4:
            hidden[5] = true
        if is_instance_valid(item.mask):
            var slot := int(item.entry.mask_slot)
            hidden[slot] = true
            if not mask_owners.has(slot) or item.order > mask_owners[slot].order:
                mask_owners[slot] = item
    for node in _base_visibility:
        if is_instance_valid(node):
            node.visible = _base_visibility[node] and not hidden.has(int(node.get_meta("slot")))
    for item in _equipped.values():
        if is_instance_valid(item.mask):
            item.mask.visible = mask_owners[int(item.entry.mask_slot)].order == item.order


func _play(item: Dictionary, main_type: int, sub_type: int) -> bool:
    var choices: Array = item.entry.get("animations", [])
    var selected := ""
    for wanted in [main_type, 0]:
        for clip in choices:
            if int(clip.main_type) == wanted and int(clip.sub_type) == sub_type:
                selected = String(clip.name)
                break
        if not selected.is_empty():
            break
    if selected.is_empty() and not choices.is_empty():
        selected = String(choices[0].name)
    if selected.is_empty():
        return false
    return item.driver.play(selected, 0.0)


func select_animation(main_type: int, sub_type := 0) -> void:
    # These are ABF IDs (0 stay, 1 attack, 2 free), not character animation IDs.
    for item in _equipped.values():
        _play(item, main_type, sub_type)


func set_attack_mode(value: bool) -> void:
    _attack_mode = value
    advance(0.0)


func advance(delta: float) -> void:
    if not is_instance_valid(_skeleton) or not is_finite(delta) or delta < 0.0:
        return
    _skeleton.force_update_all_bone_transforms()
    var rig_transform := _branch_transform(_skeleton, _host)
    for item in _equipped.values():
        item.driver.advance(delta)
        if not item.driver._running:
            _play(item, 0, 0)
        var entry: Dictionary = item.entry
        var peace := not _attack_mode and int(entry.slot) in [4, 5]
        var bone := _skeleton.find_bone(entry.back_bone if peace else entry.bone)
        var affine: Dictionary = entry.peace_transform if peace else entry.bone_transform
        var local := native_affine(affine) * _reference_transform(entry)
        local.basis = local.basis * Basis.from_scale(Vector3.ONE * float(entry.scale))
        item.model.transform = rig_transform * _skeleton.get_bone_global_pose(bone) * local


func _exit_tree() -> void:
    for node in _base_visibility:
        if is_instance_valid(node):
            node.visible = _base_visibility[node]
