extends SceneTree
## Preserve the imported mask's rig and individual skin binds for runtime rebinding.

func _initialize() -> void:
    call_deferred("_pack")

func _pack() -> void:
    var args := OS.get_cmdline_user_args()
    if args.size() != 3 or not args[1].begins_with("res://generated/") or ".." in args[1] or ResourceLoader.exists(args[1]):
        push_error("Invalid new mask destination")
        quit(2)
        return
    var doc := GLTFDocument.new()
    var state := GLTFState.new()
    if doc.append_from_file(args[0], state) != OK:
        push_error("Mask GLB decode failed")
        quit(2)
        return
    var model := doc.generate_scene(state)
    if model == null or model.find_children("*", "MeshInstance3D", true, false).size() != 1:
        push_error("Expected exactly one original mask mesh")
        quit(2)
        return
    root.add_child(model)
    var offsets: Variant = JSON.parse_string(FileAccess.get_file_as_string(args[2]))
    if not offsets is Dictionary:
        push_error("Missing original SkinWeights offset matrices")
        quit(2)
        return
    var mesh := model.find_children("*", "MeshInstance3D", true, false)[0] as MeshInstance3D
    var rig := mesh.get_node_or_null(mesh.skeleton) as Skeleton3D
    if rig == null or mesh.skin == null:
        push_error("Mask has no original skin/rig")
        quit(2)
        return
    var binds := Skin.new()
    for i in range(mesh.skin.get_bind_count()):
        var bone := String(mesh.skin.get_bind_name(i))
        var index := mesh.skin.get_bind_bone(i)
        if bone.is_empty() and index >= 0 and index < rig.get_bone_count():
            bone = String(rig.get_bone_name(index))
        if not offsets.has(bone):
            push_error("Mask import joint missing from original SkinWeights: " + bone)
            quit(2)
            return
        var record: Dictionary = offsets[bone]
        var columns: Array = record.basis_columns
        var basis := Basis(Vector3(columns[0][0], columns[0][1], columns[0][2]), Vector3(columns[1][0], columns[1][1], columns[1][2]), Vector3(columns[2][0], columns[2][1], columns[2][2]))
        var origin := Vector3(record.origin[0], record.origin[1], record.origin[2])
        var native := Transform3D(basis, origin)
        if not native.is_equal_approx(mesh.skin.get_bind_pose(i)):
            push_error("Mask importer changed original SkinWeights offset: " + bone)
            quit(2)
            return
        binds.add_bind(rig.find_bone(bone), native)
        binds.set_bind_name(i, StringName(bone))
    mesh.skin = binds
    model.set_meta("native_skinweights_verified", true)
    var scene := PackedScene.new()
    if scene.pack(model) != OK or ResourceSaver.save(scene, args[1], ResourceSaver.FLAG_BUNDLE_RESOURCES) != OK:
        push_error("Mask packing failed")
        quit(2)
        return
    print("ACCESSORY_MASK_PACKED")
    model.free()
    quit(0)
