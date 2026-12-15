extends Button
var tray: Control
var slot_index := -1


func _get_drag_data(_at_position: Vector2) -> Variant:
    var data: Dictionary = tray.drag_data(slot_index)
    if data.is_empty():
        return null
    var preview := Label.new()
    preview.text = text
    set_drag_preview(preview)
    return data


func _can_drop_data(_at_position: Vector2, data: Variant) -> bool:
    return tray.accepts_binding(data)


func _drop_data(_at_position: Vector2, data: Variant) -> void:
    if _can_drop_data(_at_position, data):
        tray.drop_binding(slot_index, data)
