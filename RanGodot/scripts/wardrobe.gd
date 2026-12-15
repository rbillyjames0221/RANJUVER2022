extends HBoxContainer
## Render the same packed rig, clip and selected CPS slots as the field character.
var field: Node
var _viewport: SubViewport
var _model: Node3D
var _player: AnimationPlayer
var _preview_rig: Node3D
var _description: Label
var _buttons: Array[Button] = []
var _picker: OptionButton
var _accessory_picker: OptionButton
var _accessory_info: Label
var _accessory_wear: Button
var _accessory_clear: Button
var _accessory_options: Array = []
var _turn := 0.0
var _source := ""
const SLOTS := {1: "Top", 2: "Bottom", 6: "Shoes"}
const STYLES := {"vestschoollook": "Vest", "badschoollook": "Street"}


func setup(client: Node, inventory: bool) -> void:
    field = client
    add_theme_constant_override("separation", 18)
    var viewport_box := SubViewportContainer.new()
    viewport_box.custom_minimum_size = Vector2(244, 350)
    viewport_box.stretch = true
    viewport_box.gui_input.connect(_rotate)
    viewport_box.tooltip_text = "Drag horizontally to rotate"
    add_child(viewport_box)
    _viewport = SubViewport.new()
    _viewport.own_world_3d = true
    _viewport.render_target_update_mode = SubViewport.UPDATE_WHEN_PARENT_VISIBLE
    _viewport.transparent_bg = true
    viewport_box.add_child(_viewport)
    var camera := Camera3D.new()
    camera.fov = 42.0
    camera.position = Vector3(0, 1.05, 3.12)
    _viewport.add_child(camera)
    camera.look_at(Vector3(0, 0.92, 0))
    camera.current = true
    var light := DirectionalLight3D.new()
    light.rotation_degrees = Vector3(-35, -20, 0)
    light.light_energy = 1.35
    _viewport.add_child(light)
    var fill := DirectionalLight3D.new()
    fill.rotation_degrees = Vector3(-15, 135, 0)
    fill.light_energy = 0.7
    _viewport.add_child(fill)
    var column := VBoxContainer.new()
    column.custom_minimum_size.x = 216
    column.add_theme_constant_override("separation", 10)
    add_child(column)
    _picker = OptionButton.new()
    for row in field.roster:
        var sex := "Male" if String(row.source).begins_with("o_m") else "Female"
        _picker.add_item("%s  /  %s" % [sex, row.source])
    _picker.item_selected.connect(_select)
    column.add_child(_picker)
    _description = Label.new()
    _description.add_theme_font_size_override("font_size", 13)
    _description.add_theme_color_override("font_color", Color("b8c7d8"))
    column.add_child(_description)
    var grid := GridContainer.new()
    grid.columns = 3
    column.add_child(grid)
    for slot in [1, 2, 6, -1]:
        var title := Label.new()
        title.text = SLOTS.get(slot, "Set")
        title.custom_minimum_size.x = 60
        grid.add_child(title)
        for style in STYLES:
            var option := Button.new()
            option.text = STYLES[style]
            option.toggle_mode = true
            option.custom_minimum_size = Vector2(72, 36)
            option.set_meta("slot", slot)
            option.set_meta("style", style)
            option.pressed.connect(_wear.bind(style, slot))
            grid.add_child(option)
            _buttons.append(option)
    var accessories := VBoxContainer.new()
    accessories.add_theme_constant_override("separation", 4)
    column.add_child(accessories)
    _accessory_picker = OptionButton.new()
    _accessory_picker.name = "AccessorySelector"
    _accessory_picker.custom_minimum_size.x = 216
    _accessory_picker.fit_to_longest_item = false
    _accessory_picker.item_selected.connect(_accessory_selected)
    accessories.add_child(_accessory_picker)
    var accessory_actions := HBoxContainer.new()
    accessories.add_child(accessory_actions)
    _accessory_wear = Button.new()
    _accessory_wear.text = "Try on"
    _accessory_wear.custom_minimum_size = Vector2(104, 30)
    _accessory_wear.pressed.connect(_wear_accessory)
    accessory_actions.add_child(_accessory_wear)
    _accessory_clear = Button.new()
    _accessory_clear.text = "Remove"
    _accessory_clear.custom_minimum_size = Vector2(104, 30)
    _accessory_clear.pressed.connect(_clear_accessory)
    accessory_actions.add_child(_accessory_clear)
    _accessory_info = Label.new()
    _accessory_info.custom_minimum_size.x = 216
    _accessory_info.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
    _accessory_info.add_theme_font_size_override("font_size", 11)
    accessories.add_child(_accessory_info)
    var turn := HBoxContainer.new()
    column.add_child(turn)
    for direction in [-1, 1]:
        var button := Button.new()
        button.text = "↶  Left" if direction < 0 else "Right  ↷"
        button.custom_minimum_size = Vector2(104, 36)
        button.pressed.connect(_spin.bind(direction * PI / 6))
        turn.add_child(button)
    var note := Label.new()
    note.text = "Try-on only   •   No item grants" if inventory else "Drag the model to rotate"
    note.add_theme_font_size_override("font_size", 12)
    column.add_child(note)
    field.appearance_changed.connect(_refresh)
    _refresh()


func _select(index: int) -> void:
    if not field.select_character(index):
        _picker.select(field.selected)


func _wear(style: String, slot: int) -> void:
    if not field.wear(style, slot):
        _refresh()


func _rotate(event: InputEvent) -> void:
    if event is InputEventMouseMotion and event.button_mask & MOUSE_BUTTON_MASK_LEFT:
        _spin(event.relative.x * 0.015)
    elif event is InputEventScreenDrag:
        _spin(event.relative.x * 0.015)


func _spin(amount: float) -> void:
    _turn = wrapf(_turn + amount, -PI, PI)
    if _model:
        _model.rotation.y = _turn


func _refresh() -> void:
    if field.selected < 0 or field.selected >= field.roster.size():
        return
    var row: Dictionary = field.roster[field.selected]
    _picker.select(field.selected)
    _description.text = "%d / %d profiles     •     %d clips\n%s   × %.2f" % [
        field.selected + 1, field.roster.size(), row.clips.size(),
        String(row.source).get_basename().to_upper(), row.scale]
    if is_instance_valid(_preview_rig):
        _preview_rig.call("clear")
        _preview_rig.free()
        _preview_rig = null
    if _source != row.source:
        if _model:
            _model.queue_free()
        _model = (load("res://generated/" + row.scene) as PackedScene).instantiate()
        _viewport.add_child(_model)
        _model.scale = Vector3.ONE * 0.1 * float(row.scale)
        _model.rotation.y = _turn
        _player = _model.get_node("AnimationPlayer") as AnimationPlayer
        _player.callback_mode_process = AnimationMixer.ANIMATION_CALLBACK_MODE_PROCESS_MANUAL
        var idle: StringName = field._playback.find_clip("_stay")
        _player.animation_finished.connect(func(clip: StringName) -> void: _player.play(clip))
        _player.play(idle)
        _player.advance(0)
        _source = row.source
    for mesh in _model.get_children():
        if mesh is MeshInstance3D and mesh.has_meta("style") and mesh.has_meta("slot"):
            mesh.visible = mesh.get_meta("style") == field.garment(mesh.get_meta("slot"))
    if field.has_method("dress_preview"):
        _preview_rig = field.call("dress_preview", _model)
        if _preview_rig:
            _preview_rig.call("advance", 0.0)
    _refresh_accessories()
    for button in _buttons:
        var slot: int = button.get_meta("slot")
        var style: String = button.get_meta("style")
        var active := true
        for s in SLOTS:
            if (slot == -1 or s == slot) and field.garment(s) != style:
                active = false
        button.set_pressed_no_signal(active)
        button.modulate = Color("ffdf94") if active else Color.WHITE
        for piece in row.pieces:
            if piece.slot == slot and piece.style == style:
                button.tooltip_text = piece.source


func _refresh_accessories() -> void:
    var previous := _accessory_picker.selected
    _accessory_options = field.call("accessory_options") if field.has_method("accessory_options") else []
    _accessory_picker.clear()
    _accessory_picker.add_item("Choose an accessory")
    for row: Dictionary in _accessory_options:
        _accessory_picker.add_item(str(row.get("label", row.get("name", row.get("source", "Accessory")))))
    _accessory_picker.select(clampi(previous, 0, _accessory_options.size()))
    _accessory_picker.disabled = _accessory_options.is_empty()
    _accessory_selected(_accessory_picker.selected)


func _accessory_selected(index: int) -> void:
    var valid := index > 0 and index <= _accessory_options.size()
    _accessory_wear.disabled = not valid or not field.has_method("equip_accessory")
    _accessory_clear.disabled = not valid or not field.has_method("unequip_accessory")
    if not valid:
        _accessory_info.text = "No compatible accessories installed." if _accessory_options.is_empty() else "%d original accessories available" % _accessory_options.size()
        return
    var row: Dictionary = _accessory_options[index - 1]
    _accessory_info.text = str(row.get("description", row.get("source", row.get("label", ""))))
    _accessory_picker.tooltip_text = _accessory_info.text


func _wear_accessory() -> void:
    var index := _accessory_picker.selected - 1
    if index < 0 or index >= _accessory_options.size():
        return
    if field.call("equip_accessory", index) != true:
        _accessory_info.text = "This accessory could not be fitted to the selected character."


func _clear_accessory() -> void:
    var index := _accessory_picker.selected - 1
    if index < 0 or index >= _accessory_options.size():
        return
    var slot: int = int(_accessory_options[index].get("slot", _accessory_options[index].get("native_slot", -1)))
    if slot >= 0:
        field.call("unequip_accessory", slot)


func _process(delta: float) -> void:
    if not is_visible_in_tree():
        return
    if _player:
        _player.advance(delta)
    if is_instance_valid(_preview_rig):
        _preview_rig.call("advance", delta)
