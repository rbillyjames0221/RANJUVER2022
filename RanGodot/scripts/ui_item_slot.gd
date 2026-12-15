extends Button
## Inventory and wearer drag/drop use stable instances and snapshot revisions.
const Art := preload("res://scripts/ui_art.gd")
var state: RefCounted
var instance_id := ""
var grid_position := Vector2i(-1, -1)
var wear_slot := -1
var locked := false
var _selected := false
signal selected(instance_id: String)
signal rejected(reason: String)


func _ready() -> void:
    expand_icon = true
    icon_alignment = HORIZONTAL_ALIGNMENT_CENTER
    add_theme_constant_override("icon_max_width", 32)
    add_theme_font_size_override("font_size", 11)
    add_theme_color_override("font_color", Color("fff1c9"))
    alignment = HORIZONTAL_ALIGNMENT_RIGHT
    pressed.connect(func() -> void: selected.emit(instance_id))
    gui_input.connect(_input_slot)


func bind(model: RefCounted, row: Dictionary, cell: Vector2i, slot: int = -1) -> void:
    state = model
    instance_id = str(row.get("instance_id", ""))
    grid_position = cell
    wear_slot = slot
    locked = wear_slot < 0 and grid_position.y >= state.unlocked_rows
    var display: Dictionary = state.describe(instance_id)
    icon = Art.item_icon(display)
    text = str(row.count) if int(row.get("count", 1)) > 1 else ""
    if icon == null and not instance_id.is_empty():
        text = str(display.get("name", "?" )).substr(0, 4) + ("\n" + text if not text.is_empty() else "")
    tooltip_text = "Locked inventory row" if locked else Art.item_text(display)
    if wear_slot >= 0:
        tooltip_text = state.SLOT_NAMES.get(wear_slot, "Equipment") + ("\n" + tooltip_text if not row.is_empty() else "")
    disabled = locked
    modulate = Color("657180") if locked else Color.WHITE
    queue_redraw()


func set_selected(value: bool) -> void:
    _selected = value
    queue_redraw()


func _draw() -> void:
    if _selected:
        draw_rect(Rect2(Vector2.ONE, size - Vector2.ONE * 2), Color("ffdb88"), false, 2.0)


func _get_drag_data(_at_position: Vector2) -> Variant:
    if instance_id.is_empty() or locked:
        return null
    var preview := Label.new()
    preview.text = str(state.describe(instance_id).get("name", "Item"))
    preview.add_theme_color_override("font_color", Color("ffdf94"))
    set_drag_preview(preview)
    return {"ran_item": instance_id, "model": state.get_instance_id(), "revision": state.revision}


func _can_drop_data(_at_position: Vector2, data: Variant) -> bool:
    if not data is Dictionary or data.get("model") != state.get_instance_id() or data.get("revision") != state.revision or not data.get("ran_item") is String:
        return false
    if wear_slot >= 0:
        return state.command_available("equip_item") and state.can_equip(data.ran_item, wear_slot)
    var row: Dictionary = state.item(data.ran_item)
    var action := "unequip_item" if row.has("slot") else "move_item"
    return not locked and state.command_available(action) and state.can_place(data.ran_item, grid_position.x, grid_position.y)


func _drop_data(at_position: Vector2, data: Variant) -> void:
    if not _can_drop_data(at_position, data):
        rejected.emit("The item cannot be placed there.")
        return
    var payload := {"instance_id": data.ran_item}
    var action := "equip_item"
    if wear_slot >= 0:
        payload.slot = wear_slot
    else:
        action = "unequip_item" if state.item(data.ran_item).has("slot") else "move_item"
        payload.x = grid_position.x
        payload.y = grid_position.y
    if not state.request_command(action, payload):
        rejected.emit(state.last_error)


func _input_slot(event: InputEvent) -> void:
    if event is InputEventMouseButton and event.pressed and event.button_index == MOUSE_BUTTON_LEFT and event.double_click and not instance_id.is_empty():
        selected.emit(instance_id)
        var item: Dictionary = state.describe(instance_id)
        if wear_slot < 0 and not item.get("equip_slots", []).is_empty():
            if not state.request_command("equip_item", {"instance_id": instance_id, "slot": int(item.equip_slots[0])}):
                rejected.emit(state.last_error)
        elif wear_slot < 0 and not state.request_command("use_item", {"instance_id": instance_id}):
            rejected.emit(state.last_error)
        accept_event()
