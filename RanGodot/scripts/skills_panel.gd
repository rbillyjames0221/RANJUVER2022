extends TabContainer
## Four original skill categories plus the existing offline animation controls.
const Art := preload("res://scripts/ui_art.gd")
const ActionButton := preload("res://scripts/ui_action_button.gd")
var state: RefCounted
var hud: CanvasLayer
var field: Node
var category := 0
var _points: Label
var _list: VBoxContainer
var _categories: Array[Button] = []
var _catalog_search: LineEdit
var _catalog_list: ItemList
var _catalog_detail: RichTextLabel
var _catalog_level: OptionButton
var _catalog_count: Label
var _catalog_previous: Button
var _catalog_next: Button
var _catalog_offset := 0
var _catalog_total := 0
var _catalog_selected := -1
var _catalog_signature := -1


func setup(client: Node, model: RefCounted, layer: CanvasLayer) -> void:
    state = model
    hud = layer
    field = client
    custom_minimum_size = Vector2(536, 470)
    var skills := VBoxContainer.new()
    skills.name = "Skills"
    skills.add_theme_constant_override("separation", 10)
    add_child(skills)
    _points = hud._label("", 14)
    skills.add_child(_points)
    var categories := HBoxContainer.new()
    skills.add_child(categories)
    for index in 4:
        var button := Button.new()
        button.name = "SKILL_WINDOW_PAGE_BUTTON%d" % index
        button.text = "Category %d" % (index + 1)
        button.custom_minimum_size = Vector2(126, 30)
        button.toggle_mode = true
        button.pressed.connect(func() -> void:
            category = index
            refresh())
        categories.add_child(button)
        _categories.append(button)
    var scroll := ScrollContainer.new()
    scroll.custom_minimum_size = Vector2(522, 350)
    scroll.size_flags_vertical = SIZE_EXPAND_FILL
    skills.add_child(scroll)
    _list = VBoxContainer.new()
    _list.size_flags_horizontal = SIZE_EXPAND_FILL
    _list.add_theme_constant_override("separation", 6)
    scroll.add_child(_list)
    var hint: Label = hud._label("Drag a learned skill onto a quick slot. Learning and casting require a game session.", 12)
    hint.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
    skills.add_child(hint)
    _make_catalog()
    if hud.live:
        _make_animations()
    state.changed.connect(refresh)
    refresh()


func _make_catalog() -> void:
    var catalog := VBoxContainer.new()
    catalog.name = "Browse skills"
    catalog.add_theme_constant_override("separation", 8)
    add_child(catalog)
    catalog.add_child(hud._label("Original skill catalog  •  Preview only", 13))
    _catalog_search = LineEdit.new()
    _catalog_search.name = "SkillSearch"
    _catalog_search.placeholder_text = "Search original skill names, descriptions, or IDs"
    _catalog_search.text_changed.connect(func(_text: String) -> void:
        _catalog_offset = 0
        _refresh_catalog())
    catalog.add_child(_catalog_search)
    var columns := HBoxContainer.new()
    columns.size_flags_vertical = SIZE_EXPAND_FILL
    columns.add_theme_constant_override("separation", 12)
    catalog.add_child(columns)
    _catalog_list = ItemList.new()
    _catalog_list.name = "OriginalSkills"
    _catalog_list.custom_minimum_size = Vector2(274, 330)
    _catalog_list.size_flags_vertical = SIZE_EXPAND_FILL
    _catalog_list.fixed_icon_size = Vector2i(35, 35)
    _catalog_list.max_text_lines = 2
    _catalog_list.item_selected.connect(_select_catalog)
    columns.add_child(_catalog_list)
    var detail := VBoxContainer.new()
    detail.custom_minimum_size.x = 240
    detail.size_flags_horizontal = SIZE_EXPAND_FILL
    columns.add_child(detail)
    _catalog_level = OptionButton.new()
    _catalog_level.name = "SkillLevelPreview"
    _catalog_level.item_selected.connect(func(_index: int) -> void: _show_catalog_skill())
    detail.add_child(_catalog_level)
    _catalog_detail = RichTextLabel.new()
    _catalog_detail.custom_minimum_size = Vector2(240, 290)
    _catalog_detail.size_flags_vertical = SIZE_EXPAND_FILL
    _catalog_detail.add_theme_font_size_override("normal_font_size", 13)
    detail.add_child(_catalog_detail)
    var navigation := HBoxContainer.new()
    catalog.add_child(navigation)
    _catalog_previous = hud._button("‹ Previous")
    _catalog_previous.custom_minimum_size = Vector2(100, 32)
    _catalog_previous.pressed.connect(_catalog_page.bind(-1))
    navigation.add_child(_catalog_previous)
    _catalog_count = hud._label("", 12)
    _catalog_count.size_flags_horizontal = SIZE_EXPAND_FILL
    _catalog_count.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
    navigation.add_child(_catalog_count)
    _catalog_next = hud._button("Next ›")
    _catalog_next.custom_minimum_size = Vector2(100, 32)
    _catalog_next.pressed.connect(_catalog_page.bind(1))
    navigation.add_child(_catalog_next)


func _catalog_page(direction: int) -> void:
    _catalog_offset = clampi(_catalog_offset + direction * 60, 0, maxi(0, _catalog_total - 1))
    _refresh_catalog()


func _refresh_catalog() -> void:
    var result: Dictionary = state.browse_skills(_catalog_search.text, _catalog_offset, 60)
    _catalog_total = int(result.total)
    _catalog_list.clear()
    for row: Dictionary in result.items:
        var index := _catalog_list.add_item(str(row.name), Art.item_icon(row))
        _catalog_list.set_item_metadata(index, int(row.native_id))
        _catalog_list.set_item_tooltip(index, str(row.name) + "\n" + str(row.get("description", "")))
    _catalog_previous.disabled = _catalog_offset == 0
    _catalog_next.disabled = _catalog_offset + 60 >= _catalog_total
    _catalog_count.text = "%d–%d of %d" % [0 if _catalog_total == 0 else _catalog_offset + 1, mini(_catalog_total, _catalog_offset + 60), _catalog_total]
    if _catalog_list.item_count > 0:
        _catalog_list.select(0)
        _select_catalog(0)
    else:
        _catalog_level.clear()
        _catalog_level.disabled = true
        _catalog_selected = -1
        _catalog_detail.text = "No matching skills." if state.skill_catalog_count() > 0 else state.skill_catalog_error


func _select_catalog(index: int) -> void:
    if index < 0 or index >= _catalog_list.item_count:
        return
    _catalog_selected = int(_catalog_list.get_item_metadata(index))
    var skill: Dictionary = state.skill_definition(_catalog_selected)
    _catalog_level.clear()
    var count := mini(int(skill.get("max_level", 0)), skill.get("levels", []).size())
    for level in count:
        _catalog_level.add_item("Level %d" % (level + 1))
    _catalog_level.disabled = count == 0
    _show_catalog_skill()


func _show_catalog_skill() -> void:
    var skill: Dictionary = state.skill_definition(_catalog_selected)
    if skill.is_empty():
        return
    var lines := PackedStringArray([str(skill.name), "", str(skill.get("description", ""))])
    var index := _catalog_level.selected
    var levels: Array = skill.get("levels", [])
    if index >= 0 and index < levels.size():
        var level: Dictionary = levels[index]
        lines.append("\nLevel %d / %d" % [index + 1, int(skill.get("max_level", 0))])
        lines.append("Base cooldown: %s s" % Art.number(level.get("cooldown_seconds", 0)))
        var cost: Dictionary = level.get("cost", {})
        for key: String in cost:
            if int(cost[key]) > 0:
                lines.append("%s cost: %d" % [key.to_upper(), int(cost[key])])
        var requirements: Dictionary = skill.get("learn", {})
        var learning: Array = requirements.get("levels", [])
        if index < learning.size():
            var required: Dictionary = learning[index]
            lines.append("\nRequired level: %d" % int(required.get("min_level", 0)))
            lines.append("Skill points: %d" % int(required.get("skill_points", 0)))
            for key: String in required.get("required_stats", {}):
                if int(required.required_stats[key]) > 0:
                    lines.append(key.capitalize() + ": " + Art.number(required.required_stats[key]))
            var prior_id := int(requirements.get("prerequisite", 4294967295))
            if prior_id != 4294967295:
                var prior: Dictionary = state.skill_definition(prior_id)
                lines.append("Requires %s level %d" % [str(prior.get("name", "Skill %d" % prior_id)), int(required.get("prerequisite_level", 0)) + 1])
    lines.append("\nOriginal ID: %d" % _catalog_selected)
    lines.append("\nCatalog preview does not learn or cast this skill.")
    _catalog_detail.text = "\n".join(lines)


func _make_animations() -> void:
    var poses := VBoxContainer.new()
    poses.name = "Animations"
    poses.add_theme_constant_override("separation", 10)
    add_child(poses)
    poses.add_child(hud._label("Original character animation preview", 15))
    poses.add_child(hud._label("Play a pose, drag it to a quick slot, or choose Assign slot.", 12))
    for index in hud.live.ACTION_NAMES.size():
        var row := HBoxContainer.new()
        poses.add_child(row)
        var button := ActionButton.new()
        button.text = hud.live.ACTION_NAMES[index]
        button.custom_minimum_size = Vector2(298, 48)
        button.disabled = field._playback.find_clip(field.ACTIONS[index]).is_empty()
        button.drag_payload = {"ran_pose": index, "owner": hud.live.get_instance_id()}
        button.pressed.connect(hud.live._play.bind(index))
        row.add_child(button)
        var assign: Button = hud._button("Assign slot")
        assign.custom_minimum_size = Vector2(216, 48)
        assign.disabled = button.disabled
        assign.pressed.connect(hud.live.assign.bind(index))
        row.add_child(assign)
    var clear: Button = hud._button("Clear a quick slot")
    clear.pressed.connect(hud.live.assign.bind(hud.live.ACTION_NAMES.size()))
    poses.add_child(clear)


func refresh() -> void:
    var data: Dictionary = state.stats()
    _points.text = "Skill points: " + str(data.get("skill_points", "—"))
    for index in _categories.size():
        _categories[index].set_pressed_no_signal(index == category)
    if _catalog_signature != state.skill_catalog_count():
        _catalog_signature = state.skill_catalog_count()
        _catalog_offset = 0
        _refresh_catalog()
    for child: Node in _list.get_children():
        _list.remove_child(child)
        child.queue_free()
    var rows: Array[Dictionary] = state.skills(category)
    if rows.is_empty():
        _list.add_child(hud._label("Connect to load your character's skills." if state.revision < 0 else "No visible skills in this category.", 13))
    for skill: Dictionary in rows:
        var row := HBoxContainer.new()
        row.name = "Skill_%d" % int(skill.native_id)
        _list.add_child(row)
        var button := ActionButton.new()
        button.text = "%s\nLevel %d / %d" % [skill.name, skill.level, skill.max_level]
        button.custom_minimum_size = Vector2(344, 54)
        button.alignment = HORIZONTAL_ALIGNMENT_LEFT
        button.icon = Art.item_icon(skill)
        if button.icon == null:
            button.icon = AssetCatalog.icon("SKILL_SLOT_IMAGE" if skill.learned else "SKILL_SLOT_IMAGE_NOTLEARN")
        button.tooltip_text = str(skill.get("description", skill.name)) + "\nRequired level: %d" % int(skill.required_level)
        if state.is_active_skill(int(skill.native_id)):
            button.drag_payload = {"ran_skill": int(skill.native_id), "model": state.get_instance_id(), "revision": state.revision}
        elif int(skill.get("role", 0)) == 1:
            button.tooltip_text += "\nPassive skill"
        button.pressed.connect(_cast.bind(int(skill.native_id)))
        row.add_child(button)
        var learn: Button = hud._button("Learn" if not skill.learned else "Level up")
        learn.custom_minimum_size = Vector2(160, 54)
        learn.disabled = not state.command_available("learn_skill") or not state.can_learn_skill(int(skill.native_id))
        learn.tooltip_text = "Requires a skill point and the character level shown in the skill details"
        learn.pressed.connect(_learn.bind(int(skill.native_id)))
        row.add_child(learn)


func _learn(native_id: int) -> void:
    if not state.request_command("learn_skill", {"native_id": native_id}):
        hud.notify(state.last_error)


func _cast(native_id: int) -> void:
    if not state.request_command("use_skill", {"native_id": native_id}):
        hud.notify(state.last_error)
