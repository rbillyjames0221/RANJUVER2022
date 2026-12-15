extends SceneTree
## Offline assembly of source-derived rig/animation and original GLB skin meshes.
## Rest-space correction preserves each imported bind's rest transform. This
## does NOT prove original render/animation parity, mesh container selection,
## equipment visibility, texture overrides, or animation blending.

func _initialize() -> void:
	call_deferred("_assemble")

func fail(message: String) -> void:
	push_error("CHARACTER_ASSEMBLY_BLOCKED: " + message)
	quit(2)

func _assemble() -> void:
	var args := OS.get_cmdline_user_args()
	if args.size() < 3 or not args[1].begins_with("res://generated/") or ".." in args[1] or not args[1].ends_with(".tscn"):
		fail("Expected native animation scene, new generated scene, original GLB(s)")
		return
	var packed := load(args[0]) as PackedScene
	if packed == null or ResourceLoader.exists(args[1]):
		fail("Invalid native input or existing destination")
		return
	var preview := packed.instantiate() as Node3D
	if preview == null:
		fail("Invalid preview root")
		return
	root.add_child(preview)
	var target := preview.get_node_or_null("Skeleton3D") as Skeleton3D
	var player := preview.get_node_or_null("AnimationPlayer") as AnimationPlayer
	if target == null or player == null:
		fail("Missing native rig or animation player")
		return
	var wardrobe: Array = []
	if args[1] == "res://generated/dressed.tscn":
		var data: Variant = JSON.parse_string(FileAccess.get_file_as_string("res://wardrobe.json"))
		if not data is Array or data.size() != args.size() - 2:
			fail("Missing or inconsistent slot metadata")
			return
		wardrobe = data
	var total_meshes := 0
	var total_binds := 0
	var corrections := 0
	for i in range(2, args.size()):
		var doc := GLTFDocument.new()
		var state := GLTFState.new()
		if doc.append_from_file(args[i], state) != OK:
			fail("GLB decode: " + args[i])
			return
		var source := doc.generate_scene(state)
		if source == null:
			fail("GLB scene generation: " + args[i])
			return
		root.add_child(source)
		var found := 0
		for node in source.find_children("*", "MeshInstance3D", true, false):
			var old := node as MeshInstance3D
			if old.mesh == null or old.skin == null:
				continue
			var old_rig := old.get_node_or_null(old.skeleton) as Skeleton3D
			if old_rig == null:
				fail("Imported mesh has no skeleton: " + str(old.name))
				return
			var binds := Skin.new()
			var count := old.skin.get_bind_count()
			if count <= 0:
				fail("Empty imported skin")
				return
			for bind_index in range(count):
				var bone := String(old.skin.get_bind_name(bind_index))
				var old_index := old.skin.get_bind_bone(bind_index)
				if not bone.is_empty():
					old_index = old_rig.find_bone(bone)
				elif old_index >= 0 and old_index < old_rig.get_bone_count():
					bone = String(old_rig.get_bone_name(old_index))
				var new_index := target.find_bone(bone)
				if old_index < 0 or old_index >= old_rig.get_bone_count() or new_index < 0:
					fail("Unmapped skin joint: " + bone)
					return
				var source_rest := old_rig.global_transform * old_rig.get_bone_global_rest(old_index)
				var target_rest := target.global_transform * target.get_bone_global_rest(new_index)
				var previous := old.skin.get_bind_pose(bind_index)
				if absf(source_rest.basis.determinant()) < 0.000000001 or absf(target_rest.basis.determinant()) < 0.000000001:
					fail("Singular rest transform: " + bone)
					return
				var corrected := target_rest.affine_inverse() * source_rest * previous
				if not (target_rest * corrected).is_equal_approx(source_rest * previous):
					fail("Rest transform equivalence failed: " + bone)
					return
				if not corrected.is_equal_approx(previous):
					corrections += 1
				binds.add_bind(new_index, corrected)
				binds.set_bind_name(bind_index, StringName(bone))
				total_binds += 1
			var mesh := MeshInstance3D.new()
			mesh.name = "Piece_%d_%d" % [i - 2, found]
			if not wardrobe.is_empty():
				var entry: Dictionary = wardrobe[i - 2]
				mesh.set_meta("slot", int(entry.slot))
				mesh.set_meta("style", entry.style)
				mesh.set_meta("cps", entry.source)
				mesh.visible = entry.style == ("vestschoollook" if int(entry.slot) in [1, 2, 6] else "base")
			mesh.mesh = old.mesh
			mesh.skin = binds
			mesh.material_override = old.material_override
			for surface in range(old.mesh.get_surface_count()):
				mesh.set_surface_override_material(surface, old.get_surface_override_material(surface))
			preview.add_child(mesh)
			mesh.owner = preview
			# The native skin matrix already maps mesh-local points into the
			# animated skeleton. Applying the import node again doubles its offset.
			mesh.transform = Transform3D.IDENTITY
			mesh.skeleton = mesh.get_path_to(target)
			mesh.set_meta("source_glb_name", args[i].get_file())
			mesh.set_meta("source_mesh_name", String(old.name))
			total_meshes += 1
			found += 1
		source.free()
		if not wardrobe.is_empty() and found != 1:
			fail("Expected exactly one selected mesh per CPS")
			return
		if found == 0:
			fail("Input contained no skinned meshes: " + args[i])
			return
	preview.set_meta("rest_retargeted_preview", true)
	preview.set_meta("original_parity_verified", false)
	preview.set_meta("skin_bind_count", total_binds)
	preview.set_meta("rest_correction_count", corrections)
	var result := PackedScene.new()
	var status := result.pack(preview)
	if status == OK:
		status = ResourceSaver.save(result, args[1], ResourceSaver.FLAG_BUNDLE_RESOURCES)
	if status != OK:
		fail("PackedScene save failed: " + str(status))
		return
	print("NATIVE_CHARACTER_ASSEMBLY_PASS meshes=", total_meshes, " binds=", total_binds, " corrected=", corrections)
	preview.free()
	quit(0)
