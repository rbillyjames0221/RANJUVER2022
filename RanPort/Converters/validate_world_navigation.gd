extends SceneTree
## Validate real NavigationServer paths and CharacterBody movement on source faces.
## Args: SCENE OUTPUT_JSON, or --collision RCOL NAVIGATION_RES OUTPUT_JSON.
const Importer = preload("import_native_world.gd")
var failures: Array[String] = []
var actor: CharacterBody3D
var moving := false
var direction := Vector3.ZERO
var samples := 0
var maximum_floor_offset := 0.0
var static_floor_hits := 0
var static_floor_misses := 0
var static_floor_miss_samples: Array = []
var native_floor_hits := 0
var maximum_native_floor_offset := 0.0
var native_floor_edge_retries := 0
var native_floor_edge_retry_samples: Array = []

func _initialize() -> void:
	call_deferred("_run")

func check(value: bool, message: String) -> bool:
	if not value:
		failures.append(message)
		push_error(message)
	return value

func _physics_process(delta: float) -> bool:
	if moving and actor:
		actor.velocity.x = direction.x * 3.0
		actor.velocity.z = direction.z * 3.0
		actor.velocity.y = -0.2 if actor.is_on_floor() else actor.velocity.y - 20.0 * delta
		actor.move_and_slide()
	return false

func collision_world(path: String, navigation_path: String) -> Node3D:
	var raw := FileAccess.get_file_as_bytes(path)
	if raw.size()<12 or raw.slice(0,4).get_string_from_ascii()!="RCOL" or raw.decode_u32(4)!=1 or raw.size()!=12+raw.decode_u32(8)*36:
		return null
	var faces := raw.slice(12).to_vector3_array()
	for i in range(0,faces.size(),3):
		var a := faces[i+1]
		faces[i] *= 0.1
		faces[i+1] = faces[i+2]*0.1
		faces[i+2] = a*0.1
	var world := Node3D.new()
	var body := StaticBody3D.new()
	body.name="SourceCollision"
	var collider := CollisionShape3D.new()
	collider.name="TreeFaces"
	var shape := ConcavePolygonShape3D.new()
	shape.backface_collision=true
	shape.set_faces(faces)
	collider.shape=shape
	body.add_child(collider)
	world.add_child(body)
	var region := NavigationRegion3D.new()
	region.name="DerivedNavigation"
	region.navigation_mesh=load(navigation_path) as NavigationMesh
	if not region.navigation_mesh:
		world.free()
		region.free()
		return null
	var report: Dictionary=region.navigation_mesh.get_meta("navigation_report",{})
	if report.get("state")=="IMPORTED_NATIVE":
		if not Importer.add_native_walk_surface(world,region.navigation_mesh,report):
			world.free()
			region.free()
			return null
	world.set_meta("navigation_report",report)
	world.set_meta("source_collision_count",raw.decode_u32(8))
	world.add_child(region)
	return world

func retry_native_edge_ray(world: Node3D, point: Vector3, excluded: Array[RID]) -> Dictionary:
	# A ray exactly on a shared float32 triangle edge can be rejected by both
	# physics triangle half-space tests. Retry only after proving the point is
	# within 0.1 mm of an actual saved edge, moving 0.1 mm into that same cell.
	# This neither changes geometry nor accepts a missing floor across a gap.
	var region:=world.get_node_or_null("DerivedNavigation") as NavigationRegion3D
	if not region:return {}
	var nav:=region.navigation_mesh
	var vertices:=nav.get_vertices()
	for cell in range(nav.get_polygon_count()):
		var polygon:=nav.get_polygon(cell)
		for side in range(polygon.size()):
			var nearest:=Geometry3D.get_closest_point_to_segment(point,vertices[polygon[side]],vertices[polygon[(side+1)%polygon.size()]])
			var edge_distance:=point.distance_to(nearest)
			if edge_distance>0.0001:continue
			var center:=Vector3.ZERO
			for vertex in polygon:center+=vertices[vertex]
			center/=polygon.size()
			var inward:=center-point
			inward.y=0
			if inward.length_squared()<0.00000001:continue
			var probe:=point+inward.normalized()*0.0001
			var query:=PhysicsRayQueryParameters3D.create(probe+Vector3.UP*0.1,probe-Vector3.UP*0.1)
			query.hit_back_faces=true
			query.exclude=excluded
			var hit:=world.get_world_3d().direct_space_state.intersect_ray(query)
			if not hit.is_empty():
				native_floor_edge_retries+=1
				if native_floor_edge_retry_samples.size()<16:
					native_floor_edge_retry_samples.append({"cell":cell,"point":[point.x,point.y,point.z],"probe":[probe.x,probe.y,probe.z],"distance_to_saved_edge":edge_distance})
				return hit
	return {}

func verify_path_floor(world: Node3D, path: PackedVector3Array, label: String) -> void:
	var space := world.get_world_3d().direct_space_state
	var native_body:=world.get_node_or_null("NativeWalkSurface") as StaticBody3D
	var source_body:=world.get_node_or_null("SourceCollision") as StaticBody3D
	for i in range(path.size()-1):
		var steps := maxi(1,ceili(path[i].distance_to(path[i+1])))
		for step in range(steps+1):
			var point := path[i].lerp(path[i+1],float(step)/steps)
			var query := PhysicsRayQueryParameters3D.create(point+Vector3.UP*0.5,point-Vector3.UP*0.75)
			query.hit_back_faces=true
			var excluded: Array[RID]=[]
			if actor:excluded.append(actor.get_rid())
			if native_body:excluded.append(native_body.get_rid())
			query.exclude=excluded
			var hit := space.intersect_ray(query)
			samples+=1
			if hit.is_empty():
				static_floor_misses+=1
				if static_floor_miss_samples.size()<16:static_floor_miss_samples.append([point.x,point.y,point.z])
			else:
				static_floor_hits+=1
				maximum_floor_offset=maxf(maximum_floor_offset,absf(point.y-hit.position.y))
			if native_body:
				var native_query:=PhysicsRayQueryParameters3D.create(point+Vector3.UP*0.1,point-Vector3.UP*0.1)
				native_query.hit_back_faces=true
				excluded.clear()
				if actor:excluded.append(actor.get_rid())
				if source_body:excluded.append(source_body.get_rid())
				native_query.exclude=excluded
				var native_hit:=space.intersect_ray(native_query)
				if native_hit.is_empty():native_hit=retry_native_edge_ray(world,point,excluded)
				if check(not native_hit.is_empty(),label+": no saved native cell floor at %s" % point):
					native_floor_hits+=1
					maximum_native_floor_offset=maxf(maximum_native_floor_offset,absf(point.y-native_hit.position.y))
			else:
				check(not hit.is_empty(),label+": no source floor within the navigation height tolerance at %s" % point)

func exercise_native_floor_gap(map: RID, pair: Dictionary) -> Dictionary:
	# Move the real capsule across the sampled cell edge where WLD0 has no
	# nearby floor. Only the separately preserved original cell plane supports it.
	var a:=Vector3(pair.from[0],pair.from[1],pair.from[2])
	var b:=Vector3(pair.to[0],pair.to[1],pair.to[2])
	direction=Vector3.ZERO
	actor.velocity=Vector3.ZERO
	actor.global_position=a+Vector3.UP
	moving=true
	for frame in range(60):await physics_frame
	check(actor.is_on_floor(),"Capsule did not settle on the original native floor gap")
	var start:=actor.global_position
	var route:=NavigationServer3D.map_get_path(map,start,b,true)
	check(route.size()>=2 and route[-1].distance_to(b)<0.01,"Original floor-gap route is not connected")
	var next:=1
	for frame in range(180):
		while next<route.size() and Vector2(route[next].x-actor.global_position.x,route[next].z-actor.global_position.z).length()<0.12:next+=1
		direction=Vector3.ZERO
		if next<route.size():
			direction=route[next]-actor.global_position
			direction.y=0
			direction=direction.normalized()
		await physics_frame
		if next>=route.size():break
	var miss:=Vector2(actor.global_position.x-b.x,actor.global_position.z-b.z).length()
	var moved:=Vector2(actor.global_position.x-start.x,actor.global_position.z-start.z).length()
	check(actor.is_on_floor() and miss<0.2 and moved>0.5,"Capsule failed to cross the original native floor gap")
	moving=false
	return {"cells":pair.cells,"start":[start.x,start.y,start.z],"end":[actor.global_position.x,actor.global_position.y,actor.global_position.z],"goal_error":miss,"distance_moved":moved,"grounded":actor.is_on_floor()}

func _run() -> void:
	var args := OS.get_cmdline_user_args()
	if args.size() not in [2,4]:
		push_error("Expected SCENE OUTPUT_JSON, or --collision RCOL NAVIGATION_RES OUTPUT_JSON")
		quit(2)
		return
	var world: Node3D
	if args.size()==4 and args[0]=="--collision":
		world=collision_world(args[1],args[2])
	else:
		var packed := load(args[0]) as PackedScene
		if packed:world=packed.instantiate() as Node3D
	if not check(world!=null,"Failed to load converted world/navigation"):
		quit(2)
		return
	var region := world.get_node_or_null("DerivedNavigation") as NavigationRegion3D
	var collider := world.get_node_or_null("SourceCollision/TreeFaces") as CollisionShape3D
	if not check(region!=null and region.navigation_mesh!=null and collider!=null and collider.shape is ConcavePolygonShape3D,"Missing derived navigation or source collider"):
		world.free()
		quit(2)
		return
	var nav := region.navigation_mesh
	var report: Dictionary=world.get_meta("navigation_report",{})
	var map := root.get_world_3d().navigation_map
	NavigationServer3D.map_set_cell_size(map,nav.cell_size)
	NavigationServer3D.map_set_cell_height(map,nav.cell_height)
	NavigationServer3D.map_set_merge_rasterizer_cell_scale(map,0.001)
	NavigationServer3D.map_set_use_edge_connections(map,false)
	root.add_child(world)
	var vertices := nav.get_vertices()
	var spawn := Vector3.ZERO
	var distance := INF
	for index in range(nav.get_polygon_count()):
		var polygon := nav.get_polygon(index)
		var center := Vector3.ZERO
		for vertex in polygon:center+=vertices[vertex]
		center/=polygon.size()
		if center.length_squared()<distance:
			spawn=center
			distance=center.length_squared()
	for frame in range(120):
		await physics_frame
		if NavigationServer3D.map_get_iteration_id(map)>0 and NavigationServer3D.map_get_closest_point_owner(map,spawn).is_valid():break
	check(NavigationServer3D.map_get_closest_point_owner(map,spawn).is_valid(),"Navigation map did not synchronize")
	var seams := 0
	var native_connections := 0
	var gap_pairs: Array=[]
	var pairs: Array=report.get("seam_test_pairs",[]).duplicate()
	pairs.append_array(report.get("connection_test_pairs",[]))
	for pair in pairs:
		var a:=Vector3(pair.from[0],pair.from[1],pair.from[2])
		var b:=Vector3(pair.to[0],pair.to[1],pair.to[2])
		var path:=NavigationServer3D.map_get_path(map,a,b,true)
		var label:="Saved native cell link" if pair.has("cells") else "Tile seam"
		if check(path.size()>=2 and path[-1].distance_to(b)<0.01,label+" path failed for %s" % [pair.get("cells",pair.get("tiles",[]))]):
			var previous_misses:=static_floor_misses
			verify_path_floor(world,path,label)
			if pair.has("cells") and static_floor_misses>previous_misses:gap_pairs.append(pair)
		if pair.has("cells"):native_connections+=1
		else:seams+=1
	actor=CharacterBody3D.new()
	actor.position=spawn+Vector3.UP
	var hitbox:=CollisionShape3D.new()
	var capsule:=CapsuleShape3D.new()
	capsule.radius=0.35
	capsule.height=1.8
	hitbox.shape=capsule
	actor.add_child(hitbox)
	root.add_child(actor)
	moving=true
	for frame in range(60):await physics_frame
	check(actor.is_on_floor(),"Capsule did not settle on source collision")
	var start:=actor.global_position
	var route:=PackedVector3Array()
	var goal:=Vector3.ZERO
	for candidate in [Vector3.FORWARD,Vector3.RIGHT,Vector3.BACK,Vector3.LEFT]:
		goal=NavigationServer3D.map_get_closest_point(map,start+candidate*3.0)
		var path:=NavigationServer3D.map_get_path(map,start,goal,true)
		if path.size()>=2 and Vector2(goal.x-start.x,goal.z-start.z).length()>2.5 and path[-1].distance_to(goal)<0.01:
			route=path
			break
	check(route.size()>=2,"No reachable 3-meter route from the offline spawn")
	verify_path_floor(world,route,"Spawn route")
	var next:=1
	for frame in range(180):
		while next<route.size() and Vector2(route[next].x-actor.global_position.x,route[next].z-actor.global_position.z).length()<0.18:next+=1
		direction=Vector3.ZERO
		if next<route.size():
			direction=route[next]-actor.global_position
			direction.y=0
			direction=direction.normalized()
		await physics_frame
		if next>=route.size():break
	var miss:=Vector2(actor.global_position.x-goal.x,actor.global_position.z-goal.z).length()
	check(miss<0.3 and actor.is_on_floor() and actor.global_position.distance_to(start)>2.0,"Capsule failed to follow the navigation path on original collision")
	moving=false
	var end:=actor.global_position
	var gap_routes: Array=[]
	for pair in gap_pairs.slice(0,4):
		gap_routes.append(await exercise_native_floor_gap(map,pair))
	var evidence:={"state":"PASS" if failures.is_empty() else "FAIL","polygons":nav.get_polygon_count(),"seam_paths":seams,"native_connection_paths":native_connections,"source_floor_samples":samples,
		"maximum_floor_offset":maximum_floor_offset,"source_collision_triangles":(collider.shape as ConcavePolygonShape3D).get_faces().size()/3,
		"static_collision_floor_hits":static_floor_hits,"static_collision_floor_misses":static_floor_misses,"static_collision_floor_miss_samples":static_floor_miss_samples,
		"native_walk_surface_floor_hits":native_floor_hits,"maximum_native_floor_offset":maximum_native_floor_offset,"native_gap_capsule_routes":gap_routes,
		"native_floor_direct_hits":native_floor_hits-native_floor_edge_retries,"native_floor_edge_retries":native_floor_edge_retries,"native_floor_edge_retry_samples":native_floor_edge_retry_samples,
		"capsule_start":[start.x,start.y,start.z],"capsule_end":[end.x,end.y,end.z],"goal_error":miss,
		"failures":failures,"proximity_edge_connections":false,"original_server_navigation_verified":false}
	var output:=FileAccess.open(args[-1],FileAccess.WRITE)
	if output:output.store_string(JSON.stringify(evidence,"\t")+"\n")
	print("NATIVE_WORLD_NAVIGATION_VALIDATION ",JSON.stringify(evidence))
	actor.free()
	world.free()
	if failures.is_empty():print("NATIVE_WORLD_NAVIGATION_PASS source floors, real capsule movement, preserved native links or exact tile seams")
	quit(0 if failures.is_empty() else 1)
