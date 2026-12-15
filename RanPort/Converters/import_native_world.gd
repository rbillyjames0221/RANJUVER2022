extends SceneTree
## Import a generated static geometry GLB into a self-contained native PackedScene.
func _initialize() -> void:
	call_deferred("_run")

func fail(message: String) -> void:
	push_error(message)
	quit(2)

# Geometry, original client navigation and physics use the same preview scale.
# A bounded collision bake is only a fallback when original cells are absent.
const UNIT := 0.1
const NAV_CELL_SIZE := 0.25
const NAV_CELL_HEIGHT := 0.125
const NAV_TILE_SIZE := 128.0
const NAV_BORDER_SIZE := 2.0
const MAX_NAV_TILES := 1024
const MAX_TRIANGLE_ASSIGNMENTS := 2000000
const MAX_NAV_POLYGONS := 1000000
const MAX_SEAM_SPLITS := 1000000
const SEAM_EPSILON := 0.0001
const MAX_NATIVE_NAV_BYTES := 160 * 1024 * 1024
const MAX_NATIVE_NAV_VERTICES := 1000000
const MAX_NATIVE_NAV_CELLS := 500000

static func _native_integer(value: Variant, minimum: int, maximum: int) -> bool:
	return (value is int or value is float) and is_finite(float(value)) and float(value) == floor(float(value)) and value >= minimum and value <= maximum

static func _native_sha256(value: Variant) -> bool:
	if not value is String or value.length() != 64:
		return false
	for character in value:
		if not character in "0123456789abcdef":
			return false
	return true

static func import_native_navigation(data: Dictionary) -> Dictionary:
	# Original NavigationSaveLoad.cpp writes vertices, 188-byte cells and three
	# saved neighbor IDs per cell. world_navigation.py verifies those bytes. This
	# boundary verifies the graph again after float32 coordinate conversion, so
	# JSON edits or quantization cannot create an unrecorded connection.
	var report := {"state": "IMPORTED_NATIVE", "method": "ORIGINAL_WLD_NAVIGATION",
		"cell_size": NAV_CELL_SIZE, "cell_height": NAV_CELL_HEIGHT,
		"merge_rasterizer_cell_scale": 0.001, "derived_from_original_collision": false,
		"original_server_navigation_verified": false, "original_pathfinding_algorithm_ported": false,
		"coordinate_conversion": "[x * 0.1, y * 0.1, -z * 0.1]", "triangle_conversion": "[a, c, b]"}
	if data.get("schema_version") != 1 or data.get("present") != true or data.get("status") != "NATIVE_WORLD_NAVIGATION_DECODED" or data.get("unit_scale") != UNIT:
		return _blocked_navigation(report, "INVALID_NATIVE_NAVIGATION", "Expected a decoded original WLD navigation section.")
	if not _native_sha256(data.get("source_sha256")) or not _native_sha256(data.get("section_sha256")):
		return _blocked_navigation(report, "INVALID_NATIVE_NAVIGATION", "Missing original WLD and section SHA256 evidence.")
	for field in ["vertices", "triangles", "cell_ids", "links"]:
		if not data.get(field) is Array:
			return _blocked_navigation(report, "INVALID_NATIVE_NAVIGATION", "Missing bounded original navigation arrays.")
	var source_vertices: Array = data.vertices
	var triangles: Array = data.triangles
	var identifiers: Array = data.cell_ids
	var links: Array = data.links
	if source_vertices.is_empty() or source_vertices.size() > MAX_NATIVE_NAV_VERTICES or triangles.is_empty() or triangles.size() > MAX_NATIVE_NAV_CELLS or identifiers.size() != triangles.size() or links.size() != triangles.size():
		return _blocked_navigation(report, "INVALID_NATIVE_NAVIGATION", "Original navigation array lengths exceed bounds or disagree.")
	var vertices := PackedVector3Array()
	var vertex_lookup := {}
	var mapping := PackedInt32Array()
	for source_vertex in source_vertices:
		if not source_vertex is Array or source_vertex.size() != 3:
			return _blocked_navigation(report, "INVALID_NATIVE_NAVIGATION", "Malformed original vertex.")
		for component in source_vertex:
			if not (component is int or component is float) or not is_finite(float(component)) or absf(float(component)) > 10000000.0:
				return _blocked_navigation(report, "INVALID_NATIVE_NAVIGATION", "Nonfinite or out-of-bounds original vertex.")
		var vertex := Vector3(source_vertex[0] * UNIT, source_vertex[1] * UNIT, -source_vertex[2] * UNIT)
		if not vertex_lookup.has(vertex):
			vertex_lookup[vertex] = vertices.size()
			vertices.append(vertex)
		mapping.append(vertex_lookup[vertex])
	var polygons: Array[PackedInt32Array] = []
	var edges := {}
	for cell in range(triangles.size()):
		if not _native_integer(identifiers[cell], cell, cell) or not triangles[cell] is Array or triangles[cell].size() != 3 or not links[cell] is Array or links[cell].size() != 3:
			return _blocked_navigation(report, "INVALID_NATIVE_NAVIGATION", "Native cell IDs must equal their array position and have three sides.")
		for index in triangles[cell]:
			if not _native_integer(index, 0, source_vertices.size() - 1):
				return _blocked_navigation(report, "INVALID_NATIVE_NAVIGATION", "Original triangle index is out of range.")
		for neighbor in links[cell]:
			if not _native_integer(neighbor, -1, triangles.size() - 1) or neighbor == cell:
				return _blocked_navigation(report, "INVALID_NATIVE_NAVIGATION", "Original neighbor index is out of range or self-referential.")
		var triangle: Array = triangles[cell]
		var polygon := PackedInt32Array([mapping[int(triangle[0])], mapping[int(triangle[2])], mapping[int(triangle[1])]])
		var normal := (vertices[polygon[1]] - vertices[polygon[0]]).cross(vertices[polygon[2]] - vertices[polygon[0]])
		if not normal.is_finite() or normal.y <= 0.0:
			return _blocked_navigation(report, "INVALID_NATIVE_NAVIGATION", "Original upward triangle became degenerate or changed winding.")
		polygons.append(polygon)
		for side in range(3):
			var a := polygon[side]
			var b := polygon[(side + 1) % 3]
			var key := Vector2i(mini(a, b), maxi(a, b))
			if not edges.has(key):
				edges[key] = []
			edges[key].append(Vector2i(cell, side))
			if edges[key].size() > 2:
				return _blocked_navigation(report, "INVALID_NATIVE_NAVIGATION", "Converted original edge is nonmanifold.")
	var interior := 0
	var boundary := 0
	for owners in edges.values():
		if owners.size() == 2:
			interior += 1
		else:
			boundary += 1
		for owner in owners:
			var expected := -1 if owners.size() == 1 else int(owners[0 if owners[0].x != owner.x else 1].x)
			# Reversed vertex order maps sides AC, CB, BA to native CA, BC, AB.
			if int(links[owner.x][2 - owner.y]) != expected:
				return _blocked_navigation(report, "INVALID_NATIVE_NAVIGATION", "Converted edge does not match every saved native neighbor.")
	var seen := PackedByteArray()
	seen.resize(polygons.size())
	var components := 0
	for cell in range(polygons.size()):
		if seen[cell]:
			continue
		components += 1
		var pending: Array[int] = [cell]
		seen[cell] = 1
		while not pending.is_empty():
			for neighbor in links[pending.pop_back()]:
				if neighbor >= 0 and not seen[int(neighbor)]:
					seen[int(neighbor)] = 1
					pending.append(int(neighbor))
	var topology: Variant = data.get("topology")
	if not topology is Dictionary or topology.get("geometric_edges_match_all_saved_links") != true or topology.get("vertex_count") != source_vertices.size() or topology.get("cell_count") != polygons.size() or topology.get("directed_links") != interior * 2 or topology.get("interior_edges") != interior or topology.get("boundary_edges") != boundary or topology.get("connected_components") != components:
		return _blocked_navigation(report, "INVALID_NATIVE_NAVIGATION", "Source topology summary does not match the converted graph.")
	var test_pairs: Array = []
	var step := maxi(1, ceili(float(interior) / 64.0))
	var edge_ordinal := 0
	for key in edges:
		var owners: Array = edges[key]
		if owners.size() != 2:
			continue
		if edge_ordinal % step == 0 and test_pairs.size() < 64:
			var middle: Vector3 = (vertices[key.x] + vertices[key.y]) * 0.5
			var first := middle.lerp(_polygon_center(vertices, polygons[owners[0].x]), 0.3)
			var second := middle.lerp(_polygon_center(vertices, polygons[owners[1].x]), 0.3)
			test_pairs.append({"from": [first.x, first.y, first.z], "to": [second.x, second.y, second.z], "cells": [owners[0].x, owners[1].x]})
		edge_ordinal += 1
	var nav := _navigation_mesh()
	nav.set_vertices(vertices)
	for polygon in polygons:
		nav.add_polygon(polygon)
	for field in ["source_path", "source_sha256", "source_bytes", "section_sha256", "section_file_offset", "section_end_file_offset", "section_mark_origin", "world_version"]:
		report[field] = data.get(field)
	report["source_topology"] = topology.duplicate(true)
	report["original_cell_and_neighbor_graph_preserved"] = true
	report["source_vertices"] = source_vertices.size()
	report["welded_vertices"] = source_vertices.size() - vertices.size()
	report["vertices"] = vertices.size()
	report["polygons"] = polygons.size()
	report["connection_test_pairs"] = test_pairs
	report["native_link_connections"] = interior
	report["connected_components"] = components
	nav.set_meta("navigation_report", report)
	return {"mesh": nav, "report": report}

static func load_native_navigation(path: String) -> Dictionary:
	var file := FileAccess.open(path, FileAccess.READ)
	if not file or file.get_length() > MAX_NATIVE_NAV_BYTES:
		return _blocked_navigation({}, "INVALID_NATIVE_NAVIGATION", "Native navigation JSON is missing or exceeds the byte budget.")
	var parsed: Variant = JSON.parse_string(file.get_as_text())
	if not parsed is Dictionary:
		return _blocked_navigation({}, "INVALID_NATIVE_NAVIGATION", "Malformed native navigation JSON.")
	return import_native_navigation(parsed)

static func add_native_walk_surface(world: Node3D, nav: NavigationMesh, report: Dictionary) -> bool:
	# GLCharacter/GLCrowClient move via Actor::Update. ResolveMotionOnMesh calls
	# NavigationCell::MapVectorHeightToCell, whose Y comes from the saved cell
	# plane, not the WLD0 render/collision tree. Preserve that original surface
	# as a separately labeled collider for the preview CharacterBody controller.
	# This does not port Actor's path following, correction or server rules.
	if report.get("state") != "IMPORTED_NATIVE" or not report.get("original_cell_and_neighbor_graph_preserved", false) or world.has_node("NativeWalkSurface"):
		return false
	var vertices := nav.get_vertices()
	var faces := PackedVector3Array()
	for index in range(nav.get_polygon_count()):
		var polygon := nav.get_polygon(index)
		if polygon.size() != 3:
			return false
		for vertex_index in polygon:
			faces.append(vertices[vertex_index])
	var body := StaticBody3D.new()
	body.name = "NativeWalkSurface"
	body.set_meta("source", "Original WLD navigation cell planes; Actor::Update / MapVectorHeightToCell")
	body.set_meta("source_sha256", report.get("source_sha256", ""))
	var collider := CollisionShape3D.new()
	collider.name = "CellFaces"
	var shape := ConcavePolygonShape3D.new()
	shape.backface_collision = true
	shape.set_faces(faces)
	collider.shape = shape
	world.add_child(body)
	body.owner = world
	body.add_child(collider)
	collider.owner = world
	var hash := HashingContext.new()
	hash.start(HashingContext.HASH_SHA256)
	hash.update(faces.to_byte_array())
	report["native_walk_surface_triangles"] = nav.get_polygon_count()
	report["native_walk_surface_face_sha256"] = hash.finish().hex_encode()
	report["native_walk_surface_modified_source_collision"] = false
	report["native_walk_surface_expanded_or_removed_cells"] = false
	report["native_walk_surface_controller_parity_verified"] = false
	nav.set_meta("navigation_report", report)
	return true

static func _navigation_mesh(tiled: bool = false) -> NavigationMesh:
	var nav := NavigationMesh.new()
	nav.cell_size = NAV_CELL_SIZE
	nav.cell_height = NAV_CELL_HEIGHT
	nav.agent_height = 1.875
	nav.agent_radius = 0.5
	nav.agent_max_climb = 0.375
	nav.agent_max_slope = 45
	nav.filter_ledge_spans = true
	if tiled:
		nav.filter_walkable_low_height_spans = true
		nav.border_size = NAV_BORDER_SIZE
		nav.edge_max_error = 1.0
		# Recast's own Sample_SoloMesh.cpp documents watershed overlap corner
		# cases and recommends layer partitioning for bounded tile bakes.
		# Keep ordinary detail-height samples rather than flattening terrain.
		nav.sample_partition_type = NavigationMesh.SAMPLE_PARTITION_LAYERS
	return nav

static func _blocked_navigation(report: Dictionary, state: String, reason: String) -> Dictionary:
	report["state"] = state
	report["reason"] = reason
	report["polygons"] = 0
	return {"mesh": _navigation_mesh(), "report": report}

static func _seam_key(a: Vector3, b: Vector3, tile_size: float) -> Vector3i:
	# Only edges lying on a tile boundary are eligible for topology splitting.
	# The third coordinate bounds each candidate search to one tile edge length.
	var xline := roundi(a.x / tile_size)
	if absf(a.x - b.x) <= SEAM_EPSILON and absf(a.x - xline * tile_size) <= SEAM_EPSILON:
		return Vector3i(0, xline, floori((a.z + b.z) * 0.5 / tile_size))
	var zline := roundi(a.z / tile_size)
	if absf(a.z - b.z) <= SEAM_EPSILON and absf(a.z - zline * tile_size) <= SEAM_EPSILON:
		return Vector3i(1, zline, floori((a.x + b.x) * 0.5 / tile_size))
	return Vector3i(-1, 0, 0)

static func _polygon_center(vertices: PackedVector3Array, polygon: PackedInt32Array) -> Vector3:
	var center := Vector3.ZERO
	for index in polygon:
		center += vertices[index]
	return center / polygon.size()

static func _merge_navigation_tiles(tiles: Array, tile_size: float, report: Dictionary) -> Dictionary:
	var vertices := PackedVector3Array()
	var vertex_lookup := {}
	var polygons: Array[PackedInt32Array] = []
	var polygon_tiles: Array[Vector2i] = []
	var welded := 0
	var degenerate_polygons := 0
	var degenerate_samples: Array = []
	for tile in tiles:
		var nav: NavigationMesh = tile["mesh"]
		var mapping := PackedInt32Array()
		for vertex in nav.get_vertices():
			if vertex_lookup.has(vertex):
				mapping.append(vertex_lookup[vertex])
				welded += 1
			else:
				mapping.append(vertices.size())
				vertex_lookup[vertex] = vertices.size()
				vertices.append(vertex)
		for index in range(nav.get_polygon_count()):
			var original := nav.get_polygon(index)
			var polygon := PackedInt32Array()
			for vertex_index in original:
				polygon.append(mapping[vertex_index])
			var area := Vector3.ZERO
			for corner in range(1,polygon.size()-1):
				area += (vertices[polygon[corner]]-vertices[polygon[0]]).cross(vertices[polygon[corner+1]]-vertices[polygon[0]])
			if area == Vector3.ZERO:
				# Recast detail triangulation can emit three collinear vertices on
				# a clipped border. Such a polygon covers exactly zero area; omit
				# it from derived navigation, never from the source collider.
				degenerate_polygons += 1
				if degenerate_samples.size() < 16:
					var points: Array = []
					for point_index in polygon:
						var point: Vector3 = vertices[point_index]
						points.append([point.x,point.y,point.z])
					degenerate_samples.append({"tile":[tile["key"].x,tile["key"].y],"polygon":index,"vertices":points})
				continue
			polygons.append(polygon)
			polygon_tiles.append(tile["key"])
			if polygons.size() > MAX_NAV_POLYGONS:
				return _blocked_navigation(report, "POLYGON_BUDGET_EXCEEDED", "Merged navigation polygon limit exceeded.")
	report["zero_area_detail_polygons_removed"] = degenerate_polygons
	report["zero_area_detail_polygon_samples"] = degenerate_samples
	# Adjacent tile contours can subdivide the same straight edge differently.
	# Split only at an existing exactly collinear 3D vertex; never bridge a gap,
	# flatten a slope, join distinct floors, or expand a walkable polygon.
	var seam_vertices := {}
	for polygon in polygons:
		for i in range(polygon.size()):
			var a := polygon[i]
			var b := polygon[(i + 1) % polygon.size()]
			var key := _seam_key(vertices[a], vertices[b], tile_size)
			if key.x < 0:
				continue
			if not seam_vertices.has(key):
				seam_vertices[key] = {}
			seam_vertices[key][a] = true
			seam_vertices[key][b] = true
	var split_count := 0
	for polygon_index in range(polygons.size()):
		var polygon := polygons[polygon_index]
		var expanded: Array[int] = []
		for i in range(polygon.size()):
			var a := polygon[i]
			var b := polygon[(i + 1) % polygon.size()]
			expanded.append(a)
			var key := _seam_key(vertices[a], vertices[b], tile_size)
			if key.x < 0:
				continue
			var edge := vertices[b] - vertices[a]
			var length_squared := edge.length_squared()
			if length_squared <= SEAM_EPSILON * SEAM_EPSILON:
				continue
			var interior: Array = []
			for candidate in seam_vertices[key]:
				if candidate == a or candidate == b:
					continue
				var point: Vector3 = vertices[candidate]
				var t := (point - vertices[a]).dot(edge) / length_squared
				if t > SEAM_EPSILON and t < 1.0 - SEAM_EPSILON and point.distance_squared_to(vertices[a] + edge * t) <= SEAM_EPSILON * SEAM_EPSILON:
					interior.append([t, int(candidate)])
			interior.sort_custom(func(left: Array, right: Array) -> bool: return left[0] < right[0])
			for point in interior:
				expanded.append(point[1])
				split_count += 1
				if split_count > MAX_SEAM_SPLITS:
					return _blocked_navigation(report, "SEAM_BUDGET_EXCEEDED", "Tile boundary subdivision limit exceeded.")
		polygons[polygon_index] = PackedInt32Array(expanded)
	var edges := {}
	var edge_owners := {}
	var seam_connections := 0
	var test_pairs: Array = []
	var tested_tile_pairs := {}
	for polygon_index in range(polygons.size()):
		var polygon := polygons[polygon_index]
		for i in range(polygon.size()):
			var a := polygon[i]
			var b := polygon[(i + 1) % polygon.size()]
			var edge_key := Vector2i(mini(a, b), maxi(a, b))
			if not edges.has(edge_key):
				edges[edge_key] = polygon_index
				edge_owners[edge_key] = [polygon_index]
				continue
			var other: int = edges[edge_key]
			if other < 0:
				report["nonmanifold_edge"] = {"vertices": [[vertices[a].x,vertices[a].y,vertices[a].z],[vertices[b].x,vertices[b].y,vertices[b].z]],
					"polygons": edge_owners[edge_key] + [polygon_index], "triangle_indices": [polygons[edge_owners[edge_key][0]],polygons[edge_owners[edge_key][1]],polygon],
					"tiles": [polygon_tiles[edge_owners[edge_key][0]],polygon_tiles[edge_owners[edge_key][1]],polygon_tiles[polygon_index]]}
				return _blocked_navigation(report, "NONMANIFOLD_NAVIGATION", "More than two navigation polygons share an edge.")
			edge_owners[edge_key].append(polygon_index)
			edges[edge_key] = -1
			if polygon_tiles[other] == polygon_tiles[polygon_index]:
				continue
			seam_connections += 1
			var tile_pair := "%s/%s" % [polygon_tiles[other], polygon_tiles[polygon_index]]
			if test_pairs.size() < 64 and not tested_tile_pairs.has(tile_pair):
				var middle := (vertices[a] + vertices[b]) * 0.5
				var first := middle.lerp(_polygon_center(vertices, polygons[other]), 0.3)
				var second := middle.lerp(_polygon_center(vertices, polygon), 0.3)
				test_pairs.append({"from": [first.x, first.y, first.z], "to": [second.x, second.y, second.z],
					"tiles": [[polygon_tiles[other].x, polygon_tiles[other].y], [polygon_tiles[polygon_index].x, polygon_tiles[polygon_index].y]]})
				tested_tile_pairs[tile_pair] = true
	var merged := _navigation_mesh(true)
	merged.border_size = 0.0  # Individual tile borders were already removed.
	merged.set_vertices(vertices)
	for polygon in polygons:
		merged.add_polygon(polygon)
	report["welded_vertices"] = welded
	report["seam_edge_splits"] = split_count
	report["seam_connections"] = seam_connections
	report["seam_test_pairs"] = test_pairs
	report["vertices"] = vertices.size()
	report["polygons"] = polygons.size()
	report["state"] = "BAKED" if not polygons.is_empty() else "NO_WALKABLE_POLYGONS"
	return {"mesh": merged, "report": report}

static func _bake_navigation_tiles(faces: PackedVector3Array, report: Dictionary, options: Dictionary) -> Dictionary:
	# Godot: navigation_using_navigationmeshes.html#baking-navigation-mesh-chunks-for-large-worlds
	# NavigationMesh.border_size + filter_baking_aabb + edge_max_error <= 1.
	# Recast uses 13-bit span heights (Recast.h RC_SPAN_MAX_HEIGHT = 8191).
	# Per-tile Y bounds share the absolute cell-height grid, so disconnected high
	# source geometry cannot overflow a globally enormous vertical heightfield.
	var tile_size := float(options.get("tile_size", NAV_TILE_SIZE))
	if not is_finite(tile_size) or tile_size < 16.0 or tile_size > NAV_TILE_SIZE or fmod(tile_size, NAV_CELL_SIZE) != 0.0:
		return _blocked_navigation(report, "INVALID_TILE_SIZE", "Tile size must be a finite cell-aligned value from 16 to 128 meters.")
	var bins := {}
	var assignments := 0
	for index in range(0, faces.size(), 3):
		var low := faces[index].min(faces[index + 1]).min(faces[index + 2])
		var high := faces[index].max(faces[index + 1]).max(faces[index + 2])
		var first_x := floori((low.x - NAV_BORDER_SIZE) / tile_size)
		var last_x := floori((high.x + NAV_BORDER_SIZE) / tile_size)
		var first_z := floori((low.z - NAV_BORDER_SIZE) / tile_size)
		var last_z := floori((high.z + NAV_BORDER_SIZE) / tile_size)
		var additions := (last_x - first_x + 1) * (last_z - first_z + 1)
		if additions > MAX_TRIANGLE_ASSIGNMENTS - assignments:
			return _blocked_navigation(report, "SOURCE_ASSIGNMENT_BUDGET_EXCEEDED", "Triangle-to-tile assignment limit exceeded.")
		for z in range(first_z, last_z + 1):
			for x in range(first_x, last_x + 1):
				var key := Vector2i(x, z)
				if not bins.has(key):
					if bins.size() >= MAX_NAV_TILES:
						return _blocked_navigation(report, "TILE_BUDGET_EXCEEDED", "Nonempty tile limit exceeded.")
					bins[key] = {"indices": [], "minimum_y": low.y, "maximum_y": high.y}
				var bucket: Dictionary = bins[key]
				bucket["indices"].append(index)
				bucket["minimum_y"] = minf(bucket["minimum_y"], low.y)
				bucket["maximum_y"] = maxf(bucket["maximum_y"], high.y)
		assignments += additions
	var keys := bins.keys()
	keys.sort_custom(func(left: Vector2i, right: Vector2i) -> bool: return left.y < right.y or (left.y == right.y and left.x < right.x))
	var tiles: Array = []
	var tile_reports: Array = []
	var peak_triangles := 0
	for key in keys:
		var bucket: Dictionary = bins[key]
		var minimum_y := floorf(bucket["minimum_y"] / NAV_CELL_HEIGHT) * NAV_CELL_HEIGHT - 2.0
		var maximum_y := ceilf(bucket["maximum_y"] / NAV_CELL_HEIGHT) * NAV_CELL_HEIGHT + 4.0
		if maximum_y - minimum_y >= 8190.0 * NAV_CELL_HEIGHT:
			return _blocked_navigation(report, "TILE_HEIGHT_BUDGET_EXCEEDED", "Tile exceeds Recast 13-bit span height; vertical subdivision is required.")
		var input_triangles: int = bucket["indices"].size()
		peak_triangles = maxi(peak_triangles, input_triangles)
		var tile_faces := PackedVector3Array()
		tile_faces.resize(input_triangles * 3)
		for i in range(input_triangles):
			var original: int = bucket["indices"][i]
			for corner in range(3):
				tile_faces[i * 3 + corner] = faces[original + corner]
		var source := NavigationMeshSourceGeometryData3D.new()
		source.add_faces(tile_faces, Transform3D.IDENTITY)
		var nav := _navigation_mesh(true)
		nav.filter_baking_aabb = AABB(Vector3(key.x * tile_size - NAV_BORDER_SIZE, minimum_y, key.y * tile_size - NAV_BORDER_SIZE),
			Vector3(tile_size + NAV_BORDER_SIZE * 2.0, maximum_y - minimum_y, tile_size + NAV_BORDER_SIZE * 2.0))
		NavigationServer3D.bake_from_source_geometry_data(nav, source)
		var dump_dir := String(options.get("tile_dump_dir", ""))
		if not dump_dir.is_empty():
			DirAccess.make_dir_recursive_absolute(dump_dir)
			ResourceSaver.save(nav,dump_dir.path_join("tile_%d_%d.res" % [key.x,key.y]))
		if nav.get_polygon_count() > 0:
			tiles.append({"key": key, "mesh": nav})
		tile_reports.append({"tile": [key.x, key.y], "source_triangles": input_triangles, "polygons": nav.get_polygon_count(),
			"minimum_y": minimum_y, "maximum_y": maximum_y})
		if options.get("progress", false):
			print("NATIVE_WORLD_TILE ", tile_reports.size(), "/", keys.size(), " polygons=", nav.get_polygon_count())
	report["method"] = "BOUNDED_TILES_WELDED_ONE_REGION"
	report["tile_size"] = tile_size
	report["border_size"] = NAV_BORDER_SIZE
	report["detail_sample_distance"] = 6.0
	report["partition_method"] = "LAYERS"
	report["tile_count"] = keys.size()
	report["walkable_tile_count"] = tiles.size()
	report["triangle_assignments"] = assignments
	report["peak_tile_source_triangles"] = peak_triangles
	report["maximum_tile_cell_columns"] = pow((tile_size + NAV_BORDER_SIZE * 2.0) / NAV_CELL_SIZE, 2)
	report["tiles"] = tile_reports
	return _merge_navigation_tiles(tiles, tile_size, report)

static func bake_navigation(faces: PackedVector3Array, options: Dictionary = {}) -> Dictionary:
	var report := {"state": "BAKED", "maximum_untiled_area": 250000.0,
		"cell_size": NAV_CELL_SIZE, "cell_height": NAV_CELL_HEIGHT,
		"merge_rasterizer_cell_scale": 0.001,
		"derived_from_original_collision": true, "original_server_navigation_verified": false}
	if faces.is_empty() or faces.size() % 3 != 0 or faces.size() > 12000000:
		return _blocked_navigation(report, "INVALID_SOURCE_GEOMETRY", "Expected bounded complete triangle faces.")
	for vertex in faces:
		if not vertex.is_finite() or vertex.abs().length() > 1000000.0:
			return _blocked_navigation(report, "INVALID_SOURCE_GEOMETRY", "Source coordinates are nonfinite or exceed the coordinate budget.")
	var source := NavigationMeshSourceGeometryData3D.new()
	source.add_faces(faces, Transform3D.IDENTITY)
	var bounds := source.get_bounds()
	report["source_bounds_size"] = [bounds.size.x, bounds.size.y, bounds.size.z]
	report["source_area"] = bounds.size.x * bounds.size.z
	if options.get("force_tiling", false) or report["source_area"] > 250000.0 or bounds.size.y >= 1000.0:
		source = null
		return _bake_navigation_tiles(faces, report, options)
	var nav := _navigation_mesh()
	NavigationServer3D.bake_from_source_geometry_data(nav, source)
	report["method"] = "SINGLE_REGION"
	report["state"] = "BAKED" if nav.get_polygon_count() > 0 else "NO_WALKABLE_POLYGONS"
	report["polygons"] = nav.get_polygon_count()
	return {"mesh": nav, "report": report}

func _add_collision(world: Node3D, path: String, native_navigation_path: String = "") -> int:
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
	var navigation := load_native_navigation(native_navigation_path) if not native_navigation_path.is_empty() else bake_navigation(faces, {"progress": true, "tile_dump_dir": OS.get_environment("RAN_NAV_TILE_DUMP")})
	var nav: NavigationMesh = navigation["mesh"]
	var navigation_report: Dictionary = navigation["report"]
	navigation_report["source_collision_sha256"] = FileAccess.get_sha256(path)
	if not native_navigation_path.is_empty():
		navigation_report["native_navigation_json_sha256"] = FileAccess.get_sha256(native_navigation_path)
	if nav.get_polygon_count() > 0:
		var region := NavigationRegion3D.new()
		region.name = "DerivedNavigation"
		region.navigation_mesh = nav
		world.add_child(region)
		region.owner = world
		if navigation_report.get("state") == "IMPORTED_NATIVE" and not add_native_walk_surface(world, nav, navigation_report):
			return -2
	world.set_meta("source_collision_count", count)
	world.set_meta("navigation_polygons", nav.get_polygon_count())
	navigation_report["polygons"] = nav.get_polygon_count()
	world.set_meta("navigation_report", navigation_report)
	print("NATIVE_WORLD_NAVIGATION ", JSON.stringify(navigation_report))
	world.set_meta("unit_scale", UNIT)
	if not native_navigation_path.is_empty() and navigation_report["state"] != "IMPORTED_NATIVE":
		return -2
	return count

func _run() -> void:
	var args := OS.get_cmdline_user_args()
	if args.size() not in [2, 3, 4] or not args[1].begins_with("res://generated/") or ".." in args[1]:
		fail("Expected GLB, generated scene path, optional RCOL and original navigation JSON")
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
	if args.size() >= 3:
		count = _add_collision(world, args[2], args[3] if args.size() == 4 else "")
		if count < 0:
			world.free()
			fail("Malformed native navigation" if count == -2 else "Malformed collision")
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
		if args.size() == 4:
			var native_floor := restored.get_node_or_null("NativeWalkSurface/CellFaces") as CollisionShape3D
			if native_floor == null or (native_floor.shape as ConcavePolygonShape3D).get_faces().size() != 3 * polygons:
				restored.free()
				fail("Restored world lost its original native walk surface")
				return
	restored.free()
	if vertices <= 0 or triangles <= 0:
		fail("No static geometry")
		return
	print("NATIVE_WORLD_IMPORT_PASS meshes=",meshes," vertices=",vertices," triangles=",triangles," textured_surfaces=",textured," collision_triangles=",count," nav_polygons=",polygons)
	quit(0)
