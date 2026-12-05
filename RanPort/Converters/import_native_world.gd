extends SceneTree
## Import a generated static geometry GLB into a self-contained native PackedScene.
func _initialize() -> void:
	call_deferred("_run")

func fail(message: String) -> void:
	push_error(message)
	quit(2)

func _run() -> void:
	var args := OS.get_cmdline_user_args()
	if args.size() != 2 or not args[1].begins_with("res://generated/") or ".." in args[1]:
		fail("Expected GLB and generated scene path")
		return
	var doc := GLTFDocument.new()
	var state := GLTFState.new()
	if doc.append_from_file(args[0],state) != OK:
		fail("GLB import failed")
		return
	var node := doc.generate_scene(state)
	if node == null:
		fail("GLB scene generation failed")
		return
	var world := Node3D.new()
	world.name = "OriginalWorldPreview"
	world.add_child(node)
	node.owner = world
	for child in node.find_children("*","Node",true,false):
		child.owner = world
	world.set_meta("original_parity_verified",false)
	var packed := PackedScene.new()
	if packed.pack(world) != OK or ResourceSaver.save(packed,args[1],ResourceSaver.FLAG_BUNDLE_RESOURCES) != OK:
		fail("World scene save failed")
		return
	world.free()
	var saved := load(args[1]) as PackedScene
	if saved == null:
		fail("World scene reload failed")
		return
	var restored := saved.instantiate()
	var vertices := 0
	var triangles := 0
	var textured := 0
	var meshes := 0
	for child in restored.find_children("*","MeshInstance3D",true,false):
		var mesh := child as MeshInstance3D
		if mesh.mesh == null:
			continue
		meshes += 1
		for s in range(mesh.mesh.get_surface_count()):
			var arr := mesh.mesh.surface_get_arrays(s)
			var v: PackedVector3Array = arr[Mesh.ARRAY_VERTEX]
			vertices += v.size()
			var indices: Variant = arr[Mesh.ARRAY_INDEX]
			triangles += (indices.size() if indices != null else v.size()) / 3
			var material := mesh.mesh.surface_get_material(s) as StandardMaterial3D
			if material != null and material.albedo_texture != null:
				textured += 1
	restored.free()
	if vertices <= 0 or triangles <= 0:
		fail("No static geometry")
		return
	print("NATIVE_WORLD_IMPORT_PASS meshes=",meshes," vertices=",vertices," triangles=",triangles," textured_surfaces=",textured)
	quit(0)
