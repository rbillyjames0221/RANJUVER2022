extends HBoxContainer
## Render the same packed rig, clip and selected CPS slots as the field character.
var field: Node
var _viewport: SubViewport
var _model: Node3D
var _description: Label
var _buttons: Array[Button] = []
var _picker: OptionButton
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
    _model.rotation.y = _turn


func _refresh() -> void:
    var row: Dictionary = field.roster[field.selected]
    _picker.select(field.selected)
    _description.text = "%d / %d profiles     •     %d clips\n%s   × %.2f" % [
        field.selected + 1, field.roster.size(), row.clips.size(),
        String(row.source).get_basename().to_upper(), row.scale]
    if _source != row.source:
        if _model:
            _model.queue_free()
        _model = (load("res://generated/" + row.scene) as PackedScene).instantiate()
        _viewport.add_child(_model)
        _model.scale = Vector3.ONE * 0.1 * float(row.scale)
        _model.rotation.y = _turn
        var player := _model.get_node("AnimationPlayer") as AnimationPlayer
        var idle: StringName = field._playback.find_clip("_stay")
        player.animation_finished.connect(func(clip: StringName) -> void: player.play(clip))
        player.play(idle)
        _source = row.source
    for mesh in _model.get_children():
        if mesh is MeshInstance3D:
            mesh.visible = mesh.get_meta("style") == field.garment(mesh.get_meta("slot"))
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
