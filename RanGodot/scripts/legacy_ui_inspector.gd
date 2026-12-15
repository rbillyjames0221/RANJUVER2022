extends CanvasLayer
## Read-only preview of original atlas regions and raw CONTROL records.
## F8 toggles the layout inspector. Source geometry is displayed as RAW values:
## original parent alignment, texture state and C++ handler parity are blocked.

const UI_PATH := "res://generated/ui_registry.json"
const MAX_NODES: int = 900
const MAX_COORD: float = 8192.0

var _model: Dictionary = {}
var _overlay: Control
var _picker: OptionButton
var _filter: LineEdit
var _canvas: Control
var _info: Label
var _detail: Label
var _shown: int = 0


func _ready() -> void:
    layer = 40
    _build_panel()
    visible = false


func _unhandled_input(event: InputEvent) -> void:
    if event is InputEventKey and event.pressed and not event.echo:
        if event.keycode == KEY_F8:
            toggle_inspector()
            get_viewport().set_input_as_handled()
        elif event.keycode == KEY_ESCAPE and visible:
            visible = false
            get_viewport().set_input_as_handled()


func toggle_inspector() -> void:
    if visible:
        visible = false
        return
    _load_source()
    visible = true
    if _picker.item_count > 0:
        _draw_current()


func _build_panel() -> void:
    _overlay = Control.new()
    _overlay.name = "ReadOnlyLegacyLayoutInspector"
    _overlay.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
    add_child(_overlay)

    var shade := ColorRect.new()
    shade.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
    shade.color = Color(0.02, 0.045, 0.075, 0.94)
    shade.mouse_filter = Control.MOUSE_FILTER_STOP
    _overlay.add_child(shade)

    var panel := PanelContainer.new()
    panel.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
    panel.offset_left = 16
    panel.offset_top = 16
    panel.offset_right = -16
    panel.offset_bottom = -16
    var frame_style := StyleBoxFlat.new()
    frame_style.bg_color = Color(0.07, 0.105, 0.16)
    frame_style.set_border_width_all(1)
    frame_style.border_color = Color(0.38, 0.46, 0.55)
    frame_style.set_corner_radius_all(10)
    panel.add_theme_stylebox_override("panel", frame_style)
    _overlay.add_child(panel)

    var column := VBoxContainer.new()
    column.add_theme_constant_override("separation", 10)
    panel.add_child(column)
    var top := HBoxContainer.new()
    column.add_child(top)
    var title := Label.new()
    title.text = "LEGACY UI  /  SOURCE RECTANGLES ONLY   •   F8"
    title.size_flags_horizontal = Control.SIZE_EXPAND_FILL
    top.add_child(title)
    var close := Button.new()
    close.text = "Close"
    close.pressed.connect(func(): visible = false)
    top.add_child(close)

    var row := HBoxContainer.new()
    column.add_child(row)
    _picker = OptionButton.new()
    _picker.custom_minimum_size.x = 280
    _picker.item_selected.connect(_on_selected)
    row.add_child(_picker)
    _filter = LineEdit.new()
    _filter.placeholder_text = "Filter legacy CONTROL Id…"
    _filter.size_flags_horizontal = Control.SIZE_EXPAND_FILL
    _filter.text_changed.connect(_on_filter)
    row.add_child(_filter)

    _info = Label.new()
    _info.text = "Original XML records: decoded ≠ rendered UI parity"
    column.add_child(_info)

    var scroll := ScrollContainer.new()
    scroll.size_flags_vertical = Control.SIZE_EXPAND_FILL
    scroll.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_AUTO
    scroll.vertical_scroll_mode = ScrollContainer.SCROLL_MODE_AUTO
    column.add_child(scroll)
    _canvas = Control.new()
    _canvas.custom_minimum_size = Vector2(1700, 1150)
    scroll.add_child(_canvas)

    _detail = Label.new()
    _detail.text = "Select a rectangle to see source ID and atlas metadata (no handler is attached)."
    _detail.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
    column.add_child(_detail)


func _load_source() -> void:
    var content := FileAccess.get_file_as_string(UI_PATH)
    if content.is_empty():
        _info.text = "No original GUI registry. Generate with python -m RanPort.cli ui"
        return
    var result: Variant = JSON.parse_string(content)
    if not result is Dictionary:
        _info.text = "BLOCKED: original GUI registry JSON is invalid"
        return
    _model = result
    _picker.clear()
    for source in _model.get("sources", []):
        if source is Dictionary and source.get("controls", 0) > 0:
            _picker.add_item(str(source.get("file", "")))
    _info.text = "Loaded %d layouts; all positions are RAW original control-local values." % _picker.item_count


func get_layout_count() -> int:
    if _model.is_empty():
        _load_source()
    return _picker.item_count


func preview_layout(source_name: String, filter_text: String = "") -> int:
    if _model.is_empty():
        _load_source()
    for n in range(_picker.item_count):
        if _picker.get_item_text(n).to_lower() == source_name.to_lower():
            _picker.select(n)
            _filter.text = filter_text
            _draw_current()
            return _shown
    return 0


func _on_selected(_index: int) -> void:
    _draw_current()


func _on_filter(_text: String) -> void:
    _draw_current()


func _clear_canvas() -> void:
    for item in _canvas.get_children():
        _canvas.remove_child(item)
        item.queue_free()


func _draw_current() -> void:
    _shown = 0
    _clear_canvas()
    if _picker.selected < 0:
        return
    var filename: String = _picker.get_item_text(_picker.selected)
    var search: String = _filter.text.strip_edges().to_lower()
    var matching := 0
    var blocked_geometry := 0
    for raw in _model.get("controls", []):
        if not raw is Dictionary:
            continue
        var entry: Dictionary = raw
        if str(entry.get("source", "")).to_lower() != filename.to_lower():
            continue
        if not search.is_empty() and not str(entry.get("id", "")).to_lower().contains(search):
            continue
        matching += 1
        if _shown >= MAX_NODES:
            continue
        var rect: Dictionary = entry.get("position", {})
        var x: float = float(rect.get("x", NAN))
        var y: float = float(rect.get("y", NAN))
        var w: float = float(rect.get("w", NAN))
        var h: float = float(rect.get("h", NAN))
        if not is_finite(x) or not is_finite(y) or not is_finite(w) or not is_finite(h):
            blocked_geometry += 1
            continue
        if absf(x) > MAX_COORD or absf(y) > MAX_COORD or w <= 0 or h <= 0 or w > MAX_COORD or h > MAX_COORD:
            blocked_geometry += 1
            continue
        _add_control(entry, Vector2(x, y), Vector2(w, h))
        _shown += 1
    _info.text = "%s • %d matching / %d raw rectangles • %d invalid • max %d drawn • preview only" % [
        filename, matching, _shown, blocked_geometry, MAX_NODES]


func _add_control(record: Dictionary, location: Vector2, dimensions: Vector2) -> void:
    var element := Button.new()
    element.text = str(record.get("id", "")) if dimensions.x > 105.0 and dimensions.y > 22.0 else ""
    element.position = location + Vector2(20.0, 20.0)
    element.size = dimensions
    element.clip_text = true
    element.tooltip_text = "%s\n%s\n%s" % [
        record.get("id", ""), record.get("source", ""), record.get("position", {})]
    var style := StyleBoxFlat.new()
    style.bg_color = Color(0.11, 0.36, 0.51, 0.25)
    style.border_color = Color(0.45, 0.76, 0.91, 0.75)
    style.set_border_width_all(1)
    style.set_corner_radius_all(2)
    var crop := AssetCatalog.atlas(record)
    if crop:
        var image := StyleBoxTexture.new()
        image.texture = crop
        element.text = ""
        element.add_theme_stylebox_override("normal", image)
    else:
        element.add_theme_stylebox_override("normal", style)
    element.pressed.connect(_inspect.bind(record))
    _canvas.add_child(element)


func _inspect(record: Dictionary) -> void:
    var texture: Dictionary = record.get("texture", {})
    var uv: Dictionary = record.get("uv", {})
    _detail.text = "CONTROL: %s • locale=%s • source=%s • texture=%s • uv=%s • no native C++ event bound" % [
        record.get("id", ""), record.get("locale", ""),
        record.get("source", ""), texture.get("name", "(none)"), uv]
