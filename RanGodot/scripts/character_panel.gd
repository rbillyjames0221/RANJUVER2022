extends TabContainer
## CharacterWindowMsg.cpp uses a request per plus button, with server-owned stats.
const Art := preload("res://scripts/ui_art.gd")
const Wardrobe := preload("res://scripts/wardrobe.gd")
const ATTRIBUTES := {"pow": [0, "Power"], "dex": [1, "Dexterity"],
    "spi": [2, "Spirit"], "str": [4, "Strength"], "sta": [5, "Stamina"]}
const DETAILS := {"level": "Level", "hp": "HP", "mp": "MP", "sp": "SP", "cp": "CP",
    "damage": "Damage", "defense": "Defense", "hit": "Accuracy", "avoid": "Evasion",
    "resist_fire": "Fire", "resist_cold": "Cold", "resist_electric": "Electric",
    "resist_poison": "Poison", "resist_spirit": "Spirit resistance",
    "school": "School", "department": "Department", "contribution": "Contribution"}
var state: RefCounted
var hud: CanvasLayer
var _status: Label
var _points: Label
var _values := {}
var _buttons := {}


func setup(field: Node, model: RefCounted, layer: CanvasLayer) -> void:
    state = model
    hud = layer
    custom_minimum_size = Vector2(536, 470)
    var page := VBoxContainer.new()
    page.name = "Statistics"
    page.add_theme_constant_override("separation", 12)
    add_child(page)
    _status = hud._label("", 13)
    page.add_child(_status)
    _points = hud._label("", 15)
    page.add_child(_points)
    var columns := HBoxContainer.new()
    columns.add_theme_constant_override("separation", 32)
    page.add_child(columns)
    var attributes := GridContainer.new()
    attributes.columns = 3
    attributes.add_theme_constant_override("h_separation", 14)
    attributes.add_theme_constant_override("v_separation", 14)
    columns.add_child(attributes)
    for key: String in ATTRIBUTES:
        var translated := AssetCatalog.legacy_text("CHARACTER_STAT_STATIC", int(ATTRIBUTES[key][0]))
        var label: Label = hud._label(str(ATTRIBUTES[key][1]) if translated == "CHARACTER_STAT_STATIC" else translated, 14)
        label.custom_minimum_size.x = 86
        attributes.add_child(label)
        var value: Label = hud._label("—", 15)
        value.name = "CHARACTER_%s_TEXT" % key.to_upper()
        value.custom_minimum_size.x = 40
        attributes.add_child(value)
        _values[key] = value
        var button := Button.new()
        button.name = "CHARACTER_%s_BUTTON" % key.to_upper()
        button.custom_minimum_size = Vector2(28, 28)
        button.text = "+" if AssetCatalog.icon(button.name) == null else ""
        button.add_theme_stylebox_override("normal", Art.style(button.name))
        button.add_theme_stylebox_override("hover", Art.style(button.name + "_F"))
        button.add_theme_stylebox_override("pressed", Art.style(button.name + "_F"))
        button.add_theme_stylebox_override("disabled", Art.style(button.name + "_DISABLE"))
        button.pressed.connect(_allocate.bind(key))
        attributes.add_child(button)
        _buttons[key] = button
    var statistics := GridContainer.new()
    statistics.columns = 2
    statistics.add_theme_constant_override("h_separation", 20)
    statistics.add_theme_constant_override("v_separation", 6)
    columns.add_child(statistics)
    for key: String in DETAILS:
        statistics.add_child(hud._label(str(DETAILS[key]), 13))
        var value: Label = hud._label("—", 13)
        value.custom_minimum_size.x = 76
        statistics.add_child(value)
        _values[key] = value
    var notice: Label = hud._label("Attribute points are spent only after the game session confirms the change.", 12)
    notice.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
    page.add_child(notice)
    if field.selected >= 0:
        var wardrobe := Wardrobe.new()
        wardrobe.name = "Equipment"
        add_child(wardrobe)
        set_tab_title(get_tab_count() - 1, "Appearance")
        wardrobe.setup(field, false)
    state.changed.connect(refresh)
    refresh()


func refresh() -> void:
    var data: Dictionary = state.stats()
    _status.text = "Connect to load your character statistics." if state.revision < 0 else str(data.get("name", "Character"))
    _points.text = "Attribute points: %s    Skill points: %s" % [Art.number(data.get("stat_points", "—")), Art.number(data.get("skill_points", "—"))]
    for key: String in _values:
        var value: Variant = data.get(key, "—")
        if key in ["hp", "mp", "sp", "cp"] and data.has("max_" + key):
            _values[key].text = "%s / %s" % [Art.number(value), Art.number(data["max_" + key])]
        else:
            _values[key].text = Art.number(value)
    for key: String in _buttons:
        _buttons[key].disabled = not state.command_available("allocate_stat") or int(data.get("stat_points", 0)) <= 0
        _buttons[key].tooltip_text = "Add one point to " + str(ATTRIBUTES[key][1]) if not _buttons[key].disabled else "Requires an available attribute point and a connected game session"


func _allocate(key: String) -> void:
    if not state.request_command("allocate_stat", {"stat": key}):
        hud.notify(state.last_error)
