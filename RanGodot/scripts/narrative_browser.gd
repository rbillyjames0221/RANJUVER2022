extends VBoxContainer
## Original quest and NPC definitions, deliberately separate from active quests.
const Catalog := preload("res://scripts/narrative_catalog.gd")
const Text := preload("res://scripts/narrative_text.gd")
const Art := preload("res://scripts/ui_art.gd")
var catalog: RefCounted
var hud: CanvasLayer
var selected_index := -1
var kind := Catalog.QUESTS
var _document := {}
var _picker: OptionButton
var _search: LineEdit
var _columns: GridContainer
var _list: ItemList
var _detail_box: VBoxContainer
var _heading: RichTextLabel
var _steps: OptionButton
var _detail: RichTextLabel
var _open: Button
var _status: Label
var _previous: Button
var _next: Button
var _offset := 0
var _total := 0
var _width := -1.0
var _height := -1.0


func setup(model: RefCounted, layer: CanvasLayer) -> void:
    catalog = model
    hud = layer
    size_flags_horizontal = SIZE_EXPAND_FILL
    size_flags_vertical = SIZE_EXPAND_FILL
    add_theme_constant_override("separation", 8)
    var filters := HBoxContainer.new()
    add_child(filters)
    _picker = OptionButton.new()
    _picker.name = "NarrativeKind"
    _picker.add_item("Original quests")
    _picker.add_item("NPC dialogues")
    _picker.item_selected.connect(_select_kind)
    filters.add_child(_picker)
    _search = LineEdit.new()
    _search.name = "NarrativeSearch"
    _search.placeholder_text = "Search text, file or native ID"
    _search.max_length = 256
    _search.size_flags_horizontal = SIZE_EXPAND_FILL
    _search.text_changed.connect(_search_changed)
    filters.add_child(_search)
    var notice := _rich(34, 12)
    notice.text = "Original content preview • This is a source catalog. Active quests, eligibility and rewards require server integration."
    add_child(notice)
    _columns = GridContainer.new()
    _columns.columns = 2
    _columns.add_theme_constant_override("h_separation", 12)
    _columns.add_theme_constant_override("v_separation", 8)
    _columns.size_flags_vertical = SIZE_EXPAND_FILL
    add_child(_columns)
    _list = ItemList.new()
    _list.name = "OriginalNarrativeList"
    _list.max_text_lines = 2
    _list.size_flags_horizontal = SIZE_EXPAND_FILL
    _list.size_flags_vertical = SIZE_EXPAND_FILL
    _list.add_theme_font_size_override("font_size", 13)
    _list.item_selected.connect(_select_row)
    _columns.add_child(_list)
    _detail_box = VBoxContainer.new()
    _detail_box.size_flags_horizontal = SIZE_EXPAND_FILL
    _detail_box.size_flags_vertical = SIZE_EXPAND_FILL
    _detail_box.add_theme_constant_override("separation", 8)
    _columns.add_child(_detail_box)
    var heading_panel := PanelContainer.new()
    heading_panel.add_theme_stylebox_override("panel", Art.style("QUEST_MAIN_ITEM_TITLE_BACK_L"))
    _detail_box.add_child(heading_panel)
    _heading = _rich(42, 15)
    _heading.name = "NarrativeHeading"
    heading_panel.add_child(_heading)
    _steps = OptionButton.new()
    _steps.name = "OriginalQuestSteps"
    _steps.fit_to_longest_item = false
    _steps.size_flags_horizontal = SIZE_EXPAND_FILL
    _steps.item_selected.connect(_select_step)
    _detail_box.add_child(_steps)
    _detail = _rich(230, 14)
    _detail.name = "OriginalQuestText"
    _detail.size_flags_vertical = SIZE_EXPAND_FILL
    _detail_box.add_child(_detail)
    _open = hud._button("Open dialogue preview")
    _open.name = "OpenOriginalDialogue"
    _open.custom_minimum_size.y = 34
    _open.pressed.connect(_open_dialogue)
    _detail_box.add_child(_open)
    var footer := HBoxContainer.new()
    add_child(footer)
    _previous = hud._button("‹ Previous")
    _previous.pressed.connect(_change_page.bind(-1))
    footer.add_child(_previous)
    _status = hud._label("", 12)
    _status.size_flags_horizontal = SIZE_EXPAND_FILL
    _status.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
    footer.add_child(_status)
    _next = hud._button("Next ›")
    _next.pressed.connect(_change_page.bind(1))
    footer.add_child(_next)
    GameState.stage_changed.connect(_stage_changed)
    catalog.ensure_loaded()
    fit_viewport(Vector2(640, 640))
    _refresh()


func fit_viewport(available: Vector2) -> void:
    var target_width := clampf(available.x - 22, 280, 644)
    var target_height := clampf(available.y - 66, 340, 674)
    if is_equal_approx(_width, target_width) and is_equal_approx(_height, target_height):
        return
    _width = target_width
    _height = target_height
    var narrow := target_width < 510
    _columns.columns = 1 if narrow else 2
    custom_minimum_size = Vector2(target_width, target_height)
    _list.custom_minimum_size = Vector2(0 if narrow else 216, 128 if narrow else maxi(220, int(target_height - 120)))
    _list.size_flags_vertical = SIZE_FILL if narrow else SIZE_EXPAND_FILL
    _list.size_flags_stretch_ratio = 0.8
    _detail_box.custom_minimum_size.x = 0 if narrow else 300
    _detail_box.size_flags_stretch_ratio = 1.2
    _detail.custom_minimum_size.y = maxf(140, target_height - (310 if narrow else 220))


func _rich(height: float, font_size: int) -> RichTextLabel:
    var label := RichTextLabel.new()
    label.bbcode_enabled = false
    label.selection_enabled = true
    label.custom_minimum_size.y = height
    label.size_flags_horizontal = SIZE_EXPAND_FILL
    label.add_theme_font_size_override("normal_font_size", font_size)
    return label


func _select_kind(index: int) -> void:
    kind = Catalog.QUESTS if index == 0 else Catalog.DIALOGUES
    selected_index = -1
    _search_changed(_search.text)


func _search_changed(_term: String) -> void:
    _offset = 0
    _refresh()


func _change_page(direction: int) -> void:
    _offset = clampi(_offset + direction * Catalog.PAGE_SIZE, 0, maxi(0, _total - 1))
    _refresh()


func _refresh() -> void:
    var result: Dictionary = catalog.browse(kind, _search.text, _offset)
    _total = int(result.total)
    _list.clear()
    var selected := 0
    for row: Dictionary in result.items:
        var title := str(row.get("title", String(row.source).get_file())).strip_edges()
        var ids: Array = row.get("native_ids", row.get("npc_ids", []))
        var label := title + ("  ·  #" + Text.ids(ids) if not ids.is_empty() else "  ·  Unregistered")
        var index := _list.add_item(label)
        _list.set_item_metadata(index, int(row.index))
        _list.set_item_tooltip(index, title + "\n" + str(row.source) + "\nNative IDs: " + Text.ids(ids))
        if kind == Catalog.QUESTS and ids.is_empty():
            _list.set_item_custom_fg_color(index, Color("a0adbe"))
        if int(row.index) == selected_index:
            selected = index
    _status.text = "%d–%d / %d" % [0 if _total == 0 else _offset + 1, mini(_total, _offset + Catalog.PAGE_SIZE), _total]
    _previous.disabled = _offset == 0
    _next.disabled = _offset + Catalog.PAGE_SIZE >= _total
    _steps.visible = kind == Catalog.QUESTS
    _open.visible = kind == Catalog.DIALOGUES
    if _list.item_count > 0:
        _list.select(selected)
        _select_row(selected)
    else:
        selected_index = -1
        _document = {}
        _heading.text = "No matching definitions"
        _detail.text = str(catalog.errors.get(kind, "Try another source title, filename or native ID."))
        _steps.clear()
        _update_open()


func _select_row(index: int) -> void:
    if index < 0 or index >= _list.item_count:
        return
    selected_index = int(_list.get_item_metadata(index))
    var row: Dictionary = catalog.entry(kind, selected_index)
    _heading.text = str(row.get("title", String(row.source).get_file())).strip_edges()
    _steps.clear()
    _document = {}
    if kind == Catalog.QUESTS:
        _document = catalog.document(kind, selected_index)
        if _document.is_empty():
            _detail.text = catalog.last_error
        else:
            _steps.add_item("Overview and source rewards")
            for step_index in _document.steps.size():
                _steps.add_item("Step %d  ·  %s" % [step_index + 1, str(_document.steps[step_index].title)])
            _steps.select(0)
            _select_step(0)
    else:
        _detail.text = Text.dialogue_overview(row)
    _detail.scroll_to_line(0)
    _update_open()


func _select_step(index: int) -> void:
    _detail.text = Text.quest_overview(_document) if index == 0 else Text.quest_step(_document, index - 1)
    _detail.scroll_to_line(0)


func inspect_quest(native_id: int) -> bool:
    var index: int = catalog.native_index(Catalog.QUESTS, native_id)
    if index < 0:
        return false
    _picker.select(0)
    kind = Catalog.QUESTS
    selected_index = index
    _search.text = ""
    _offset = (index / Catalog.PAGE_SIZE) * Catalog.PAGE_SIZE
    _refresh()
    return not _document.is_empty()


func _update_open() -> void:
    var row: Dictionary = catalog.entry(kind, selected_index)
    _open.disabled = kind != Catalog.DIALOGUES or row.is_empty() or not bool(row.get("entry_page_present", false)) or GameState.stage != GameState.Stage.OFFLINE
    _open.tooltip_text = "Inspect original pages and choices in offline mode. No source action executes."


func _open_dialogue() -> void:
    _update_open()
    if not _open.disabled:
        hud.open_native_dialogue_definition(selected_index)


func _stage_changed(_stage: String) -> void:
    _update_open()
