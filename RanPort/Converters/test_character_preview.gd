extends SceneTree
## Verify saved scene skin binding and CPU-predicted weighted vertex motion.
## This is not a GPU screenshot or visual comparison to the original engine.

func _initialize() -> void:
	call_deferred("_check")

func fail(message: String) -> void:
	push_error("CHARACTER_PREVIEW_BLOCKED: " + message)
	quit(2)

func vertices_at(meshes: Array[MeshInstance3D], skeleton: Skeleton3D) -> Array[Vector3]:
	var positions: Array[Vector3] = []
	for mesh in meshes:
		var skin := mesh.skin
		var transforms: Array[Transform3D] = []
		for bind in range(skin.get_bind_count()):
			var bone := skeleton.find_bone(String(skin.get_bind_name(bind)))
			if bone < 0 or bone != skin.get_bind_bone(bind):
				return []
			transforms.append(skeleton.get_bone_global_pose(bone) * skin.get_bind_pose(bind))
		for surf in range(mesh.mesh.get_surface_count()):
			var arrays := mesh.mesh.surface_get_arrays(surf)
			var vertices: PackedVector3Array = arrays[Mesh.ARRAY_VERTEX]
			var joints: PackedInt32Array = arrays[Mesh.ARRAY_BONES]
			var weights: PackedFloat32Array = arrays[Mesh.ARRAY_WEIGHTS]
			if vertices.is_empty() or joints.size() != weights.size() or joints.size() % vertices.size() != 0:
				return []
			var width := joints.size() / vertices.size()
			if width != 4 and width != 8:
				return []
			for v in range(vertices.size()):
				var result := Vector3.ZERO
				var total := 0.0
				for j in range(width):
					var offset := v * width + j
					var weight := weights[offset]
					if weight <= 0.0:
						continue
					var bind := joints[offset]
					if bind < 0 or bind >= transforms.size():
						return []
					result += (transforms[bind] * vertices[v]) * weight
					total += weight
				if absf(total - 1.0) > 0.02 or not result.is_finite():
					return []
				positions.append(result)
	return positions

func _check() -> void:
	var args := OS.get_cmdline_user_args()
	if args.size() != 1:
		fail("Expected assembled scene")
		return
	var packed := load(args[0]) as PackedScene
	if packed == null:
		fail("Cannot reload scene")
		return
	var preview := packed.instantiate()
	root.add_child(preview)
	var skeleton := preview.get_node_or_null("Skeleton3D") as Skeleton3D
	var player := preview.get_node_or_null("AnimationPlayer") as AnimationPlayer
	if skeleton == null or player == null:
		fail("Missing rig/player")
		return
	var meshes: Array[MeshInstance3D] = []
	for node in preview.find_children("*", "MeshInstance3D", true, false):
		var mesh := node as MeshInstance3D
		if mesh.skin != null:
			if mesh.get_node_or_null(mesh.skeleton) != skeleton:
				fail("Saved mesh skeleton path does not resolve")
				return
			meshes.append(mesh)
	if meshes.is_empty():
		fail("No skinned geometry")
		return
	var maximum := 0.0
	var vertex_count := 0
	for name in player.get_animation_list():
		var clip := player.get_animation(name)
		player.play(name)
		player.seek(0.0, true)
		skeleton.force_update_all_bone_transforms()
		var initial := vertices_at(meshes, skeleton)
		if initial.is_empty():
			fail("Invalid weighted vertex arrays")
			return
		vertex_count = initial.size()
		for fraction in [0.25, 0.5, 0.75]:
			player.seek(clip.length * float(fraction), true)
			skeleton.force_update_all_bone_transforms()
			var moved := vertices_at(meshes, skeleton)
			if moved.size() != initial.size():
				fail("Weighted vertex count mismatch")
				return
			for i in range(moved.size()):
				maximum = maxf(maximum, moved[i].distance_to(initial[i]))
		player.stop()
	if maximum <= 0.0001:
		fail("No measurable animated weighted vertex displacement")
		return
	print("NATIVE_CHARACTER_WEIGHTED_MOTION_PASS meshes=", meshes.size(), " vertices=", vertex_count, " max_displacement=", maximum)
	preview.free()
	quit(0)
