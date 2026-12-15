extends Control
## Live player controls using original XML crops. All action slots are local poses.
const MENU := {
    "Inventory": "INVENTORY", "Character": "CHARACTER", "Skills": "SKILL",
    "Map": "LARGEMAP", "Quests": "QUEST", "Party": "PARTY", "Run": "RUN"
}
const HOTKEYS := {KEY_I: "Inventory", KEY_C: "Character", KEY_K: "Skills",
    KEY_M: "Map", KEY_Q: "Quests", KEY_P: "Party", KEY_R: "Run", KEY_O: "Settings"}
const ACTION_NAMES := ["Strike 1", "Strike 2", "Strike 3", "Recoil", "Rest"]
const QuickSlot := preload("res://scripts/ui_quick_slot.gd")
var field: Node
var hud: CanvasLayer
var _bars := {}
var _actions := []
var bindings := [0, 1, 2, 3, 4, -1, -1, -1, -1, -1]
var pending := -1
var _skill_bindings := {}
var _zoom_controls: PanelContainer
var _controls := {}
var _profile: PanelContainer
var _name_label: Label
var _stage_label: Label
var _tray: PanelContainer
var _menu: PanelContainer


func _card() -> PanelContainer:
    var card := PanelContainer.new()
    var style := StyleBoxFlat.new()
    style.bg_color = Color("10151ee8")
    style.border_color = Color("91a4b879")
    style.set_border_width_all(1)
    style.set_corner_radius_all(6)
    style.set_content_margin_all(8)
    card.add_theme_stylebox_override("panel", style)
    add_child(card)
    return card


func _make_vitals() -> void:
    _profile = _card()
    var content := VBoxContainer.new()
    _profile.add_child(content)
    var header := HBoxContainer.new()
    content.add_child(header)
    _name_label = hud._label("", 14)
    _name_label.size_flags_horizontal = SIZE_EXPAND_FILL
    _name_label.add_theme_color_override("font_color", Color("ffdd9e"))
    header.add_child(_name_label)
    _stage_label = hud._label(GameState.stage_name(), 11)
    header.add_child(_stage_label)
    GameState.stage_changed.connect(_stage_changed)
    var gauges := Control.new()
    gauges.custom_minimum_size = Vector2(162, 71)
    content.add_child(gauges)
    for key in ["hp", "mp", "sp", "exp", "cp"]:
        var id := "BASIC_INFO_VIEW_" + String(key).to_upper()
        var rect: Dictionary = AssetCatalog.ui_controls[id].position
        var over: Dictionary = AssetCatalog.ui_controls[id + "_OVERIMAGE"].position
        var bg := TextureRect.new()
        bg.name = id
        bg.texture = AssetCatalog.icon(id)
        bg.position = Vector2(rect.x, rect.y)
        bg.size = Vector2(rect.w, rect.h)
        gauges.add_child(bg)
        var fill := TextureProgressBar.new()
        fill.texture_progress = AssetCatalog.icon(id + "_OVERIMAGE")
        fill.position = Vector2(over.x, over.y)
        fill.size = Vector2(over.w, over.h)
        bg.add_child(fill)
        var text: Label = hud._label("", 10)
        text.add_theme_constant_override("outline_size", 3)
        text.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
        text.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
        text.set_anchors_and_offsets_preset(PRESET_FULL_RECT)
        text.mouse_filter = MOUSE_FILTER_IGNORE
        fill.add_child(text)
        _bars[key] = [fill, text]
    GameState.stats_changed.connect(_stats)
    _stats(GameState.stats)


func _stats(data: Dictionary) -> void:
    for key in _bars:
        var widgets: Array = _bars[key]
        var amount_key: String = "experience" if key == "exp" and data.has("experience") else key
        var maximum_key: String = "max_experience" if key == "exp" and data.has("max_experience") else "max_" + key
        var maximum := float(data.get(maximum_key, 0))
        var amount := clampf(data.get(amount_key, 0), 0.0, maxf(0, maximum))
        widgets[0].max_value = maxf(1.0, maximum)
        widgets[0].value = amount
        widgets[1].text = "%d / %d" % [amount, maximum] if maximum > 0 else "—"


func _stage_changed(value: String) -> void:
    _stage_label.text = value


func _make_menu() -> void:
    _menu = _card()
    var row := HBoxContainer.new()
    _menu.add_child(row)
    for title in MENU:
        var id := "MENU_" + str(MENU[title]) + "_BUTTON"
        var button := Button.new()
        button.name = id
        button.icon = AssetCatalog.icon(id)
        button.custom_minimum_size = Vector2(39, 40)
        button.tooltip_text = title + "  [" + OS.get_keycode_string(HOTKEYS.find_key(title)) + "]"
        button.pressed.connect(open.bind(title))
        row.add_child(button)
        _controls[title] = button
    var options := Button.new()
    options.text = "Menu"
    options.pressed.connect(open.bind("Menu"))
    row.add_child(options)


func _make_actions() -> void:
    _tray = _card()
    var row := HBoxContainer.new()
    _tray.add_child(row)
    row.add_theme_constant_override("separation", 2)
    for index in bindings.size():
        var button := QuickSlot.new()
        button.tray = self
        button.slot_index = index
        button.custom_minimum_size = Vector2(46, 48)
        button.add_theme_font_size_override("font_size", 12)
        button.add_theme_constant_override("outline_size", 3)
        var image := StyleBoxTexture.new()
        image.texture = AssetCatalog.icon("BASIC_QUICK_SKILL_TRAY_SLOT" + str(index))
        button.add_theme_stylebox_override("normal", image)
        button.pressed.connect(_use.bind(index))
        button.gui_input.connect(_slot_event.bind(index))
        row.add_child(button)
        _actions.append(button)
    _zoom_controls = _card()
    row = HBoxContainer.new()
    _zoom_controls.add_child(row)
    for step in [0.5, -0.5]:
        var button := Button.new()
        button.text = "−" if step > 0 else "+"
        button.custom_minimum_size = Vector2(38, 48)
        button.pressed.connect(field.zoom_by.bind(step))
        row.add_child(button)


func build(client: Node, layer: CanvasLayer) -> void:
    field = client
    hud = layer
    mouse_filter = MOUSE_FILTER_IGNORE
    set_anchors_and_offsets_preset(PRESET_FULL_RECT)
    _make_vitals()
    _make_menu()
    load_bindings()
    _make_actions()
    field.appearance_changed.connect(refresh)
    hud.ui_state.changed.connect(refresh)
    refresh()
    resized.connect(layout)
    layout.call_deferred()


func refresh() -> void:
    var level: Variant = GameState.stats.get("level", 1 if GameState.stage == GameState.Stage.OFFLINE else "—")
    _name_label.text = String(field.roster[field.selected].source).get_basename().to_upper() + "   •   Lv. " + str(level)
    for i in _actions.size():
        if _skill_bindings.has(i):
            var skill := _find_skill(int(_skill_bindings[i]))
            if skill.is_empty() or not hud.ui_state.is_active_skill(int(_skill_bindings[i])):
                _skill_bindings.erase(i)
            else:
                _actions[i].text = "%d\n%s" % [(i + 1) % 10, skill.name]
                _actions[i].tooltip_text = "%s  •  Level %d\nDrag to swap slots. Right-click to clear." % [skill.name, skill.level]
                _actions[i].modulate = Color.WHITE if hud.ui_state.command_available("use_skill") else Color("909ca8")
                continue
        var index: int = bindings[i]
        var label := "·" if index < 0 else str(ACTION_NAMES[index])
        var missing: bool = index >= 0 and field._playback.find_clip(field.ACTIONS[index]).is_empty()
        _actions[i].text = "%d\n%s" % [(i + 1) % 10, label]
        _actions[i].modulate = Color("909ca8") if missing else Color.WHITE
        _actions[i].tooltip_text = "Assign an animation or learned skill with K" if missing or index < 0 else "Local animation: " + label + "\nDrag to swap slots. Right-click to clear."
    _controls.Run.modulate = Color("ffdf94") if field.walking else Color.WHITE


func open(title: String) -> void:
    if title == "Run":
        field.walking = not field.walking
        refresh()
        hud.notify("Walk" if field.walking else "Run")
    else:
        hud._open_panel(title)


func assign(index: int) -> void:
    if index < 0 or index > ACTION_NAMES.size():
        return
    pending = index
    hud.close_panel()
    hud.notify("Select a quick slot from 1 to 0. Escape cancels.")


func _slot_event(event: InputEvent, slot: int) -> void:
    if event is InputEventMouseButton and event.button_index == MOUSE_BUTTON_RIGHT and event.pressed:
        bindings[slot] = -1
        _skill_bindings.erase(slot)
        save_bindings()
        refresh()
        get_viewport().set_input_as_handled()


func _use(slot: int) -> void:
    if pending >= 0:
        bindings[slot] = pending if pending < ACTION_NAMES.size() else -1
        _skill_bindings.erase(slot)
        pending = -1
        save_bindings()
        refresh()
        hud.notify("Quick slot %d updated" % ((slot + 1) % 10))
        return
    if _skill_bindings.has(slot):
        if not hud.ui_state.request_command("use_skill", {"native_id": int(_skill_bindings[slot])}):
            hud.notify(hud.ui_state.last_error)
        return
    var index: int = bindings[slot]
    if index < 0 or field._playback.find_clip(field.ACTIONS[index]).is_empty():
        open("Skills")
        return
    _play(index)


func _play(index: int) -> void:
    if field.play_action(index):
        hud.notify("Animation   •   " + str(ACTION_NAMES[index]))


func _find_skill(native_id: int) -> Dictionary:
    for skill: Dictionary in hud.ui_state.skills():
        if skill.native_id == native_id:
            return skill
    return {}


func drag_data(slot: int) -> Dictionary:
    if slot < 0 or slot >= bindings.size():
        return {}
    var data := {}
    if _skill_bindings.has(slot):
        data = {"ran_skill": int(_skill_bindings[slot]), "model": hud.ui_state.get_instance_id(), "revision": hud.ui_state.revision}
    elif bindings[slot] >= 0:
        data = {"ran_pose": bindings[slot], "owner": get_instance_id()}
    if not data.is_empty():
        data["quick_slot"] = slot
        data["tray"] = get_instance_id()
    return data


func accepts_binding(data: Variant) -> bool:
    if not data is Dictionary:
        return false
    if data.has("quick_slot") and (data.get("tray") != get_instance_id() or not data.quick_slot is int or data.quick_slot < 0 or data.quick_slot >= bindings.size()):
        return false
    if data.get("owner") == get_instance_id() and data.get("ran_pose") is int:
        return data.ran_pose >= 0 and data.ran_pose < ACTION_NAMES.size() and not field._playback.find_clip(field.ACTIONS[data.ran_pose]).is_empty()
    if data.get("model") == hud.ui_state.get_instance_id() and data.get("revision") == hud.ui_state.revision and data.get("ran_skill") is int:
        var skill := _find_skill(data.ran_skill)
        return not skill.is_empty() and hud.ui_state.is_active_skill(data.ran_skill)
    return false


func drop_binding(slot: int, data: Variant) -> bool:
    if slot < 0 or slot >= bindings.size() or not accepts_binding(data):
        return false
    var old_pose: int = bindings[slot]
    var old_skill: int = int(_skill_bindings.get(slot, -1))
    _skill_bindings.erase(slot)
    bindings[slot] = int(data.ran_pose) if data.has("ran_pose") else -1
    if data.has("ran_skill"):
        _skill_bindings[slot] = int(data.ran_skill)
    var source: int = int(data.get("quick_slot", -1))
    if source >= 0 and source != slot:
        bindings[source] = old_pose
        _skill_bindings.erase(source)
        if old_skill >= 0:
            _skill_bindings[source] = old_skill
    pending = -1
    save_bindings()
    refresh()
    hud.notify("Quick slot %d updated" % ((slot + 1) % 10))
    return true


func save_bindings(path: String = "user://quick_slots.cfg") -> bool:
    var config := ConfigFile.new()
    config.set_value("local_animations", "slots", bindings.duplicate())
    return config.save(path) == OK


func load_bindings(path: String = "user://quick_slots.cfg") -> bool:
    var config := ConfigFile.new()
    if config.load(path) != OK:
        return false
    var saved: Variant = config.get_value("local_animations", "slots", [])
    if not saved is Array or saved.size() != 10:
        return false
    for value: Variant in saved:
        if not value is int or value < -1 or value >= ACTION_NAMES.size():
            return false
    bindings = saved.duplicate()
    return true


func _unhandled_key_input(event: InputEvent) -> void:
    if not event is InputEventKey or not event.pressed or event.echo or LegacyUIInspector.visible:
        return
    if get_viewport().gui_get_focus_owner() is LineEdit or get_viewport().gui_get_focus_owner() is TextEdit:
        return
    if HOTKEYS.has(event.keycode):
        open(HOTKEYS[event.keycode])
    elif event.keycode >= KEY_0 and event.keycode <= KEY_9:
        _use(9 if event.keycode == KEY_0 else event.keycode - KEY_1)
    elif event.keycode == KEY_ESCAPE and pending >= 0:
        pending = -1
        hud.notify("Assignment cancelled")
    elif event.keycode == KEY_ESCAPE and hud._dialog:
        hud.close_panel()
    else:
        return
    get_viewport().set_input_as_handled()


func layout() -> void:
    if size.x < 1:
        return
    for card in [_profile, _menu, _tray]:
        card.reset_size()
    var gap := 15.0
    _zoom_controls.reset_size()
    _zoom_controls.position = Vector2(size.x - gap - _zoom_controls.size.x, 228 if size.x >= 600 else gap)
    _zoom_controls.visible = size.x >= 365
    _profile.position = Vector2(gap, gap)
    _profile.scale = Vector2.ONE * minf(1.35, (size.x - 2 * gap) / _profile.size.x)
    _menu.scale = Vector2.ONE * minf(1, (size.x - 2 * gap) / _menu.size.x)
    _tray.scale = Vector2.ONE * minf(1, (size.x - 2 * gap) / _tray.size.x)
    var bottom := size.y - gap
    var menu_size := _menu.size * _menu.scale
    var tray_size := _tray.size * _tray.scale
    _tray.position = Vector2((size.x - tray_size.x) * 0.5, bottom - tray_size.y)
    var stack := size.x < 2.0 * (menu_size.x + 2 * gap) + tray_size.x
    _menu.position = Vector2(size.x - gap - menu_size.x, bottom - menu_size.y - (tray_size.y + 6 if stack else 0))
    # The fallback HUD positions the touch pad before these original-art
    # ribbons have their final size. Keep all movement buttons above a ribbon
    # that crosses the pad, including after a portrait viewport resize.
    if hud._touch_card.visible:
        var touch: Control = hud._touch_card
        for ribbon: Control in [_tray, _menu]:
            var touch_bounds := touch.get_global_rect()
            var ribbon_bounds := ribbon.get_global_rect()
            if touch_bounds.intersects(ribbon_bounds):
                touch.position.y -= touch_bounds.end.y - ribbon_bounds.position.y + 6.0
