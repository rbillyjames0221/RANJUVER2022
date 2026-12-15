extends SceneTree
## Real Recast bakes, NavigationServer paths and source-collision floor queries.
const Importer = preload("res://import_native_world.gd")
var failures := 0
var queries := 0
var seam_checks := 0
var native_link_checks := 0

func _initialize() -> void:
	call_deferred("_run")

func check(value: bool, message: String) -> bool:
	if not value:
		failures += 1
		push_error(message)
	return value

func rectangle(x0: float, z0: float, x1: float, z1: float, y: float = 0.0) -> PackedVector3Array:
	return PackedVector3Array([Vector3(x0,y,z0), Vector3(x1,y,z0), Vector3(x1,y,z1),
		Vector3(x0,y,z0), Vector3(x1,y,z1), Vector3(x0,y,z1)])

func wall(x0: float, z0: float, x1: float, z1: float, top: float) -> PackedVector3Array:
	# A closed obstacle with a top face: no dummy navigation obstruction.
	var faces := rectangle(x0,z0,x1,z1,top)
	var corners := [Vector3(x0,0,z0), Vector3(x1,0,z0), Vector3(x1,0,z1), Vector3(x0,0,z1)]
	for i in range(4):
		var a: Vector3 = corners[i]
		var b: Vector3 = corners[(i+1)%4]
		faces.append_array(PackedVector3Array([a, a+Vector3.UP*top, b+Vector3.UP*top, a, b+Vector3.UP*top, b]))
	return faces

func map_for(nav: NavigationMesh) -> Dictionary:
	var map := NavigationServer3D.map_create()
	NavigationServer3D.map_set_active(map, true)
	NavigationServer3D.map_set_cell_size(map, nav.cell_size)
	NavigationServer3D.map_set_cell_height(map, nav.cell_height)
	NavigationServer3D.map_set_merge_rasterizer_cell_scale(map, 0.001)
	# Prove actual shared polygon edges, with proximity connections disabled.
	NavigationServer3D.map_set_use_edge_connections(map, false)
	var region := NavigationServer3D.region_create()
	NavigationServer3D.region_set_navigation_layers(region, 1)
	NavigationServer3D.region_set_enabled(region, true)
	NavigationServer3D.region_set_navigation_mesh(region, nav)
	NavigationServer3D.region_set_map(region, map)
	for frame in range(120):
		await physics_frame
		if NavigationServer3D.map_get_iteration_id(map) > 0 and NavigationServer3D.map_get_closest_point_owner(map, nav.get_vertices()[0]).is_valid():
			return {"map": map, "region": region}
	check(false, "NavigationServer did not synchronize the merged tile mesh")
	return {"map": map, "region": region}

func dispose_map(handles: Dictionary) -> void:
	NavigationServer3D.free_rid(handles.region)
	NavigationServer3D.free_rid(handles.map)

func make_collision(faces: PackedVector3Array) -> Node3D:
	var world := Node3D.new()
	var body := StaticBody3D.new()
	body.name = "ExactSourceCollision"
	var collider := CollisionShape3D.new()
	var shape := ConcavePolygonShape3D.new()
	shape.backface_collision = true
	shape.set_faces(faces)
	collider.shape = shape
	body.add_child(collider)
	world.add_child(body)
	root.add_child(world)
	return world

func floor_check(world: Node3D, path: PackedVector3Array, label: String) -> void:
	var space := world.get_world_3d().direct_space_state
	for i in range(path.size()-1):
		var steps := maxi(1, ceili(path[i].distance_to(path[i+1]) / 1.0))
		for step in range(steps+1):
			var point := path[i].lerp(path[i+1], float(step)/steps)
			var query := PhysicsRayQueryParameters3D.create(point+Vector3.UP*0.1, point-Vector3.UP*0.75)
			query.hit_back_faces = true
			var hit := space.intersect_ray(query)
			queries += 1
			check(not hit.is_empty(), label+": navigation path has no supporting source collision")

func full_path(map: RID, start: Vector3, target: Vector3, label: String) -> PackedVector3Array:
	var path := NavigationServer3D.map_get_path(map, start, target, true)
	check(path.size() >= 2 and path[-1].distance_to(target) < 0.35, label+": path did not reach the target across tile seams")
	return path

func verify_seams(map: RID, report: Dictionary, world: Node3D) -> void:
	for pair in report.get("seam_test_pairs", []):
		var a := Vector3(pair.from[0],pair.from[1],pair.from[2])
		var b := Vector3(pair.to[0],pair.to[1],pair.to[2])
		var path := full_path(map, a, b, "shared tile edge")
		seam_checks += 1
		floor_check(world, path, "shared tile edge")

func verify_obstacle_and_diagonal() -> void:
	var faces := rectangle(-48,-48,48,48)
	faces.append_array(wall(-2,-12,2,12,3))
	var result: Dictionary = Importer.bake_navigation(faces, {"force_tiling": true, "tile_size": 32.0})
	if not check(result.report.state == "BAKED" and result.report.seam_connections > 0, "Tiled obstacle fixture did not bake connected seams"):
		return
	var handles := await map_for(result.mesh)
	var collision := make_collision(faces)
	await physics_frame
	await physics_frame
	var path := full_path(handles.map, Vector3(-40,0,-40), Vector3(40,0,40), "diagonal obstacle")
	floor_check(collision,path,"diagonal obstacle")
	for index in range(path.size()-1):
		var steps := maxi(1,ceili(path[index].distance_to(path[index+1])*4.0))
		for step in range(steps+1):
			var point := path[index].lerp(path[index+1],float(step)/steps)
			check(not (absf(point.x) < 2.45 and absf(point.z) < 12.45 and point.y < 1.0), "Path entered obstacle without the baked agent margin")
	verify_seams(handles.map,result.report,collision)
	dispose_map(handles)
	collision.queue_free()
	await physics_frame

func verify_floors_and_clearance() -> void:
	var faces := rectangle(-48,-16,48,16)
	faces.append_array(rectangle(-48,-16,48,16,4.0))
	# A low ceiling spans the central route at y=1.25; the lower path must detour.
	faces.append_array(rectangle(-4,-4,4,4,1.25))
	var result: Dictionary = Importer.bake_navigation(faces, {"force_tiling": true, "tile_size": 32.0})
	if not check(result.report.state == "BAKED", "Stacked floor fixture failed"):
		return
	var handles := await map_for(result.mesh)
	var collision := make_collision(faces)
	await physics_frame
	await physics_frame
	for height in [0.0,4.0]:
		var path := full_path(handles.map,Vector3(-40,height,0),Vector3(40,height,0),"stacked floors")
		for index in range(path.size()-1):
			var steps := maxi(1,ceili(path[index].distance_to(path[index+1])*4.0))
			for step in range(steps+1):
				var point := path[index].lerp(path[index+1],float(step)/steps)
				check(absf(point.y-height) < 0.35, "Tile merge connected distinct floors")
				if height == 0.0:
					check(not (absf(point.x)<4.0 and absf(point.z)<4.0), "Insufficient agent head clearance remained walkable")
		floor_check(collision,path,"stacked floors")
	verify_seams(handles.map,result.report,collision)
	dispose_map(handles)
	collision.queue_free()
	await physics_frame

func verify_disconnected_gap() -> void:
	var faces := rectangle(-48,-16,-1,16)
	faces.append_array(rectangle(1,-16,48,16))
	var result: Dictionary = Importer.bake_navigation(faces, {"force_tiling": true, "tile_size": 32.0})
	if not check(result.report.state == "BAKED", "Disconnected gap fixture failed"):
		return
	var handles := await map_for(result.mesh)
	var path := NavigationServer3D.map_get_path(handles.map,Vector3(-40,0,0),Vector3(40,0,0),true)
	check(path.is_empty() or path[-1].x < 0, "Tile merge bridged a source geometry gap")
	dispose_map(handles)

func verify_sparse_height_range() -> void:
	# The overall Y extent exceeds Recast's 13-bit span range at cell_height .125.
	# Separate local bounds still preserve a shared absolute voxel grid.
	var faces := rectangle(-48,-16,48,16)
	faces.append_array(rectangle(300,5000,380,5040,2000.0))
	var result: Dictionary = Importer.bake_navigation(faces, {"force_tiling": true, "tile_size": 32.0})
	check(result.report.state == "BAKED", "Sparse high geometry was discarded or exceeded a global Y range")
	check(result.report.tile_count < 40, "Empty world areas were rasterized as tiles")
	if result.report.state != "BAKED":
		return
	var handles := await map_for(result.mesh)
	full_path(handles.map,Vector3(310,2000,5020),Vector3(370,2000,5020),"distant high source floor")
	var path := NavigationServer3D.map_get_path(handles.map,Vector3(0,0,0),Vector3(330,2000,5020),true)
	check(path.is_empty() or path[-1].y < 1.0, "Sparse disconnected levels were joined")
	dispose_map(handles)

func verify_boundary_subdivision() -> void:
	# An edge with a T-junction must be split at existing collinear positions.
	# Different heights and nearby coordinates must never license a bridge.
	var left := Importer._navigation_mesh()
	left.set_vertices(PackedVector3Array([Vector3(-16,0.25,0),Vector3(0,0.25,0),Vector3(0,0.25,16),Vector3(-16,0.25,16)]))
	left.add_polygon(PackedInt32Array([0,1,2,3]))
	var right := Importer._navigation_mesh()
	right.set_vertices(PackedVector3Array([Vector3(0,0.25,0),Vector3(16,0.25,0),Vector3(16,0.25,7),Vector3(0,0.25,7),Vector3(16,0.25,16),Vector3(0,0.25,16)]))
	right.add_polygon(PackedInt32Array([0,1,2,3]))
	right.add_polygon(PackedInt32Array([3,2,4,5]))
	# This collinear Recast detail polygon has no navigable surface area.
	right.add_polygon(PackedInt32Array([0,3,5]))
	var result: Dictionary = Importer._merge_navigation_tiles([{"mesh":left,"key":Vector2i(-1,0)}, {"mesh":right,"key":Vector2i(0,0)}],16.0,{})
	if not check(result.report.state == "BAKED" and result.report.seam_edge_splits == 1 and result.report.seam_connections == 2 and result.report.zero_area_detail_polygons_removed == 1,"Asymmetric tile edge subdivision failed"):
		return
	var handles := await map_for(result.mesh)
	for z in [2.0,7.0,13.0]:
		full_path(handles.map,Vector3(-12,0,z),Vector3(12,0,z),"subdivided border")
	dispose_map(handles)

func verify_limits() -> void:
	var nonfinite := rectangle(0,0,4,4)
	nonfinite[0].x = NAN
	check(Importer.bake_navigation(nonfinite).report.state == "INVALID_SOURCE_GEOMETRY", "Nonfinite collision accepted")
	check(Importer.bake_navigation(rectangle(0,0,4,4), {"force_tiling":true,"tile_size":0.0}).report.state == "INVALID_TILE_SIZE", "Invalid tile size accepted")
	check(Importer.bake_navigation(rectangle(-50000,-50000,50000,50000), {"force_tiling":true,"tile_size":16.0}).report.state == "SOURCE_ASSIGNMENT_BUDGET_EXCEEDED", "Huge triangle assignment was not bounded")
	var faces := rectangle(0,0,4,4)
	faces.append_array(rectangle(0,0,4,4,1200))
	check(Importer.bake_navigation(faces, {"force_tiling":true}).report.state == "TILE_HEIGHT_BUDGET_EXCEEDED", "Per-tile span overflow was not bounded")
	var overlapping := Importer._navigation_mesh()
	overlapping.set_vertices(PackedVector3Array([Vector3(0,0,0),Vector3(1,0,0),Vector3(1,0,1),Vector3(0,0,1),Vector3(0,0,-1)]))
	overlapping.add_polygon(PackedInt32Array([0,1,2]))
	overlapping.add_polygon(PackedInt32Array([0,1,3]))
	overlapping.add_polygon(PackedInt32Array([1,0,4]))
	check(Importer._merge_navigation_tiles([{"key":Vector2i.ZERO,"mesh":overlapping}],32.0,{}).report.state == "NONMANIFOLD_NAVIGATION", "Positive-area nonmanifold faces were silently discarded")

func verify_original_navigation(path: String) -> void:
	var original: Dictionary = JSON.parse_string(FileAccess.get_file_as_string(path))
	var result: Dictionary = Importer.import_native_navigation(original)
	if not check(result.report.state == "IMPORTED_NATIVE" and result.mesh.get_polygon_count() == 4205, "Complete original WLD fixture failed to import its saved cells"):
		return
	check(result.report.original_cell_and_neighbor_graph_preserved and result.report.native_link_connections == 4886 and result.report.connected_components == 1, "Native cells lost saved links or gained a disconnected component")
	check(result.report.source_sha256 == original.source_sha256 and result.report.section_sha256 == original.section_sha256, "Native source evidence was lost")
	var handles := await map_for(result.mesh)
	for pair in result.report.connection_test_pairs:
		var a := Vector3(pair.from[0], pair.from[1], pair.from[2])
		var b := Vector3(pair.to[0], pair.to[1], pair.to[2])
		full_path(handles.map, a, b, "original saved neighbor link")
		native_link_checks += 1
	var vertices: PackedVector3Array = result.mesh.get_vertices()
	var start := Importer._polygon_center(vertices, result.mesh.get_polygon(0))
	for index in [1400,2800,4204]:
		var target := Importer._polygon_center(vertices, result.mesh.get_polygon(index))
		full_path(handles.map, start, target, "original multi-cell route")
	dispose_map(handles)
	# Original Actor movement uses native cell planes. Preserve that distinct
	# walk surface without modifying or filling the independent WLD0 collider.
	var source_faces := rectangle(-1,-1,1,1,-50)
	var world := make_collision(source_faces)
	var original_shape := (world.get_child(0).get_child(0) as CollisionShape3D).shape as ConcavePolygonShape3D
	var before := original_shape.get_faces().to_byte_array()
	check(Importer.add_native_walk_surface(world,result.mesh,result.report),"Original native walk surface was not installed")
	var native_shape := (world.get_node("NativeWalkSurface/CellFaces") as CollisionShape3D).shape as ConcavePolygonShape3D
	var expected_faces := PackedVector3Array()
	for index in range(result.mesh.get_polygon_count()):
		for corner in result.mesh.get_polygon(index):expected_faces.append(vertices[corner])
	check(native_shape.get_faces() == expected_faces,"Native floor added, omitted or moved original cell triangles")
	check(original_shape.get_faces().to_byte_array() == before,"Adding native floor changed original WLD0 collision")
	check(not Importer.add_native_walk_surface(world,result.mesh,result.report),"Duplicate native floor was installed")
	await physics_frame
	await physics_frame
	var query := PhysicsRayQueryParameters3D.create(start+Vector3.UP*0.1,start-Vector3.UP*0.1)
	query.hit_back_faces=true
	var hit:=world.get_world_3d().direct_space_state.intersect_ray(query)
	check(not hit.is_empty() and hit.collider.name == "NativeWalkSurface" and absf(hit.position.y-start.y)<0.001,"Saved native cell plane did not support the source-floor ray")
	world.queue_free()
	await physics_frame
	# Changed in-range topology must fail at the Godot import boundary too.
	var changed := original.duplicate(true)
	for cell in range(changed.links.size()):
		var mutated := false
		for side in range(3):
			if changed.links[cell][side] >= 0:
				changed.links[cell][side] = -1
				mutated = true
				break
		if mutated:break
	check(Importer.import_native_navigation(changed).report.state == "INVALID_NATIVE_NAVIGATION", "Removed saved neighbor silently became a geometrical connection")
	changed = original.duplicate(true)
	changed.cell_ids[0] = 1
	check(Importer.import_native_navigation(changed).report.state == "INVALID_NATIVE_NAVIGATION", "Reordered native IDs accepted")
	changed = original.duplicate(true)
	changed.triangles[0][0] = 0.5
	check(Importer.import_native_navigation(changed).report.state == "INVALID_NATIVE_NAVIGATION", "Fractional triangle index accepted")
	changed = original.duplicate(true)
	changed.vertices[0][0] = NAN
	check(Importer.import_native_navigation(changed).report.state == "INVALID_NATIVE_NAVIGATION", "Nonfinite native coordinate accepted")
	changed = original.duplicate(true)
	changed.topology.connected_components = 2
	check(Importer.import_native_navigation(changed).report.state == "INVALID_NATIVE_NAVIGATION", "Falsified native topology summary accepted")
	changed = original.duplicate(true)
	changed.section_sha256 = "not source evidence"
	check(Importer.import_native_navigation(changed).report.state == "INVALID_NATIVE_NAVIGATION", "Missing original section evidence accepted")

func _run() -> void:
	await verify_obstacle_and_diagonal()
	await verify_floors_and_clearance()
	await verify_disconnected_gap()
	await verify_sparse_height_range()
	await verify_boundary_subdivision()
	verify_limits()
	var args := OS.get_cmdline_user_args()
	if check(args.size() == 1, "Expected decoded original navigation fixture"):
		await verify_original_navigation(args[0])
	if failures == 0:
		print("WORLD_NAVIGATION_PASS original saved links=",native_link_checks,"; real Recast tiles; welded seams=",seam_checks,"; source-floor samples=",queries,"; obstacle/headroom; distinct floors/gaps; sparse heights; budgets")
	quit(1 if failures else 0)
