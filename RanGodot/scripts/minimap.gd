extends Control
## Visual-only calibration grid. Not a decoded .mmp/wld minimap.
var actor_at: Vector3 = Vector3.ZERO


func set_actor_world_position(world_position: Vector3) -> void:
    actor_at = world_position
    queue_redraw()


func _draw() -> void:
    var box := Rect2(Vector2.ZERO, size)
    draw_rect(box, Color(0.065, 0.13, 0.17), true)
    var center := size / 2.0
    for i in range(1, 5):
        var t := float(i) / 5.0
        draw_line(Vector2(size.x * t, 0), Vector2(size.x * t, size.y),
                  Color(0.24, 0.36, 0.43, 0.32), 1)
        draw_line(Vector2(0, size.y * t), Vector2(size.x, size.y * t),
                  Color(0.24, 0.36, 0.43, 0.32), 1)
    draw_circle(center, 4.0, Color(0.3, 0.5, 0.58))
    var dot := center + Vector2(actor_at.x, actor_at.z) * 2.0
    dot.x = clampf(dot.x, 7, size.x - 7)
    dot.y = clampf(dot.y, 7, size.y - 7)
    draw_circle(dot, 6.0, Color(0.96, 0.97, 0.98))
    draw_arc(dot, 9.0, 0.0, TAU, 24, Color(0.45, 0.8, 1.0), 1.5)
