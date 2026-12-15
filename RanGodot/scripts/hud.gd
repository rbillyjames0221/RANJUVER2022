extends CanvasLayer
## Responsive offline HUD + real catalog/UI-control browsers.
## Mutating actions deliberately remain disabled until server integration is proven.

signal model_requested(path: String)

const PlayerHUD := preload("res://scripts/player_hud.gd")
const Wardrobe := preload("res://scripts/wardrobe.gd")
const InventoryPanel := preload("res://scripts/inventory_panel.gd")
const CharacterPanel := preload("res://scripts/character_panel.gd")
const SkillsPanel := preload("res://scripts/skills_panel.gd")
const WorldCatalogBrowser := preload("res://scripts/world_catalog_browser.gd")
const NarrativeCatalog := preload("res://scripts/narrative_catalog.gd")
const NarrativeBrowser := preload("res://scripts/narrative_browser.gd")
const NativeDialoguePanel := preload("res://scripts/native_dialogue_panel.gd")
var ui_state: RefCounted
var narrative_catalog := NarrativeCatalog.new()
var _narrative_view: Control
var live: PlayerHUD
var _toast_timer: Timer
var _field: Node

const MAP_SCRIPT = preload("res://scripts/minimap.gd")
const PANEL_BG := Color(0.07, 0.105, 0.16, 0.95)
const BORDER := Color(0.31, 0.42, 0.55, 0.62)
const TEXT := Color(0.93, 0.96, 1.0)

var touch_direction: Vector2 = Vector2.ZERO
var _canvas: Control
var _profile: PanelContainer
var _map_card: PanelContainer
var _quest_card: PanelContainer
var _party_card: PanelContainer
var _skill_card: PanelContainer
var _menu_card: PanelContainer
var _touch_card: PanelContainer
var _toast_card: PanelContainer
var _toast_label: Label
var _name_label: Label
var _network_label: Label
var _hp: ProgressBar
var _mp: ProgressBar
var _sp: ProgressBar
var _map_title: Label
var _minimap: Control
var _dialog: PanelContainer
var _dialog_mode: String = ""
var _list: ItemList
var _list_info: Label


func _ready() -> void:
    _canvas = Control.new()
    _canvas.name = "ResponsiveHUD"
    _canvas.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
    _canvas.mouse_filter = Control.MOUSE_FILTER_IGNORE
    add_child(_canvas)
    _field = get_parent()
    # GameState validates and owns this model before notifying any UI. Gauges
    # and windows must observe the same accepted revision and reset boundary.
    ui_state = GameState.ui_state
    GameState.stage_changed.connect(_on_ui_stage)
    _make_profile()
    _make_map()
    _make_side_panels()
    _make_skill_bar()
    _make_menu()
    _make_touch_controls()
    _make_toast()
    _refresh_map()
    _field.world_changed.connect(_refresh_map)
    if _field.has_signal("world_loading_changed"):
        _field.connect("world_loading_changed", _on_world_loading)
    _minimap.travel.connect(_field.navigate_to)
    if _field.selected >= 0 and AssetCatalog.icon("BASIC_INFO_VIEW_HP"):
        live = PlayerHUD.new()
        _canvas.add_child(live)
        live.build(_field, self)
        _toast_timer = Timer.new()
        _toast_timer.one_shot = true
        _toast_timer.timeout.connect(_toast_card.hide)
        add_child(_toast_timer)
    _layout()
    get_viewport().size_changed.connect(_layout)
    GameState.stats_changed.connect(_on_stats)
    GameState.position_changed.connect(_on_position)
    NetworkClient.state_changed.connect(_on_network)
    _on_stats(GameState.stats)
    _on_network(NetworkClient.status_text)
    notify("WASD  Move      C  Character      I  Inventory      M  Map")


func _on_ui_stage(_stage: String) -> void:
    _set_travel_enabled(_field.get("world_loading") != true)
    if _dialog_mode == "Dialogue" and GameState.stage != GameState.Stage.OFFLINE:
        close_panel()
    elif _dialog != null:
        var caption := _dialog.find_child("DialogStageCaption", true, false) as Label
        if caption != null:
            caption.text = _dialog_mode.to_upper() + "   /   " + GameState.stage_name()


func _style(bg: Color = PANEL_BG) -> StyleBoxFlat:
    var box := StyleBoxFlat.new()
    box.bg_color = bg
    box.border_color = BORDER
    box.set_border_width_all(1)
    box.set_corner_radius_all(12)
    box.content_margin_left = 0
    box.content_margin_right = 0
    box.content_margin_top = 0
    box.content_margin_bottom = 0
    return box


func _card(minimum: Vector2) -> PanelContainer:
    var card := PanelContainer.new()
    card.custom_minimum_size = minimum
    card.size = minimum
    card.add_theme_stylebox_override("panel", _style())
    _canvas.add_child(card)
    return card


func _content(card: PanelContainer) -> VBoxContainer:
    var margins := MarginContainer.new()
    for side in ["left", "right", "top", "bottom"]:
        margins.add_theme_constant_override("margin_" + side, 11)
    card.add_child(margins)
    var stack := VBoxContainer.new()
    stack.add_theme_constant_override("separation", 7)
    margins.add_child(stack)
    return stack


func _label(value: String, font_size: int = 13) -> Label:
    var item := Label.new()
    item.text = value
    item.add_theme_color_override("font_color", TEXT)
    item.add_theme_font_size_override("font_size", font_size)
    return item


func _button(value: String) -> Button:
    var button := Button.new()
    button.text = value
    button.add_theme_color_override("font_color", TEXT)
    button.add_theme_stylebox_override("normal", _style(Color(0.12, 0.18, 0.25, 1)))
    button.add_theme_stylebox_override("hover", _style(Color(0.18, 0.28, 0.36, 1)))
    button.add_theme_stylebox_override("pressed", _style(Color(0.22, 0.37, 0.49, 1)))
    button.focus_mode = Control.FOCUS_ALL
    return button


func _bar(color: Color) -> ProgressBar:
    var bar := ProgressBar.new()
    bar.custom_minimum_size = Vector2(220, 11)
    bar.max_value = 100
    bar.show_percentage = false
    var bg := StyleBoxFlat.new()
    bg.bg_color = Color(0.02, 0.035, 0.055)
    bg.set_corner_radius_all(5)
    bar.add_theme_stylebox_override("background", bg)
    var fill := StyleBoxFlat.new()
    fill.bg_color = color
    fill.set_corner_radius_all(5)
    bar.add_theme_stylebox_override("fill", fill)
    return bar


func _make_profile() -> void:
    _profile = _card(Vector2(300, 135))
    var box := _content(_profile)
    var name_row := HBoxContainer.new()
    box.add_child(name_row)
    _name_label = _label("RAN PREVIEW • LV 1", 17)
    name_row.add_child(_name_label)
    var spacer := Control.new()
    spacer.size_flags_horizontal = Control.SIZE_EXPAND_FILL
    name_row.add_child(spacer)
    name_row.add_child(_label("●", 16))
    _hp = _bar(Color(0.89, 0.34, 0.39))
    _mp = _bar(Color(0.37, 0.63, 0.98))
    _sp = _bar(Color(0.37, 0.84, 0.67))
    for entry in [["HP", _hp], ["MP", _mp], ["SP", _sp]]:
        var line := HBoxContainer.new()
        line.add_child(_label(entry[0], 11))
        line.add_child(entry[1])
        box.add_child(line)
    _network_label = _label("NETWORK: OFFLINE", 10)
    box.add_child(_network_label)


func _make_map() -> void:
    _map_card = _card(Vector2(190, 201))
    var box := _content(_map_card)
    _map_title = _label("", 13)
    box.add_child(_map_title)
    _minimap = MAP_SCRIPT.new()
    _minimap.custom_minimum_size = Vector2(164, 130)
    _minimap.size = Vector2(164, 130)
    box.add_child(_minimap)
    box.add_child(_label("Select floor to move" if _field._region else "No map installed", 11))


func _map_name(index: int) -> String:
    if _field.maps.is_empty():
        return "Waiting room" if _field._region else "Offline"
    var label := str(_field.maps[index].get("label", "")).strip_edges()
    if not label.is_empty():
        return label
    return String(_field.maps[index].source).get_basename().replace("Lead01_", "").replace("waitingroom", "Waiting Room").capitalize()


func _refresh_map() -> void:
    _map_title.text = _map_name(_field.map_index).to_upper()
    _minimap.configure(_field._region)


func _travel(index: int) -> void:
    if GameState.stage != GameState.Stage.OFFLINE:
        notify("Map previews are available in offline mode.")
        return
    if index < 0 or index >= _field.maps.size():
        notify("The selected map preview is not installed.")
        return
    if _field.get("world_loading") == true:
        return
    _set_travel_enabled(false)
    notify("Loading " + _map_name(index) + "…")
    var loaded: bool = await _field.travel_world(index) if _field.has_method("travel_world") else _field.switch_world(index)
    _set_travel_enabled(true)
    if loaded:
        if _dialog_mode == "Map":
            close_panel()
        notify(_map_name(index))
    else:
        notify("Unable to load the selected map")


func _set_travel_enabled(enabled: bool) -> void:
    if not is_instance_valid(_dialog) or _dialog_mode != "Map":
        return
    for control_name: String in ["WorldSelector", "TravelButton"]:
        var button := _dialog.find_child(control_name, true, false) as BaseButton
        if button:
            button.disabled = not enabled or GameState.stage != GameState.Stage.OFFLINE


func _on_world_loading(index: int, progress: float) -> void:
    _set_travel_enabled(not bool(_field.get("world_loading")))
    if progress >= 0 and progress < 1:
        notify("Loading %s   %d%%" % [_map_name(index), int(progress * 100)])


func _make_side_panels() -> void:
    _quest_card = _card(Vector2(244, 112))
    var quest := _content(_quest_card)
    quest.add_child(_label("QUEST TRACKER", 14))
    quest.add_child(_label("No server-validated quest state.", 12))
    var quest_button := _button("Open quests")
    quest_button.pressed.connect(_open_panel.bind("Quests"))
    quest.add_child(quest_button)
    _party_card = _card(Vector2(244, 101))
    var party := _content(_party_card)
    party.add_child(_label("PARTY", 14))
    party.add_child(_label("Not connected to a field server.", 11))
    var party_button := _button("Party details")
    party_button.pressed.connect(_open_panel.bind("Party"))
    party.add_child(party_button)


func _make_skill_bar() -> void:
    _skill_card = _card(Vector2(570, 84))
    var box := _content(_skill_card)
    var line := HBoxContainer.new()
    line.add_theme_constant_override("separation", 4)
    box.add_child(line)
    var skills := ["Strike", "Guard", "Dash", "Skill", "Heal", "Item", "Buff", "Menu"]
    for idx in range(skills.size()):
        var b := _button("%d\n%s" % [idx + 1, skills[idx]])
        b.custom_minimum_size = Vector2(63, 56)
        b.pressed.connect(notify.bind("Actions require verified RAN server protocol"))
        line.add_child(b)


func _make_menu() -> void:
    _menu_card = _card(Vector2(202, 137))
    var stack := _content(_menu_card)
    stack.add_child(_label("GAME WINDOWS", 12))
    var grid := GridContainer.new()
    grid.columns = 2
    grid.add_theme_constant_override("h_separation", 4)
    grid.add_theme_constant_override("v_separation", 4)
    stack.add_child(grid)
    for name in ["Inventory", "Character", "Assets", "Controls", "Quests", "Settings"]:
        var b := _button(name)
        b.custom_minimum_size = Vector2(84, 33)
        b.pressed.connect(_open_panel.bind(name))
        grid.add_child(b)


func _make_touch_controls() -> void:
    _touch_card = _card(Vector2(164, 153))
    var box := _content(_touch_card)
    box.add_child(_label("TOUCH MOVE", 11))
    var grid := GridContainer.new()
    grid.columns = 3
    box.add_child(grid)
    var labels := ["", "▲", "", "◀", "●", "▶", "", "▼", ""]
    var directions := [
        Vector2.ZERO, Vector2(0, -1), Vector2.ZERO,
        Vector2(-1, 0), Vector2.ZERO, Vector2(1, 0),
        Vector2.ZERO, Vector2(0, 1), Vector2.ZERO
    ]
    for i in range(9):
        if labels[i].is_empty():
            var gap := Control.new()
            gap.custom_minimum_size = Vector2(38, 26)
            grid.add_child(gap)
            continue
        var b := _button(labels[i])
        b.custom_minimum_size = Vector2(40, 26)
        if directions[i] != Vector2.ZERO:
            b.button_down.connect(_touch_press.bind(directions[i]))
            b.button_up.connect(_touch_release)
        else:
            b.disabled = true
        grid.add_child(b)


func _touch_press(direction: Vector2) -> void:
    touch_direction = direction


func _touch_release() -> void:
    touch_direction = Vector2.ZERO


func _make_toast() -> void:
    _toast_card = _card(Vector2(330, 36))
    var box := _content(_toast_card)
    _toast_label = _label("", 11)
    box.add_child(_toast_label)


func notify(message: String) -> void:
    if _toast_label != null:
        _toast_label.text = message
        if _toast_timer:
            _toast_card.show()
            _toast_timer.start(3.0)


func _on_stats(data: Dictionary) -> void:
    _name_label.text = "%s • LV %s" % [str(data.get("name", "PREVIEW")),
                                         str(data.get("level", 1))]
    for key_pair in [["hp", "max_hp", _hp], ["mp", "max_mp", _mp], ["sp", "max_sp", _sp]]:
        var amount := float(data.get(key_pair[0], 0))
        var maximum := maxf(1.0, float(data.get(key_pair[1], 1)))
        key_pair[2].value = clampf(100.0 * amount / maximum, 0.0, 100.0)


func _on_network(status: String) -> void:
    _network_label.text = "NETWORK: " + status


func _on_position(pos: Vector3) -> void:
    _minimap.set_actor_world_position(pos)


func _layout() -> void:
    var view := get_viewport().get_visible_rect().size
    var narrow := view.x < 900.0
    var portrait := view.x < 600.0
    var margin := 8.0 if narrow else 16.0
    var header_scale := minf(1.0, maxf(0.62, (view.x - 24.0) / 310.0))
    _profile.scale = Vector2.ONE * header_scale
    _profile.position = Vector2(margin, margin)

    # In a portrait viewport, keep the profile readable and hide the tiny
    # in-world calibration map until proper minimap touch interactions land.
    _map_card.visible = not portrait
    var map_scale := minf(1.0, maxf(0.75, view.x / 1000.0))
    _map_card.scale = Vector2.ONE * map_scale
    _map_card.position = Vector2(view.x - 190.0 * map_scale - margin, margin)

    _quest_card.visible = not narrow
    _party_card.visible = not narrow
    _quest_card.position = Vector2(margin, 166.0)
    _party_card.position = Vector2(margin, 290.0)

    var skill_scale := minf(1.0, maxf(0.32, (view.x - margin * 2.0) / 570.0))
    _skill_card.scale = Vector2.ONE * skill_scale
    var skill_width := 570.0 * skill_scale
    _skill_card.position = Vector2(maxf(margin, (view.x - skill_width) * 0.5),
                                   view.y - 84.0 * skill_scale - margin)

    var side_scale := minf(1.0, maxf(0.55, (view.x - 24.0) / 560.0))
    _menu_card.scale = Vector2.ONE * side_scale
    _touch_card.scale = Vector2.ONE * side_scale
    _menu_card.position = Vector2(view.x - 202.0 * side_scale - margin,
                                  view.y - 137.0 * side_scale - 102.0 * skill_scale - margin)
    _touch_card.visible = OS.has_feature("mobile") or narrow
    _touch_card.position = Vector2(margin,
                                   view.y - 153.0 * side_scale - 102.0 * skill_scale - margin)

    var toast_scale := minf(1.0, maxf(0.55, (view.x - margin * 2.0) / 330.0))
    _toast_card.scale = Vector2.ONE * toast_scale
    _toast_card.position = Vector2(margin, maxf(146.0, view.y - 260.0))

    if live:
        for card in [_profile, _quest_card, _party_card, _skill_card, _menu_card]:
            card.hide()
        _toast_card.position = Vector2((view.x - 330 * toast_scale) * 0.5, margin)
        if view.x < 900:
            _toast_card.position.y = view.y * 0.53
        live.layout()
    if _dialog != null:
        if is_instance_valid(_narrative_view):
            var available := Vector2(minf(666, view.x - margin * 2), minf(740 if portrait else 640, view.y - margin * 2))
            _dialog.custom_minimum_size = available
            _narrative_view.fit_viewport(available)
        # Wrapped labels settle after Container layout. Remove their transient
        # first-frame height instead of permanently scaling a tall empty modal.
        _dialog.reset_size()
        var fitted_scale := minf(1.0,
            minf((view.x - margin * 2.0) / _dialog.size.x,
                 (view.y - margin * 2.0) / _dialog.size.y))
        fitted_scale = maxf(0.2, fitted_scale)
        _dialog.scale = Vector2.ONE * fitted_scale
        _dialog.position = Vector2(
            maxf(margin, (view.x - _dialog.size.x * fitted_scale) * 0.5),
            maxf(margin, (view.y - _dialog.size.y * fitted_scale) * 0.5))


func close_panel() -> void:
    if _dialog != null:
        _dialog.queue_free()
        _dialog = null
    _dialog_mode = ""
    _list = null
    _list_info = null
    _narrative_view = null


func open_native_dialogue(native_id: int) -> bool:
    # This is a catalog crow ID, never a live spawned-entity/network identity.
    if GameState.stage != GameState.Stage.OFFLINE:
        return false
    narrative_catalog.ensure_loaded()
    var original := narrative_catalog.dialogue_for_npc(native_id)
    if original.is_empty():
        return false
    return _show_native_dialogue(int(original.index), original.data, native_id)


func open_native_dialogue_definition(index: int) -> bool:
    if GameState.stage != GameState.Stage.OFFLINE:
        return false
    narrative_catalog.ensure_loaded()
    var data := narrative_catalog.document(NarrativeCatalog.DIALOGUES, index)
    if data.is_empty() or NarrativeCatalog.page(data, 1).get("cases", []).is_empty():
        return false
    return _show_native_dialogue(index, data)


func _show_native_dialogue(index: int, data: Dictionary, native_id: int = -1) -> bool:
    close_panel()
    _open_panel("Dialogue")
    var opened: bool = _narrative_view.open_document(index, data, native_id)
    if not opened:
        close_panel()
    return opened


func open_native_quest(native_id: int) -> bool:
    narrative_catalog.ensure_loaded()
    if narrative_catalog.native_index(NarrativeCatalog.QUESTS, native_id) < 0:
        return false
    if _dialog_mode != "Quests" or not is_instance_valid(_narrative_view):
        _open_panel("Quests")
    return _narrative_view.inspect_quest(native_id)


func _open_panel(mode: String) -> void:
    if _dialog != null and _dialog_mode == mode:
        close_panel()
        return
    close_panel()
    _dialog_mode = mode
    var panel_size := Vector2(430, 465) if mode == "Settings" else Vector2(430, 354)
    if mode in ["Character", "Inventory", "Skills"]:
        panel_size = Vector2(568, 544)
    if mode == "Map":
        panel_size = Vector2(568, 562)
    _dialog = _card(panel_size)
    _dialog.size = panel_size
    _dialog.resized.connect(_layout, CONNECT_DEFERRED)
    _dialog.minimum_size_changed.connect(_layout, CONNECT_DEFERRED)
    var body := _content(_dialog)
    var header := HBoxContainer.new()
    body.add_child(header)
    var caption := _label(mode.to_upper() + "   /   " + GameState.stage_name(), 17)
    caption.name = "DialogStageCaption"
    header.add_child(caption)
    var spacer := Control.new()
    spacer.size_flags_horizontal = Control.SIZE_EXPAND_FILL
    header.add_child(spacer)
    var dismiss := _button("Close ×")
    dismiss.pressed.connect(close_panel)
    header.add_child(dismiss)

    if mode == "Assets" or mode == "Controls":
        var search := LineEdit.new()
        search.placeholder_text = "Search imported assets..." if mode == "Assets" else "Search original control IDs..."
        search.text_changed.connect(_populate_list)
        body.add_child(search)
        _list = ItemList.new()
        _list.custom_minimum_size = Vector2(388, 198)
        _list.select_mode = ItemList.SELECT_SINGLE
        _list.item_selected.connect(_select_item)
        body.add_child(_list)
        _list_info = _label("Select a record to inspect. All imports are UNVERIFIED.", 11)
        _list_info.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
        body.add_child(_list_info)
        _populate_list("")
    elif mode == "Inventory":
        var inventory := InventoryPanel.new()
        inventory.name = "InventoryPanel"
        body.add_child(inventory)
        inventory.setup(_field, ui_state, self)
    elif mode == "Character":
        var character := CharacterPanel.new()
        character.name = "CharacterPanel"
        body.add_child(character)
        character.setup(_field, ui_state, self)
    elif mode == "Skills":
        var skills := SkillsPanel.new()
        skills.name = "SkillsPanel"
        body.add_child(skills)
        skills.setup(_field, ui_state, self)
    elif mode == "Map":
        var map_tabs := TabContainer.new()
        map_tabs.name = "MapTabs"
        map_tabs.custom_minimum_size = Vector2(536, 486)
        body.add_child(map_tabs)
        var navigation := VBoxContainer.new()
        navigation.name = "Navigation"
        navigation.add_theme_constant_override("separation", 7)
        map_tabs.add_child(navigation)
        var large := MAP_SCRIPT.new()
        if not _field.maps.is_empty():
            var destination := HBoxContainer.new()
            navigation.add_child(destination)
            var picker := OptionButton.new()
            picker.name = "WorldSelector"
            picker.size_flags_horizontal = Control.SIZE_EXPAND_FILL
            for index in _field.maps.size():
                picker.add_item(_map_name(index))
            picker.select(_field.map_index)
            picker.item_selected.connect(_travel)
            destination.add_child(picker)
            var travel := _button("Travel")
            travel.name = "TravelButton"
            travel.custom_minimum_size = Vector2(82, 32)
            travel.pressed.connect(func() -> void: _travel(picker.selected))
            destination.add_child(travel)
            _set_travel_enabled(_field.get("world_loading") != true)
        large.custom_minimum_size = Vector2(524, 364)
        large.size_flags_vertical = Control.SIZE_EXPAND_FILL
        navigation.add_child(large)
        large.configure(_field._region)
        large.set_actor_world_position(GameState.actor_position)
        GameState.position_changed.connect(large.set_actor_world_position)
        large.travel.connect(func(point: Vector3) -> void:
            if _field.navigate_to(point):
                close_panel()
        )
        navigation.add_child(_label("Select a walkable point to travel there.", 13))
        var catalog_browser := WorldCatalogBrowser.new()
        catalog_browser.name = "WorldCatalogBrowser"
        map_tabs.add_child(catalog_browser)
        map_tabs.set_tab_title(1, "World catalog")
        catalog_browser.setup(_field, self)
    elif mode == "Menu":
        for option in ["Character", "Inventory", "Quests", "Map", "Environment", "Settings", "Assets", "Controls"]:
            var item := _button(option)
            item.pressed.connect(_open_panel.bind(option))
            body.add_child(item)
    elif mode == "Environment":
        body.add_child(_label("Local lighting preview", 15))
        var readout := _label("", 14)
        body.add_child(readout)
        var hour := HSlider.new()
        hour.max_value = 24
        hour.step = 0.25
        hour.value = _field.hour
        body.add_child(hour)
        body.add_child(_label("Fog", 14))
        var fog := HSlider.new()
        fog.max_value = 1.0
        fog.step = 0.02
        fog.value = _field.mist
        body.add_child(fog)
        var change := func(_value: float) -> void:
            _field.set_lighting(hour.value, fog.value)
            readout.text = "%02d:%02d" % [int(hour.value) % 24, int(hour.value * 60) % 60]
        hour.value_changed.connect(change)
        fog.value_changed.connect(change)
        change.call(hour.value)
        var row := HBoxContainer.new()
        body.add_child(row)
        for entry in [["Dawn", 6.0], ["Day", 12.0], ["Dusk", 18.0], ["Night", 0.0]]:
            var preset := _button(entry[0])
            preset.custom_minimum_size = Vector2(91, 38)
            preset.pressed.connect(hour.set_value.bind(entry[1]))
            row.add_child(preset)
    elif mode == "Settings":
        body.add_child(_label("Display and audio preferences apply locally."))
        var music := _label("Master volume", 12)
        body.add_child(music)
        var slider := HSlider.new()
        slider.min_value = 0.0
        slider.max_value = 1.0
        slider.step = 0.01
        slider.value = db_to_linear(AudioServer.get_bus_volume_db(0))
        slider.value_changed.connect(_set_volume)
        body.add_child(slider)
        body.add_child(_label("OPTIONAL TCP PROBE — NO LOGIN OR GAME PACKETS", 11))
        var server_address := LineEdit.new()
        server_address.placeholder_text = "Disposable test server IP / hostname"
        server_address.text = "127.0.0.1"
        body.add_child(server_address)
        var port_input := LineEdit.new()
        port_input.placeholder_text = "Explicit test port"
        port_input.text = ""
        body.add_child(port_input)
        var connect_probe := _button("Read-only protocol header probe")
        connect_probe.pressed.connect(func() -> void:
            if not port_input.text.is_valid_int():
                notify("Enter a valid test port. This never authenticates.")
                return
            var port_number := int(port_input.text)
            var err: Error = NetworkClient.probe_transport(
                server_address.text.strip_edges(), port_number)
            if err == OK:
                notify("TCP probe only. No login or character access.")
            else:
                notify("TCP probe failed: error %d" % int(err))
        )
        body.add_child(connect_probe)
        var disconnect_probe := _button("Disconnect test probe")
        disconnect_probe.pressed.connect(NetworkClient.disconnect_transport)
        body.add_child(disconnect_probe)
    elif mode == "Quests":
        var browser := NarrativeBrowser.new()
        browser.name = "NarrativeBrowser"
        body.add_child(browser)
        browser.setup(narrative_catalog, self)
        _narrative_view = browser
    elif mode == "Dialogue":
        var dialogue := NativeDialoguePanel.new()
        dialogue.name = "NativeDialoguePanel"
        body.add_child(dialogue)
        dialogue.setup(narrative_catalog, self)
        _narrative_view = dialogue
    else:
        body.add_child(_label("Original ServerField connectivity is not implemented.", 12))
        body.add_child(_label("Party/chat/shops require protocol fixtures."))
    _layout()


func _set_volume(level: float) -> void:
    AudioServer.set_bus_volume_db(0, linear_to_db(maxf(0.001, level)))


func _populate_list(term: String) -> void:
    if _list == null:
        return
    _list.clear()
    var matching: int = 0
    if _dialog_mode == "Assets":
        for entry in AssetCatalog.assets:
            var path := str(entry.get("path", ""))
            if not path.to_lower().contains(term.to_lower()):
                continue
            _list.add_item(path.get_file())
            _list.set_item_metadata(_list.item_count - 1, path)
            matching += 1
            if matching >= 120:
                break
        _list_info.text = "%d displayed / %d staged assets (not validated)." % [
            matching, AssetCatalog.assets.size()]
    else:
        var keys: Array = AssetCatalog.ui_controls.keys()
        keys.sort()
        for raw in keys:
            var key := str(raw)
            if not key.to_lower().contains(term.to_lower()):
                continue
            _list.add_item(key)
            _list.set_item_metadata(_list.item_count - 1, key)
            matching += 1
            if matching >= 120:
                break
        _list_info.text = "%d displayed / %d recovered control IDs." % [
            matching, AssetCatalog.ui_controls.size()]


func _select_item(index: int) -> void:
    if _list == null:
        return
    var value := str(_list.get_item_metadata(index))
    if _dialog_mode == "Assets":
        var record := AssetCatalog.find_asset(value)
        _list_info.text = "Source: %s\nFormat: %s\nUnverified staged output" % [
            str(record.get("legacy_source_path", "")), str(record.get("format", ""))]
        if value.ends_with(".glb"):
            model_requested.emit(value)
    else:
        var info: Dictionary = AssetCatalog.ui_controls.get(value, {})
        var pos: Dictionary = info.get("position", {})
        var texture: Dictionary = info.get("texture", {})
        _list_info.text = "%s (%s)\nX/Y: %s/%s  W/H: %s/%s\nTexture: %s" % [
            str(info.get("source", "")), str(info.get("locale", "")),
            str(pos.get("x", 0)), str(pos.get("y", 0)),
            str(pos.get("w", 0)), str(pos.get("h", 0)),
            str(texture.get("name", "none"))]
