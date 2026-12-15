extends TabContainer
## Original 6-column inventory, wearer slot mapping, and a separate asset catalog.
const Art := preload("res://scripts/ui_art.gd")
const Slot := preload("res://scripts/ui_item_slot.gd")
const Wardrobe := preload("res://scripts/wardrobe.gd")
const CELL := 36
const BROWSE_PAGE := 60
var state: RefCounted
var hud: CanvasLayer
var field: Node
var page := 0
var selected_instance := ""
var _bag_grid: Control
var _cells: Array[Button] = []
var _items: Array[Button] = []
var _wear: Array[Button] = []
var _pages: Array[Button] = []
var _money: Label
var _status: Label
var _detail: RichTextLabel
var _use: Button
var _equip: Button
var _sort: Button
var _search: LineEdit
var _categories: OptionButton
var _catalog_list: ItemList
var _catalog_detail: RichTextLabel
var _catalog_count: Label
var _previous: Button
var _next: Button
var _browse_offset := 0
var _browse_total := 0
var _catalog_signature := -1


func setup(client: Node, model: RefCounted, layer: CanvasLayer) -> void:
    field = client
    state = model
    hud = layer
    custom_minimum_size = Vector2(536, 470)
    size_flags_horizontal = SIZE_EXPAND_FILL
    size_flags_vertical = SIZE_EXPAND_FILL
    _make_bag()
    _make_catalog()
    if field.selected >= 0:
        var wardrobe := Wardrobe.new()
        wardrobe.name = "Equipment"
        add_child(wardrobe)
        set_tab_title(get_tab_count() - 1, "Try on")
        wardrobe.setup(field, true)
    state.changed.connect(refresh)
    refresh()


func _make_bag() -> void:
    var bag := VBoxContainer.new()
    bag.name = "Bag"
    bag.add_theme_constant_override("separation", 8)
    add_child(bag)
    _status = hud._label("", 12)
    bag.add_child(_status)
    var columns := HBoxContainer.new()
    columns.add_theme_constant_override("separation", 18)
    bag.add_child(columns)
    var left := VBoxContainer.new()
    columns.add_child(left)
    var pages := HBoxContainer.new()
    left.add_child(pages)
    for index in 5:
        var button := Button.new()
        button.name = "INVENTORY_BUTTON%d" % index
        button.text = str(index + 1)
        button.custom_minimum_size = Vector2(40, 24)
        button.toggle_mode = true
        button.add_theme_stylebox_override("normal", Art.style(button.name))
        button.add_theme_stylebox_override("pressed", Art.style(button.name + "_F"))
        button.disabled = index >= ceili(float(state.MAX_ROWS) / state.PAGE_ROWS)
        button.tooltip_text = "Rows %d–%d" % [index * state.PAGE_ROWS + 1, (index + 1) * state.PAGE_ROWS]
        if button.disabled:
            button.tooltip_text = "Unavailable in this client inventory format"
        button.pressed.connect(_select_page.bind(index))
        pages.add_child(button)
        _pages.append(button)
    _bag_grid = Control.new()
    _bag_grid.custom_minimum_size = Vector2(state.COLUMNS * CELL, state.PAGE_ROWS * CELL)
    _bag_grid.clip_contents = true
    left.add_child(_bag_grid)
    for y in state.PAGE_ROWS:
        for x in state.COLUMNS:
            var button := Slot.new()
            button.name = "InventoryCell_%d_%d" % [x, y]
            button.position = Vector2(x, y) * CELL
            button.size = Vector2.ONE * (CELL - 1)
            button.add_theme_stylebox_override("normal", Art.style("INVENTORY_WEAR_ITEM_IMAGE0"))
            button.add_theme_stylebox_override("disabled", Art.style("ITEM_SLOT_BLOCK"))
            button.add_theme_stylebox_override("hover", Art.style("ITEM_MOUSE_OVER"))
            button.selected.connect(_select_instance)
            button.rejected.connect(hud.notify)
            _bag_grid.add_child(button)
            _cells.append(button)
    _money = hud._label("Gold  —", 13)
    _money.name = "INVENTORY_MONEY_TEXT"
    left.add_child(_money)
    var right := VBoxContainer.new()
    right.custom_minimum_size.x = 284
    right.add_theme_constant_override("separation", 8)
    columns.add_child(right)
    right.add_child(hud._label("Equipment", 14))
    var wearer := Control.new()
    wearer.custom_minimum_size = Vector2(225, 158)
    right.add_child(wearer)
    for image_index in state.WEAR_IMAGE_SLOTS.size():
        var slot_id: int = state.WEAR_IMAGE_SLOTS[image_index]
        var id := "INVENTORY_WEAR_ITEM_IMAGE%d" % image_index
        var record: Dictionary = AssetCatalog.ui_controls.get(id, {})
        var position_data: Dictionary = record.get("position", {})
        var button := Slot.new()
        button.name = id
        button.position = Vector2(float(position_data.get("x", (image_index % 6) * CELL)), float(position_data.get("y", (image_index / 6) * CELL)))
        button.size = Vector2(35, 35)
        button.set_meta("native_slot", slot_id)
        button.add_theme_stylebox_override("normal", Art.style(id))
        button.add_theme_stylebox_override("hover", Art.style("INVENTORY_WEAR_OVER_IMAGE%d" % image_index))
        button.selected.connect(_select_instance)
        button.rejected.connect(hud.notify)
        wearer.add_child(button)
        _wear.append(button)
    _detail = RichTextLabel.new()
    _detail.custom_minimum_size = Vector2(264, 148)
    _detail.size_flags_vertical = SIZE_EXPAND_FILL
    _detail.add_theme_font_size_override("normal_font_size", 13)
    _detail.text = "Select an item to view its details."
    right.add_child(_detail)
    var actions := HBoxContainer.new()
    right.add_child(actions)
    _use = hud._button("Use")
    _use.custom_minimum_size = Vector2(76, 32)
    _use.pressed.connect(_request_use)
    actions.add_child(_use)
    _equip = hud._button("Equip")
    _equip.custom_minimum_size = Vector2(76, 32)
    _equip.pressed.connect(_request_equip)
    actions.add_child(_equip)
    _sort = hud._button("Sort")
    _sort.custom_minimum_size = Vector2(76, 32)
    _sort.pressed.connect(func() -> void:
        if not state.request_command("sort_inventory"):
            hud.notify(state.last_error))
    actions.add_child(_sort)


func _make_catalog() -> void:
    var catalog := VBoxContainer.new()
    catalog.name = "Browse items"
    catalog.add_theme_constant_override("separation", 8)
    add_child(catalog)
    catalog.add_child(hud._label("Original item catalog  •  Preview only", 13))
    var filter := HBoxContainer.new()
    catalog.add_child(filter)
    _search = LineEdit.new()
    _search.name = "ItemSearch"
    _search.placeholder_text = "Search names, descriptions, or item IDs"
    _search.size_flags_horizontal = SIZE_EXPAND_FILL
    _search.text_changed.connect(_search_changed)
    filter.add_child(_search)
    _categories = OptionButton.new()
    _categories.custom_minimum_size.x = 130
    _categories.item_selected.connect(func(_index: int) -> void: _search_changed(_search.text))
    filter.add_child(_categories)
    var columns := HBoxContainer.new()
    columns.size_flags_vertical = SIZE_EXPAND_FILL
    columns.add_theme_constant_override("separation", 12)
    catalog.add_child(columns)
    _catalog_list = ItemList.new()
    _catalog_list.name = "OriginalItems"
    _catalog_list.custom_minimum_size = Vector2(284, 330)
    _catalog_list.size_flags_vertical = SIZE_EXPAND_FILL
    _catalog_list.fixed_icon_size = Vector2i(35, 35)
    _catalog_list.max_text_lines = 2
    _catalog_list.item_selected.connect(_select_catalog)
    columns.add_child(_catalog_list)
    _catalog_detail = RichTextLabel.new()
    _catalog_detail.custom_minimum_size = Vector2(230, 330)
    _catalog_detail.size_flags_horizontal = SIZE_EXPAND_FILL
    _catalog_detail.add_theme_font_size_override("normal_font_size", 13)
    columns.add_child(_catalog_detail)
    var navigation := HBoxContainer.new()
    catalog.add_child(navigation)
    _previous = hud._button("‹ Previous")
    _previous.custom_minimum_size = Vector2(100, 32)
    _previous.pressed.connect(_browse_page.bind(-1))
    navigation.add_child(_previous)
    _catalog_count = hud._label("", 12)
    _catalog_count.size_flags_horizontal = SIZE_EXPAND_FILL
    _catalog_count.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
    navigation.add_child(_catalog_count)
    _next = hud._button("Next ›")
    _next.custom_minimum_size = Vector2(100, 32)
    _next.pressed.connect(_browse_page.bind(1))
    navigation.add_child(_next)


func refresh() -> void:
    if _bag_grid == null:
        return
    _status.text = "Connect to load your inventory." if state.revision < 0 else "%d items  •  %d unlocked rows" % [state.inventory().size(), state.unlocked_rows]
    _money.text = "Gold  " + str(state.stats().get("money", "—"))
    for index in _pages.size():
        _pages[index].set_pressed_no_signal(index == page)
    for index in _cells.size():
        _cells[index].bind(state, {}, Vector2i(index % state.COLUMNS, page * state.PAGE_ROWS + index / state.COLUMNS))
    for button: Button in _items:
        button.hide()
        button.queue_free()
    _items.clear()
    for row: Dictionary in state.inventory():
        var relative_y: int = row.y - page * state.PAGE_ROWS
        if relative_y >= state.PAGE_ROWS or relative_y + row.height <= 0:
            continue
        var button := Slot.new()
        button.position = Vector2(row.x * CELL, relative_y * CELL)
        button.size = Vector2(row.width * CELL - 1, row.height * CELL - 1)
        button.add_theme_stylebox_override("normal", Art.style("INVENTORY_WEAR_ITEM_IMAGE0", Color("2b3d50")))
        button.add_theme_stylebox_override("hover", Art.style("ITEM_MOUSE_OVER"))
        button.add_theme_constant_override("icon_max_width", mini(row.width * CELL - 4, row.height * CELL - 4))
        button.selected.connect(_select_instance)
        button.rejected.connect(hud.notify)
        _bag_grid.add_child(button)
        button.bind(state, row, Vector2i(row.x, row.y))
        _items.append(button)
    for button: Button in _wear:
        var slot: int = button.get_meta("native_slot")
        button.bind(state, state.equipped(slot), Vector2i(-1, -1), slot)
    if state.item(selected_instance).is_empty():
        selected_instance = ""
    _select_instance(selected_instance)
    _sort.disabled = not state.command_available("sort_inventory")
    _sort.tooltip_text = "Sort your inventory" if not _sort.disabled else "Available in a connected game session"
    if _catalog_signature != state.catalog_count():
        _catalog_signature = state.catalog_count()
        _categories.clear()
        _categories.add_item("All categories")
        for category: String in state.categories():
            _categories.add_item(category)
        _search_changed(_search.text)


func _select_page(index: int) -> void:
    if index < 0 or index * state.PAGE_ROWS >= state.MAX_ROWS:
        return
    page = index
    refresh()


func _select_instance(instance_id: String) -> void:
    selected_instance = instance_id
    var row: Dictionary = state.describe(instance_id)
    _detail.text = Art.item_text(row) if not row.is_empty() else "Select an item to view its details.\n\nDrag an item to move it or to an equipment slot. Changes are confirmed by the game session."
    for button: Button in _items + _wear:
        button.set_selected(not instance_id.is_empty() and button.instance_id == instance_id)
    _use.disabled = row.is_empty() or row.has("slot") or not bool(row.get("usable", false)) or not state.command_available("use_item")
    _equip.disabled = row.is_empty() or row.has("slot") or row.get("equip_slots", []).is_empty() or not state.command_available("equip_item")
    _use.tooltip_text = "Use the selected item" if not _use.disabled else "Select a usable item in a connected game session"
    _equip.tooltip_text = "Wear the selected item" if not _equip.disabled else "Select wearable equipment in a connected game session"


func _request_use() -> void:
    if not state.request_command("use_item", {"instance_id": selected_instance}):
        hud.notify(state.last_error)


func _request_equip() -> void:
    var row: Dictionary = state.describe(selected_instance)
    for slot: Variant in row.get("equip_slots", []):
        if state.can_equip(selected_instance, int(slot)):
            if not state.request_command("equip_item", {"instance_id": selected_instance, "slot": int(slot)}):
                hud.notify(state.last_error)
            return
    hud.notify("This item does not meet the equipment requirements.")


func _search_changed(_term: String) -> void:
    _browse_offset = 0
    _refresh_catalog()


func _browse_page(direction: int) -> void:
    _browse_offset = clampi(_browse_offset + direction * BROWSE_PAGE, 0, maxi(0, _browse_total - 1))
    _refresh_catalog()


func _refresh_catalog() -> void:
    var category := "" if _categories.selected <= 0 else _categories.get_item_text(_categories.selected)
    var results: Dictionary = state.browse(_search.text, category, _browse_offset, BROWSE_PAGE)
    _browse_total = int(results.total)
    _catalog_list.clear()
    for row: Dictionary in results.items:
        var index := _catalog_list.add_item(str(row.name), Art.item_icon(row))
        _catalog_list.set_item_metadata(index, int(row.native_id))
        _catalog_list.set_item_tooltip(index, Art.item_text(row))
    _previous.disabled = _browse_offset == 0
    _next.disabled = _browse_offset + BROWSE_PAGE >= _browse_total
    _catalog_count.text = "%d–%d of %d" % [0 if _browse_total == 0 else _browse_offset + 1, mini(_browse_total, _browse_offset + BROWSE_PAGE), _browse_total]
    if _catalog_list.item_count > 0:
        _catalog_list.select(0)
        _select_catalog(0)
    else:
        _catalog_detail.text = "No matching items." if state.catalog_count() > 0 else state.catalog_error


func _select_catalog(index: int) -> void:
    if index < 0 or index >= _catalog_list.item_count:
        return
    var row: Dictionary = state.catalog_entry(int(_catalog_list.get_item_metadata(index)))
    _catalog_detail.text = Art.item_text(row) + "\n\nOriginal ID: %d" % int(row.native_id)
    var slots := PackedStringArray()
    for slot: Variant in row.get("equip_slots", []):
        slots.append(state.SLOT_NAMES.get(int(slot), str(slot)))
    if not slots.is_empty():
        _catalog_detail.text += "\nWear: " + ", ".join(slots)
    _catalog_detail.text += "\n\nCatalog preview does not add this item to your inventory."
