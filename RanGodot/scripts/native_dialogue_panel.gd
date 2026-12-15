extends VBoxContainer
## Text/choice browsing only: no condition selection, requests or quest effects.
const Catalog := preload("res://scripts/narrative_catalog.gd")
const Text := preload("res://scripts/narrative_text.gd")
const HISTORY_LIMIT := 64
var catalog: RefCounted
var hud: CanvasLayer
var document := {}
var definition_index := -1
var npc_id := -1
var page_id := 1
var case_index := 0
var selected_choice := -1
var history: Array[Dictionary] = []
var _title: RichTextLabel
var _notice: RichTextLabel
var _back: Button
var _entry: Button
var _page_picker: OptionButton
var _case_picker: OptionButton
var _page_text: RichTextLabel
var _choice_list: ItemList
var _metadata: RichTextLabel
var _targets: OptionButton
var _follow: Button
var _quest_links: OptionButton
var _quest_open: Button
var _quest_row: HBoxContainer
var _source_condition: Variant
var _choices: Array = []
var _width := -1.0
var _height := -1.0


func setup(model: RefCounted, layer: CanvasLayer) -> void:
    catalog = model
    hud = layer
    size_flags_horizontal = SIZE_EXPAND_FILL
    size_flags_vertical = SIZE_EXPAND_FILL
    add_theme_constant_override("separation", 8)
    _title = _rich(24, 15)
    _title.scroll_active = false
    _title.name = "NativeDialogueTitle"
    add_child(_title)
    _notice = _rich(40, 12)
    _notice.scroll_active = false
    _notice.text = "Offline text preview • Choices inspect source links only. Conditions and gameplay actions are not executed."
    add_child(_notice)
    var navigation := HBoxContainer.new()
    add_child(navigation)
    _back = hud._button("‹ Back")
    _back.pressed.connect(go_back)
    navigation.add_child(_back)
    _entry = hud._button("Entry 1")
    _entry.pressed.connect(preview_page.bind(1))
    navigation.add_child(_entry)
    _page_picker = OptionButton.new()
    _page_picker.name = "NativeDialoguePages"
    _page_picker.size_flags_horizontal = SIZE_EXPAND_FILL
    _page_picker.item_selected.connect(func(index: int) -> void: preview_page(int(_page_picker.get_item_metadata(index))))
    navigation.add_child(_page_picker)
    _case_picker = OptionButton.new()
    _case_picker.name = "NativeDialogueCases"
    _case_picker.fit_to_longest_item = false
    _case_picker.item_selected.connect(_select_case)
    add_child(_case_picker)
    _page_text = _rich(100, 15)
    _page_text.name = "DIALOGUE_QUESTION_TEXTBOX"
    _page_text.size_flags_vertical = SIZE_EXPAND_FILL
    add_child(_page_text)
    _choice_list = ItemList.new()
    _choice_list.name = "DIALOGUE_ANSWER_TEXTBOX"
    _choice_list.max_text_lines = 2
    _choice_list.fixed_icon_size = Vector2i(12, 12)
    _choice_list.add_theme_font_size_override("font_size", 14)
    _choice_list.size_flags_vertical = SIZE_EXPAND_FILL
    _choice_list.custom_minimum_size.y = 132
    _choice_list.item_selected.connect(inspect_choice)
    add_child(_choice_list)
    _metadata = _rich(104, 12)
    _metadata.name = "NativeDialogueSourceMetadata"
    add_child(_metadata)
    var targets_row := HBoxContainer.new()
    add_child(targets_row)
    _targets = OptionButton.new()
    _targets.name = "NativeDialogueTargets"
    _targets.fit_to_longest_item = false
    _targets.size_flags_horizontal = SIZE_EXPAND_FILL
    _targets.item_selected.connect(func(_index: int) -> void: _update_follow())
    targets_row.add_child(_targets)
    _follow = hud._button("Preview linked page")
    _follow.name = "PreviewNativeDialogueLink"
    _follow.custom_minimum_size.y = 34
    _follow.pressed.connect(preview_selected_target)
    targets_row.add_child(_follow)
    _quest_row = HBoxContainer.new()
    add_child(_quest_row)
    _quest_links = OptionButton.new()
    _quest_links.fit_to_longest_item = false
    _quest_links.size_flags_horizontal = SIZE_EXPAND_FILL
    _quest_row.add_child(_quest_links)
    _quest_open = hud._button("View quest definition")
    _quest_open.pressed.connect(_open_quest)
    _quest_row.add_child(_quest_open)
    fit_viewport(Vector2(640, 640))


func fit_viewport(available: Vector2) -> void:
    var target_width := clampf(available.x - 22, 280, 644)
    var target_height := clampf(available.y - 66, 388, 674)
    if is_equal_approx(_width, target_width) and is_equal_approx(_height, target_height):
        return
    _width = target_width
    _height = target_height
    custom_minimum_size = Vector2(target_width, target_height)
    _notice.custom_minimum_size.y = 40 if target_width < 510 else 24
    _page_text.custom_minimum_size.y = clampf(target_height * 0.19, 65, 122)
    _choice_list.custom_minimum_size.y = clampf(target_height * 0.26, 90, 175)
    _metadata.custom_minimum_size.y = clampf(target_height * 0.18, 70, 118)


func _rich(height: float, font_size: int) -> RichTextLabel:
    var label := RichTextLabel.new()
    label.bbcode_enabled = false
    label.selection_enabled = true
    label.custom_minimum_size.y = height
    label.size_flags_horizontal = SIZE_EXPAND_FILL
    label.add_theme_font_size_override("normal_font_size", font_size)
    return label


func open_document(index: int, data: Dictionary, native_npc: int = -1) -> bool:
    if not _offline() or Catalog.page(data, 1).get("cases", []).is_empty():
        return false
    definition_index = index
    document = data.duplicate(true)
    npc_id = native_npc
    history.clear()
    _title.text = (catalog.npc_name(npc_id) + "  •  #%d" % npc_id) if npc_id >= 0 else String(data.get("source", "")).get_file()
    _title.tooltip_text = str(data.get("source", ""))
    _page_picker.clear()
    var pages: Array[int] = []
    for page: Dictionary in data.pages:
        pages.append(int(page.native_id))
    pages.sort()
    for native_page: int in pages:
        var picker_index := _page_picker.item_count
        _page_picker.add_item("Page %d" % native_page)
        _page_picker.set_item_metadata(picker_index, native_page)
    _show_page(1, 0)
    return true


func preview_page(target: int) -> bool:
    if not _offline() or Catalog.page(document, target).get("cases", []).is_empty():
        return false
    if target == page_id:
        return true
    history.append({"page": page_id, "case": case_index})
    if history.size() > HISTORY_LIMIT:
        history.pop_front()
    _show_page(target, 0)
    return true


func go_back() -> bool:
    if not _offline() or history.is_empty():
        return false
    var previous: Dictionary = history.pop_back()
    _show_page(int(previous.page), int(previous.case))
    return true


func _show_page(target: int, selected_case: int) -> void:
    page_id = target
    var page := Catalog.page(document, page_id)
    for index in _page_picker.item_count:
        if int(_page_picker.get_item_metadata(index)) == page_id:
            _page_picker.select(index)
            break
    _case_picker.clear()
    for index in page.get("cases", []).size():
        var condition: Variant = page.cases[index].get("condition")
        _case_picker.add_item("Source case %d / %d  •  %s" % [index + 1, page.cases.size(), "Unconditional" if condition == null else "Conditions not evaluated"])
    _back.disabled = history.is_empty()
    _entry.disabled = page_id == 1
    _case_picker.select(selected_case)
    _select_case(selected_case)


func _select_case(index: int) -> void:
    var page := Catalog.page(document, page_id)
    if index < 0 or index >= page.get("cases", []).size():
        return
    case_index = index
    selected_choice = -1
    var source_case: Dictionary = page.cases[index]
    _source_condition = source_case.get("condition")
    _page_text.text = str(source_case.text)
    _page_text.scroll_to_line(0)
    _choices = source_case.talks.duplicate(true)
    _choices.sort_custom(func(a: Dictionary, b: Dictionary) -> bool: return int(a.native_id) < int(b.native_id))
    _choice_list.clear()
    for choice: Dictionary in _choices:
        var item := _choice_list.add_item(str(choice.text), _choice_icon(choice))
        _choice_list.set_item_tooltip(item, "Inspect this choice's source action and page links. No action executes.")
    _targets.clear()
    _targets.add_item("No choice selected")
    _targets.disabled = true
    _metadata.text = Text.condition(_source_condition)
    _metadata.scroll_to_line(0)
    _quest_row.hide()
    _update_follow()


func inspect_choice(index: int) -> bool:
    if not _offline() or index < 0 or index >= _choices.size():
        return false
    selected_choice = index
    _choice_list.select(index)
    var choice: Dictionary = _choices[index]
    _metadata.text = Text.choice_info(document, choice)
    if _source_condition != null:
        _metadata.text += "\n\nPage case metadata\n" + Text.condition(_source_condition).left(12000)
    _metadata.scroll_to_line(0)
    _targets.clear()
    var first_valid := -1
    for value: Variant in choice.target_page_ids:
        var target := int(value)
        var available: bool = not Catalog.page(document, target).get("cases", []).is_empty()
        var item := _targets.item_count
        _targets.add_item("Page %d%s" % [target, "" if available else " · Missing"])
        _targets.set_item_metadata(item, target)
        _targets.set_item_disabled(item, not available)
        if available and first_valid < 0:
            first_valid = item
    if _targets.item_count == 0:
        _targets.add_item("No linked page")
    _targets.disabled = first_valid < 0
    if first_valid >= 0:
        _targets.select(first_valid)
    _quest_links.clear()
    var first_quest := -1
    for native_id: int in Text.quest_links(choice):
        var item := _quest_links.item_count
        var installed: bool = catalog.native_index(Catalog.QUESTS, native_id) >= 0
        _quest_links.add_item("Quest #%d%s" % [native_id, "" if installed else " · Not installed"])
        _quest_links.set_item_metadata(item, native_id)
        _quest_links.set_item_disabled(item, not installed)
        if installed and first_quest < 0:
            first_quest = item
    _quest_row.visible = _quest_links.item_count > 0
    _quest_open.disabled = first_quest < 0
    if first_quest >= 0:
        _quest_links.select(first_quest)
    _update_follow()
    return true


func _update_follow() -> void:
    _follow.disabled = not _offline() or _targets.disabled or _targets.selected < 0 or _targets.is_item_disabled(_targets.selected)


func preview_selected_target() -> bool:
    _update_follow()
    if _follow.disabled or selected_choice < 0:
        return false
    var target := int(_targets.get_item_metadata(_targets.selected))
    for original: Variant in _choices[selected_choice].target_page_ids:
        if target == int(original):
            return preview_page(target)
    return false


func _open_quest() -> void:
    if not _offline() or _quest_open.disabled or _quest_links.selected < 0 or _quest_links.is_item_disabled(_quest_links.selected):
        return
    hud.open_native_quest(int(_quest_links.get_item_metadata(_quest_links.selected)))


func _choice_icon(choice: Dictionary) -> Texture2D:
    var control := "DIALOGUE_ICON_TALK"
    match int(choice.get("action", 0)):
        3: control = "DIALOGUE_ICON_QUEST_START"
        4: control = "DIALOGUE_ICON_QUEST_ING"
        2:
            control = {"market": "DIALOGUE_ICON_MARKET", "item_trade": "DIALOGUE_ICON_TRADE",
                "storage": "DIALOGUE_ICON_STORAGE", "cure": "DIALOGUE_ICON_HEAL",
                "start_point": "DIALOGUE_ICON_STARTPOINT", "character_reset": "DIALOGUE_ICON_RESETPOINT",
                "bus_station": "DIALOGUE_ICON_BUS"}.get(str(choice.get("basic_kind", "")), control)
    return AssetCatalog.icon(control)


func _offline() -> bool:
    return GameState.stage == GameState.Stage.OFFLINE
