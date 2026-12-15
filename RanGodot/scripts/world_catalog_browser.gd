extends VBoxContainer
## Read-only native map/gate metadata with strictly installed offline previews.
const Catalog := preload("res://scripts/world_catalog.gd")
var catalog := Catalog.new()
var field: Node
var hud: CanvasLayer
var selected_native_id := -1
var _search: LineEdit
var _filter: OptionButton
var _maps: ItemList
var _summary: RichTextLabel
var _gates: ItemList
var _gate_info: RichTextLabel
var _status: Label
var _previous: Button
var _next: Button
var _travel: Button
var _offset := 0
var _total := 0


func setup(client: Node, layer: CanvasLayer) -> void:
    field = client
    hud = layer
    custom_minimum_size = Vector2(536, 460)
    add_theme_constant_override("separation", 7)
    var filters := HBoxContainer.new()
    add_child(filters)
    _search = LineEdit.new()
    _search.name = "MapCatalogSearch"
    _search.placeholder_text = "Search original maps, WLD names or IDs"
    _search.size_flags_horizontal = SIZE_EXPAND_FILL
    _search.text_changed.connect(_search_changed)
    filters.add_child(_search)
    _filter = OptionButton.new()
    for label: String in Catalog.FILTERS:
        _filter.add_item(label)
    _filter.item_selected.connect(func(_index: int) -> void: _search_changed(_search.text))
    filters.add_child(_filter)
    add_child(hud._label("● Installed preview     ○ Not installed     × Disabled in original list", 12))
    var columns := HBoxContainer.new()
    columns.size_flags_vertical = SIZE_EXPAND_FILL
    columns.add_theme_constant_override("separation", 12)
    add_child(columns)
    _maps = ItemList.new()
    _maps.name = "OriginalMapList"
    _maps.custom_minimum_size = Vector2(238, 362)
    _maps.size_flags_vertical = SIZE_EXPAND_FILL
    _maps.max_text_lines = 2
    _maps.item_selected.connect(_select_map)
    columns.add_child(_maps)
    var right := VBoxContainer.new()
    right.custom_minimum_size.x = 274
    right.size_flags_horizontal = SIZE_EXPAND_FILL
    columns.add_child(right)
    _summary = RichTextLabel.new()
    _summary.custom_minimum_size = Vector2(274, 116)
    _summary.add_theme_font_size_override("normal_font_size", 13)
    right.add_child(_summary)
    right.add_child(hud._label("Original gates  •  Read-only", 13))
    _gates = ItemList.new()
    _gates.name = "OriginalGateList"
    _gates.custom_minimum_size = Vector2(274, 118)
    _gates.add_theme_font_size_override("font_size", 13)
    _gates.item_selected.connect(_select_gate)
    right.add_child(_gates)
    _gate_info = RichTextLabel.new()
    _gate_info.custom_minimum_size = Vector2(274, 91)
    _gate_info.add_theme_font_size_override("normal_font_size", 12)
    right.add_child(_gate_info)
    var footer := HBoxContainer.new()
    add_child(footer)
    _previous = hud._button("‹")
    _previous.custom_minimum_size = Vector2(32, 32)
    _previous.pressed.connect(_change_page.bind(-1))
    footer.add_child(_previous)
    _status = hud._label("", 12)
    _status.size_flags_horizontal = SIZE_EXPAND_FILL
    _status.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
    footer.add_child(_status)
    _next = hud._button("›")
    _next.custom_minimum_size = Vector2(32, 32)
    _next.pressed.connect(_change_page.bind(1))
    footer.add_child(_next)
    _travel = hud._button("Open offline preview")
    _travel.name = "CatalogTravelButton"
    _travel.custom_minimum_size = Vector2(206, 32)
    _travel.pressed.connect(_open_preview)
    footer.add_child(_travel)
    var hint: Label = hud._label("Native gates and rules are catalog information. They do not trigger a server transition.", 12)
    hint.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
    add_child(hint)
    catalog.load_catalog()
    GameState.stage_changed.connect(_on_stage)
    if field.has_signal("world_loading_changed"):
        field.connect("world_loading_changed", _on_loading)
    _refresh()


func _search_changed(_term: String) -> void:
    _offset = 0
    _refresh()


func _change_page(direction: int) -> void:
    _offset = clampi(_offset + direction * Catalog.PAGE_SIZE, 0, maxi(0, _total - 1))
    _refresh()


func _refresh() -> void:
    var result := catalog.browse(field.maps, _search.text, _filter.selected, _offset)
    _total = int(result.total)
    _maps.clear()
    for row: Dictionary in result.items:
        var status := "Installed preview" if row.preview.installed else "Not installed"
        if not row.used:
            status += "  •  Disabled"
        var marker := "×" if not row.used else ("●" if row.preview.installed else "○")
        var index := _maps.add_item(marker + "  " + str(row.name))
        _maps.set_item_metadata(index, int(row.native_id))
        _maps.set_item_tooltip(index, "%s  /  Native ID %d\n%s" % [row.name, row.native_id, status])
        if not row.used:
            _maps.set_item_custom_fg_color(index, Color("8291a3"))
        elif row.preview.installed:
            _maps.set_item_custom_fg_color(index, Color("ffe0a1"))
    _status.text = "%d–%d of %d maps" % [0 if _total == 0 else _offset + 1, mini(_total, _offset + Catalog.PAGE_SIZE), _total]
    _previous.disabled = _offset == 0
    _next.disabled = _offset + Catalog.PAGE_SIZE >= _total
    if _maps.item_count > 0:
        var selected := 0
        for index in _maps.item_count:
            if int(_maps.get_item_metadata(index)) == selected_native_id:
                selected = index
                break
        _maps.select(selected)
        _select_map(selected)
    else:
        selected_native_id = -1
        _summary.text = "No matching maps." if catalog.count() > 0 else catalog.last_error
        _gates.clear()
        _gate_info.text = ""
        _update_travel()


func _select_map(index: int) -> void:
    if index < 0 or index >= _maps.item_count:
        return
    selected_native_id = int(_maps.get_item_metadata(index))
    var row := catalog.entry(selected_native_id)
    var available := catalog.preview(selected_native_id, field.maps)
    var lines := PackedStringArray(["%s  /  ID %d" % [row.name, selected_native_id],
        available.reason + ("" if row.used else "  •  Disabled in original list"),
        str(row.world_file) if not str(row.world_file).is_empty() else "World reference not decoded",
        ("%d spawn schedules  •  %d gates" % [row.spawn_schedule_count, row.gates.size()]) if row.counts_known else "Spawn and gate counts are not decoded",
        "Original rules: " + catalog.rule_text(selected_native_id)])
    if row.unsupported_spawn_count > 0:
        lines.append("%d schedules have unsupported data." % row.unsupported_spawn_count)
    _summary.text = "\n".join(lines)
    _gates.clear()
    for gate: Dictionary in row.gates:
        var text := "Gate %d  •  " % gate.gate_id
        text += ("→ " + catalog.map_name(gate.target_map_id)) if gate.can_exit else ("Spawn entrance" if gate.can_enter else "Closed")
        var gate_index := _gates.add_item(text)
        _gates.set_item_tooltip(gate_index, catalog.gate_description(selected_native_id, gate_index))
    if _gates.item_count > 0:
        _gates.select(0)
        _select_gate(0)
    else:
        _gate_info.text = "No decoded gates are available for this map."
    _update_travel()


func _select_gate(index: int) -> void:
    _gate_info.text = catalog.gate_description(selected_native_id, index)


func _update_travel() -> void:
    var offline: bool = GameState.stage == GameState.Stage.OFFLINE
    var loading: bool = field.get("world_loading") == true
    _travel.disabled = not catalog.can_preview(selected_native_id, field.maps, offline, loading)
    _travel.text = "Loading…" if loading else "Open offline preview"
    if not offline:
        _travel.tooltip_text = "Available only in offline preview mode"
    elif loading:
        _travel.tooltip_text = "Wait for the current map to finish loading"
    elif selected_native_id < 0:
        _travel.tooltip_text = "Select an original map"
    elif not bool(catalog.entry(selected_native_id).get("used", false)):
        _travel.tooltip_text = "This map is disabled in the original map list"
    else:
        _travel.tooltip_text = catalog.preview(selected_native_id, field.maps).reason


func _open_preview() -> void:
    # Recheck the capability at click time; a snapshot or load can change it.
    _update_travel()
    if _travel.disabled:
        return
    var available := catalog.preview(selected_native_id, field.maps)
    hud._travel(int(available.index))


func _on_loading(_index: int, _progress: float) -> void:
    _update_travel()


func _on_stage(_stage: String) -> void:
    _update_travel()
