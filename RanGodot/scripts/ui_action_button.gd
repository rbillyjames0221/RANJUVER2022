extends Button
## Drag a learned skill or a local animation onto the quick tray.
var drag_payload: Dictionary = {}


func _get_drag_data(_at_position: Vector2) -> Variant:
    if disabled or drag_payload.is_empty():
        return null
    var preview := Label.new()
    preview.text = text
    set_drag_preview(preview)
    return drag_payload.duplicate(true)
