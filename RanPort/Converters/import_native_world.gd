extends SceneTree
## Import a generated static geometry GLB into a self-contained native PackedScene.
func _initialize() -> void:
	call_deferred("_run")

func fail(message: String) -> void:
	push_error(message)
	quit(2)

# Geometry and physics use the same preview scale. Bake once during import,
# never during gameplay. These polygons are derived, not original server paths.
const UNIT := 0.1

func _add_collision(world: Node3D, path: String) -> int:
	var raw := FileAccess.get_file_as_bytes(path)
	if raw.size() < 12 or raw.slice(0, 4).get_string_from_ascii() != "RCOL" or raw.decode_u32(4) != 1:
		return -1
	var count := raw.decode_u32(8)
	if count == 0 or count > 4000000 or raw.size() != 12 + count * 36:
		return -1
	var faces := raw.slice(12).to_vector3_array()
	if faces.size() != count * 3:
		return -1
	for i in range(faces.size()):
		if not faces[i].is_finite():
			return -1
		faces[i] *= UNIT
	# Input follows glTF winding, Godot uses clockwise front faces.
	for i in range(0, faces.size(), 3):
		var temp := faces[i + 1]
		faces[i + 1] = faces[i + 2]
		faces[i + 2] = temp
	var body := StaticBody3D.new()
	body.name = "SourceCollision"
	world.add_child(body)
	body.owner = world
	var collider := CollisionShape3D.new()
	collider.name = "TreeFaces"
	var shape := ConcavePolygonShape3D.new()
	shape.backface_collision = true
	shape.set_faces(faces)
	collider.shape = shape
	body.add_child(collider)
	collider.owner = world
	var source := NavigationMeshSourceGeometryData3D.new()
	source.add_faces(faces, Transform3D.IDENTITY)
	var nav := NavigationMesh.new()
	nav.cell_size = 0.25
	nav.cell_height = 0.125
	nav.agent_height = 1.875
	nav.agent_radius = 0.5
	nav.agent_max_climb = 0.375
	nav.agent_max_slope = 45
	nav.filter_ledge_spans = true
	# Avoid allocating oversized voxel fields on large maps. They need tiling.
	var bounds := source.get_bounds()
	if bounds.size.x * bounds.size.z <= 250000.0 and bounds.size.y < 1000.0:
		NavigationServer3D.bake_from_source_geometry_data(nav, source)
	if nav.get_polygon_count() > 0:
		var region := NavigationRegion3D.new()
		region.name = "DerivedNavigation"
		region.navigation_mesh = nav
		world.add_child(region)
		region.owner = world
	world.set_meta("source_collision_count", count)
	world.set_meta("navigation_polygons", nav.get_polygon_count())
	world.set_meta("unit_scale", UNIT)
	return count

func _run() -> void:
	var args := OS.get_cmdline_user_args()
	if args.size() not in [2, 3] or not args[1].begins_with("res://generated/") or ".." in args[1]:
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
	var count := 0
	if args.size() == 3:
		count = _add_collision(world, args[2])
		if count < 0:
			world.free()
			fail("Malformed collision")
			return
		(node as Node3D).scale *= UNIT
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
	var polygons := int(restored.get_meta("navigation_polygons", 0))
	if count > 0:
		var collider := restored.get_node_or_null("SourceCollision/TreeFaces") as CollisionShape3D
		if collider == null or (collider.shape as ConcavePolygonShape3D).get_faces().size() != 3 * count:
			restored.free()
			fail("Restored world lost its collision geometry")
			return
	restored.free()
	if vertices <= 0 or triangles <= 0:
		fail("No static geometry")
		return
	print("NATIVE_WORLD_IMPORT_PASS meshes=",meshes," vertices=",vertices," triangles=",triangles," textured_surfaces=",textured," collision_triangles=",count," nav_polygons=",polygons)
	quit(0)
