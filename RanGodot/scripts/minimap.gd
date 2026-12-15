extends Control
## Orthographic projection of the same world-space navigation used by the avatar.
signal travel(destination: Vector3)
var actor_at := Vector3.ZERO
var _region: NavigationRegion3D
var _bounds: Rect2
var _polygons: Array[PackedVector2Array] = []
var _scale := 1.0
var _origin := Vector2.ZERO


func configure(region: NavigationRegion3D) -> void:
    _region = region
    _polygons.clear()
    if not region or not region.navigation_mesh:
        return
    var nav := region.navigation_mesh
    var vertices := nav.get_vertices()
    for index in nav.get_polygon_count():
        var polygon := PackedVector2Array()
        for vi in nav.get_polygon(index):
            var p := region.to_global(vertices[vi])
            var flat := Vector2(p.x, p.z)
            if _polygons.is_empty() and polygon.is_empty():
                _bounds = Rect2(flat, Vector2.ZERO)
            _bounds = _bounds.expand(flat)
            polygon.append(flat)
        if polygon.size() >= 3 and not Geometry2D.triangulate_polygon(polygon).is_empty():
            _polygons.append(polygon)
    tooltip_text = "Select a destination on the walkable floor"
    queue_redraw()


func set_actor_world_position(world_position: Vector3) -> void:
    if not actor_at.is_equal_approx(world_position):
        actor_at = world_position
        queue_redraw()


func _project(point: Vector2) -> Vector2:
    return _origin + point * _scale


func _gui_input(event: InputEvent) -> void:
    if not event is InputEventMouseButton or event.button_index != MOUSE_BUTTON_LEFT or not event.pressed:
        return
    if not _region or _polygons.is_empty():
        return
    var point: Vector2 = (event.position - _origin) / _scale
    var map := _region.get_navigation_map()
    if NavigationServer3D.map_get_iteration_id(map) == 0:
        return
    var goal := NavigationServer3D.map_get_closest_point(map, Vector3(point.x, actor_at.y, point.y))
    if Vector2(goal.x, goal.z).distance_to(point) < 2.0:
        travel.emit(goal)
    accept_event()


func _draw() -> void:
    draw_rect(Rect2(Vector2.ZERO, size), Color("10161f"))
    if _polygons.is_empty():
        return
    _scale = maxf(0.01, minf((size.x - 10) / maxf(1, _bounds.size.x), (size.y - 10) / maxf(1, _bounds.size.y)))
    _origin = size * 0.5 - _bounds.get_center() * _scale
    draw_set_transform(_origin, 0.0, Vector2.ONE * _scale)
    for polygon in _polygons:
        draw_colored_polygon(polygon, Color("496475"))
    draw_set_transform(Vector2.ZERO)
    var dot := _project(Vector2(actor_at.x, actor_at.z))
    draw_circle(dot, 6, Color("18242d"))
    draw_circle(dot, 4, Color("ffdf91"))
    draw_arc(dot, 8, 0.0, TAU, 24, Color("ffe8b3"), 1.2)
