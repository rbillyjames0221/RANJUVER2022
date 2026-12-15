extends RefCounted
## Presentation state for native client windows. It never grants or moves items.
## Grid constants: GLInventory.h; equipment slots: GLItemDef.h (EMSLOT).
signal changed
signal command_requested(action: String, payload: Dictionary)

const COLUMNS := 6
const MAX_ROWS := 30
const DEFAULT_ROWS := 4
const PAGE_ROWS := 10
const SLOT_NAMES := {
    0: "Head", 1: "Upper body", 2: "Lower body", 3: "Hands", 4: "Feet",
    5: "Right weapon", 6: "Left weapon", 7: "Neck", 8: "Wrist",
    9: "Right ring", 10: "Left ring", 11: "Right weapon II", 12: "Left weapon II",
    13: "Vehicle", 14: "Wing", 15: "Belt", 16: "Right earring", 17: "Left earring",
    18: "Accessory", 19: "Held item"
}
const WEAR_IMAGE_SLOTS := [0, 7, 1, 6, 8, 3, 2, 10, 5, 4, 9, 13]
const COMMANDS := ["move_item", "equip_item", "unequip_item", "use_item",
    "split_item", "sort_inventory", "allocate_stat", "learn_skill", "use_skill"]

var revision := -1
var unlocked_rows := DEFAULT_ROWS
var last_error := ""
var catalog_error := ""
var skill_catalog_error := ""
var _inventory: Array[Dictionary] = []
var _equipment: Array[Dictionary] = []
var _skills: Array[Dictionary] = []
var _stats: Dictionary = {}
var _catalog: Dictionary = {}
var _catalog_order: Array[int] = []
var _skill_catalog: Dictionary = {}
var _skill_catalog_order: Array[int] = []
var _sink: Callable
var _capabilities: Array[String] = []


func load_catalog(path: String = "res://generated/items.json") -> bool:
    if not FileAccess.file_exists(path):
        catalog_error = "Original item catalog is not installed."
        return false
    var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(path))
    if not parsed is Dictionary or not parsed.get("items") is Array:
        catalog_error = "Original item catalog is invalid."
        return false
    return set_catalog(parsed.items)


func set_catalog(entries: Array) -> bool:
    var candidate := {}
    var order: Array[int] = []
    for raw: Variant in entries:
        if not raw is Dictionary or not _integer(raw.get("native_id"), 0, 4294967295):
            catalog_error = "An item definition has no valid native ID."
            return false
        var id := int(raw.native_id)
        # Item.dat starts with an explicit non-item header record.
        if id == 0 and raw.get("width") == 0 and raw.get("height") == 0:
            continue
        if candidate.has(id):
            catalog_error = "Duplicate item definition %d." % id
            return false
        var row: Dictionary = raw.duplicate(true)
        if not _integer(row.get("width", 1), 1, COLUMNS) or not _integer(row.get("height", 1), 1, MAX_ROWS):
            catalog_error = "Item %d has an invalid footprint." % id
            return false
        if not row.get("equip_slots", []) is Array:
            catalog_error = "Item %d has an invalid equipment mapping." % id
            return false
        for slot: Variant in row.get("equip_slots", []):
            if not _integer(slot, 0, 19):
                catalog_error = "Item %d has an invalid equipment slot." % id
                return false
        row.native_id = id
        row.width = int(row.get("width", 1))
        row.height = int(row.get("height", 1))
        row.name = str(row.get("name", "Item %d" % id))
        row.description = str(row.get("description", ""))
        row["_search"] = (row.name + " " + row.description + " " + str(id)).to_lower()
        candidate[id] = row
        order.append(id)
    _catalog = candidate
    _catalog_order = order
    catalog_error = ""
    changed.emit()
    return true


func catalog_count() -> int:
    return _catalog_order.size()


func catalog_entry(native_id: int) -> Dictionary:
    return _catalog.get(native_id, {}).duplicate(true)


func browse(term: String = "", category: String = "", offset: int = 0, limit: int = 60) -> Dictionary:
    var matches: Array[Dictionary] = []
    var total := 0
    var query := term.strip_edges().to_lower()
    for id: int in _catalog_order:
        var row: Dictionary = _catalog[id]
        if not query.is_empty() and not String(row._search).contains(query):
            continue
        if not category.is_empty() and str(row.get("category", "")) != category:
            continue
        if total >= maxi(0, offset) and matches.size() < clampi(limit, 1, 120):
            matches.append(row.duplicate(true))
        total += 1
    return {"items": matches, "total": total}


func categories() -> Array[String]:
    var result: Array[String] = []
    for id: int in _catalog_order:
        var category := str(_catalog[id].get("category", ""))
        if not category.is_empty() and category not in result:
            result.append(category)
    result.sort()
    return result


func load_skill_catalog(path: String = "res://generated/skills.json") -> bool:
    if not FileAccess.file_exists(path):
        skill_catalog_error = "Original skill catalog is not installed."
        return false
    var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(path))
    if not parsed is Dictionary or not parsed.get("skills") is Array:
        skill_catalog_error = "Original skill catalog is invalid."
        return false
    return set_skill_catalog(parsed.skills)


func set_skill_catalog(entries: Array) -> bool:
    var candidate := {}
    var order: Array[int] = []
    for raw: Variant in entries:
        if not raw is Dictionary or not _integer(raw.get("native_id"), 0, 4294967295):
            skill_catalog_error = "A skill definition has no valid native ID."
            return false
        var id := int(raw.native_id)
        if candidate.has(id) or not _integer(raw.get("max_level", 1), 0, 65535):
            skill_catalog_error = "A skill definition has a duplicate ID or invalid level."
            return false
        if not raw.get("levels", []) is Array:
            skill_catalog_error = "Skill levels have an invalid format."
            return false
        var row: Dictionary = raw.duplicate(true)
        row.native_id = id
        row.name = str(row.get("name", "Skill %d" % id))
        row.description = str(row.get("description", ""))
        row["_search"] = (row.name + " " + row.description + " " + str(id)).to_lower()
        candidate[id] = row
        order.append(id)
    _skill_catalog = candidate
    _skill_catalog_order = order
    skill_catalog_error = ""
    changed.emit()
    return true


func skill_catalog_count() -> int:
    return _skill_catalog_order.size()


func skill_definition(native_id: int) -> Dictionary:
    return _skill_catalog.get(native_id, {}).duplicate(true)


func browse_skills(term: String = "", offset: int = 0, limit: int = 60) -> Dictionary:
    var matches: Array[Dictionary] = []
    var total := 0
    var query := term.strip_edges().to_lower()
    for id: int in _skill_catalog_order:
        var row: Dictionary = _skill_catalog[id]
        if not query.is_empty() and not String(row._search).contains(query):
            continue
        if total >= maxi(0, offset) and matches.size() < clampi(limit, 1, 120):
            matches.append(row.duplicate(true))
        total += 1
    return {"items": matches, "total": total}


func reset() -> void:
    revision = -1
    unlocked_rows = DEFAULT_ROWS
    _inventory.clear()
    _equipment.clear()
    _skills.clear()
    _stats.clear()
    _sink = Callable()
    _capabilities.clear()
    last_error = ""
    changed.emit()


func apply_snapshot(data: Dictionary, incoming_revision: int) -> bool:
    last_error = ""
    if incoming_revision < 0 or incoming_revision <= revision:
        return _reject("Stale UI snapshot.")
    var rows: Variant = data.get("unlocked_rows", unlocked_rows)
    if not _integer(rows, 0, MAX_ROWS):
        return _reject("Inventory capacity is outside the native grid.")
    var bag: Variant = data.get("inventory", _inventory)
    var worn: Variant = data.get("equipment", _equipment)
    var skill_rows: Variant = data.get("skills", _skills)
    var stats_data: Variant = data.get("stats", _stats)
    if not bag is Array or not worn is Array or not skill_rows is Array or not stats_data is Dictionary:
        return _reject("UI collections have invalid types.")
    if bag.size() > COLUMNS * MAX_ROWS or worn.size() > 20 or skill_rows.size() > 4096:
        return _reject("UI collections exceed native capacity.")
    var seen := {}
    var occupied := {}
    var slots := {}
    var inventory: Array[Dictionary] = []
    var equipment: Array[Dictionary] = []
    var skills: Array[Dictionary] = []
    for raw: Variant in bag:
        var row := _item(raw, seen)
        if row.is_empty():
            return false
        if not _integer(row.get("x"), 0, COLUMNS - 1) or not _integer(row.get("y"), 0, MAX_ROWS - 1):
            return _reject("An inventory item has no valid grid position.")
        row.x = int(row.x)
        row.y = int(row.y)
        if row.x + row.width > COLUMNS or row.y + row.height > int(rows):
            return _reject("An inventory item exceeds unlocked capacity.")
        for y: int in range(row.y, row.y + row.height):
            for x: int in range(row.x, row.x + row.width):
                var cell := Vector2i(x, y)
                if occupied.has(cell):
                    return _reject("Inventory item footprints overlap.")
                occupied[cell] = row.instance_id
        inventory.append(row)
    for raw: Variant in worn:
        var row := _item(raw, seen)
        if row.is_empty():
            return false
        if not _integer(row.get("slot"), 0, 19) or slots.has(int(row.slot)):
            return _reject("Equipment slots are invalid or duplicated.")
        row.slot = int(row.slot)
        var defined_slots: Array = _catalog.get(row.native_id, {}).get("equip_slots", [])
        if not defined_slots.is_empty() and row.slot not in defined_slots:
            return _reject("Equipment does not match its native slot.")
        slots[row.slot] = row.instance_id
        equipment.append(row)
    var skill_ids := {}
    for raw: Variant in skill_rows:
        if not raw is Dictionary or not _integer(raw.get("native_id"), 0, 4294967295):
            return _reject("A skill has no valid native ID.")
        var row: Dictionary = raw.duplicate(true)
        row.native_id = int(row.native_id)
        var skill_definition_data: Dictionary = _skill_catalog.get(row.native_id, {})
        row.max_level = row.get("max_level", skill_definition_data.get("max_level", 1))
        row.hidden_until_learned = row.get("hidden_until_learned", skill_definition_data.get("learn_view", false))
        if skill_ids.has(row.native_id):
            return _reject("Duplicate skill IDs.")
        if not _integer(row.get("level", 0), 0, 65535) or not _integer(row.get("max_level", 1), 1, 65535):
            return _reject("A skill has an invalid level.")
        if int(row.get("level", 0)) > int(row.get("max_level", 1)):
            return _reject("A skill exceeds its maximum level.")
        if not _integer(row.get("required_level", 0), 0, 65535) or not _integer(row.get("category", 0), 0, 3):
            return _reject("A skill has invalid requirements or category.")
        if not row.get("learned", int(row.get("level", 0)) > 0) is bool:
            return _reject("A skill has invalid learned state.")
        row.level = int(row.get("level", 0))
        row.max_level = int(row.get("max_level", 1))
        row.category = int(row.get("category", 0))
        row.required_level = int(row.get("required_level", 0))
        row.learned = bool(row.get("learned", row.level > 0))
        if row.learned != (row.level > 0):
            return _reject("A skill level contradicts its learned state.")
        if not row.get("hidden_until_learned", false) is bool:
            return _reject("A skill visibility flag is invalid.")
        row.name = str(row.get("name", _skill_catalog.get(row.native_id, {}).get("name", "Skill %d" % row.native_id)))
        skill_ids[row.native_id] = true
        skills.append(row)
    for key: Variant in stats_data:
        if not key is String or key.length() > 64:
            return _reject("Character stat names are invalid.")
        var value: Variant = stats_data[key]
        if value is int or value is float:
            if not is_finite(float(value)) or float(value) < 0:
                return _reject("Character stats must be finite and nonnegative.")
        elif not value is String or value.length() > 256:
            return _reject("Character stats have invalid values.")
    _inventory = inventory
    _equipment = equipment
    _skills = skills
    _stats = stats_data.duplicate(true)
    unlocked_rows = int(rows)
    revision = incoming_revision
    changed.emit()
    return true


func _item(raw: Variant, seen: Dictionary) -> Dictionary:
    if not raw is Dictionary or not raw.get("instance_id") is String or raw.instance_id.is_empty() or raw.instance_id.length() > 128:
        _reject("An item has no valid instance identity.")
        return {}
    if seen.has(raw.instance_id) or not _integer(raw.get("native_id"), 0, 4294967295):
        _reject("Item identities are duplicated or invalid.")
        return {}
    var row: Dictionary = raw.duplicate(true)
    row.native_id = int(row.native_id)
    var definition: Dictionary = _catalog.get(row.native_id, {})
    var width: Variant = row.get("width", definition.get("width", 1))
    var height: Variant = row.get("height", definition.get("height", 1))
    if not _integer(width, 1, COLUMNS) or not _integer(height, 1, MAX_ROWS) or not _integer(row.get("count", 1), 1, 2147483647):
        _reject("An item has an invalid footprint or stack count.")
        return {}
    if not definition.is_empty() and (int(width) != definition.width or int(height) != definition.height):
        _reject("An item footprint differs from its original definition.")
        return {}
    row.width = int(width)
    row.height = int(height)
    row.count = int(row.get("count", 1))
    seen[row.instance_id] = true
    return row


func inventory() -> Array[Dictionary]:
    return _inventory.duplicate(true)


func equipment() -> Array[Dictionary]:
    return _equipment.duplicate(true)


func skills(category: int = -1) -> Array[Dictionary]:
    var result: Array[Dictionary] = []
    for row: Dictionary in _skills:
        if category >= 0 and row.category != category:
            continue
        if row.get("hidden_until_learned", false) and not row.learned:
            continue
        var display := skill_definition(row.native_id)
        display.merge(row, true)
        result.append(display)
    return result


func stats() -> Dictionary:
    return _stats.duplicate(true)


func item(instance_id: String) -> Dictionary:
    for row: Dictionary in _inventory + _equipment:
        if row.instance_id == instance_id:
            return row.duplicate(true)
    return {}


func item_at(x: int, y: int) -> Dictionary:
    for row: Dictionary in _inventory:
        if x >= row.x and x < row.x + row.width and y >= row.y and y < row.y + row.height:
            return row.duplicate(true)
    return {}


func equipped(slot: int) -> Dictionary:
    for row: Dictionary in _equipment:
        if row.slot == slot:
            return row.duplicate(true)
    return {}


func describe(instance_id: String) -> Dictionary:
    var row := item(instance_id)
    if row.is_empty():
        return {}
    var definition := catalog_entry(row.native_id)
    definition.merge(row, true)
    return definition


func can_place(instance_id: String, x: int, y: int) -> bool:
    var row := item(instance_id)
    if row.is_empty() or x < 0 or y < 0 or x + row.width > COLUMNS or y + row.height > unlocked_rows:
        return false
    for gy: int in range(y, y + row.height):
        for gx: int in range(x, x + row.width):
            var other := item_at(gx, gy)
            if not other.is_empty() and other.instance_id != instance_id:
                return false
    return true


func can_equip(instance_id: String, slot: int) -> bool:
    var row := item(instance_id)
    if row.is_empty() or row.has("slot"):
        return false
    var definition := catalog_entry(row.native_id)
    # Missing suitability metadata must never make every slot available.
    if slot not in definition.get("equip_slots", []):
        return false
    if int(definition.get("item_type", 0)) >= 85 or not bool(definition.get("enabled", true)):
        return false
    var level := int(_stats.get("level", 0))
    if level < int(definition.get("min_level", 0)) or (int(definition.get("max_level", 0)) > 0 and level > int(definition.max_level)):
        return false
    var required: Dictionary = definition.get("required_stats", {})
    for pair: Array in [["power", "pow"], ["dexterity", "dex"], ["spirit", "spi"], ["strength", "str"], ["stamina", "sta"], ["intelligence", "int"]]:
        if int(_stats.get(pair[1], 0)) < int(required.get(pair[0], 0)):
            return false
    for key: String in ["class_mask", "school_mask"]:
        var mask := int(definition.get(key, 0))
        if definition.has(key) and (int(_stats.get(key, 0)) & mask) == 0:
            return false
    for pair: Array in [["required_pa", "pa"], ["required_sa", "sa"]]:
        if int(_stats.get(pair[1], 0)) < int(definition.get(pair[0], 0)):
            return false
    for pair: Array in [["required_activity", "activity"], ["required_contribution", "contribution"]]:
        if int(_stats.get(pair[1], 0)) < int(definition.get(pair[0], 0)):
            return false
    var user_num := int(definition.get("required_user_num", 0))
    if user_num != 0 and int(_stats.get("user_num", 0)) != user_num:
        return false
    # GLogixExPC::ACCEPT_ITEM compares GETBRIGHT unless EMBRIGHT::BRIGHT_BOTH (2).
    var alignment := int(definition.get("required_alignment", 2))
    if alignment != 2 and int(_stats.get("alignment", -1)) != alignment:
        return false
    return true


func is_active_skill(native_id: int) -> bool:
    for row: Dictionary in _skills:
        if row.native_id == native_id:
            # CSkillSlot::TranslateUIMessage excludes EMROLE_PASSIVE (1).
            var role := int(_skill_catalog.get(native_id, {}).get("role", row.get("role", 0)))
            return row.learned and role == 0
    return false


func can_learn_skill(native_id: int) -> bool:
    for row: Dictionary in _skills:
        if row.native_id != native_id:
            continue
        if row.level >= row.max_level or row.level >= 9:
            return false
        var definition: Dictionary = _skill_catalog.get(native_id, {})
        if row.level >= int(definition.get("max_level", row.max_level)):
            return false
        var learning: Dictionary = definition.get("learn", {})
        var steps: Array = learning.get("levels", [])
        var requirements: Dictionary = {"min_level": row.required_level, "skill_points": 1}
        if not steps.is_empty():
            if row.level >= steps.size():
                return false
            requirements = steps[row.level]
        if int(_stats.get("level", 0)) < int(requirements.get("min_level", 0)) or int(_stats.get("skill_points", 0)) < int(requirements.get("skill_points", 0)):
            return false
        for pair: Array in [["power", "pow"], ["dexterity", "dex"], ["spirit", "spi"], ["strength", "str"], ["stamina", "sta"], ["intelligence", "int"]]:
            if int(_stats.get(pair[1], 0)) < int(requirements.get("required_stats", {}).get(pair[0], 0)):
                return false
        if learning.has("class_mask") and (int(_stats.get("class_mask", 0)) & int(learning.class_mask)) == 0:
            return false
        var alignment := int(learning.get("alignment", 2))
        if alignment != 2 and int(_stats.get("alignment", -1)) != alignment:
            return false
        var previous_id := int(learning.get("prerequisite", 4294967295))
        if previous_id != 4294967295:
            var prerequisite_met := false
            for previous: Dictionary in _skills:
                # CHECKLEARNABLE_SKILL/ISLEARNED_SKILL compare native zero-based
                # wLevel against dwSKILL_LVL; presentation levels are one-based.
                if previous.native_id == previous_id and previous.learned and previous.level > int(requirements.get("prerequisite_level", 0)):
                    prerequisite_met = true
            if not prerequisite_met:
                return false
        return true
    return false


func set_command_sink(sink: Callable, supported: Array) -> void:
    _sink = sink
    _capabilities.clear()
    if sink.is_valid():
        for action: Variant in supported:
            if action is String and action in COMMANDS:
                _capabilities.append(action)
    changed.emit()


func command_available(action: String) -> bool:
    return _sink.is_valid() and action in _capabilities and revision >= 0


func request_command(action: String, payload: Dictionary = {}) -> bool:
    last_error = ""
    if not command_available(action):
        return _reject("This action requires a connected game session.")
    var row := item(str(payload.get("instance_id", "")))
    match action:
        "move_item", "unequip_item":
            if row.is_empty() or (action == "move_item" and row.has("slot")) or (action == "unequip_item" and not row.has("slot")):
                return _reject("The selected item is no longer available.")
            if not _integer(payload.get("x"), 0, COLUMNS - 1) or not _integer(payload.get("y"), 0, MAX_ROWS - 1) or not can_place(row.instance_id, int(payload.x), int(payload.y)):
                return _reject("The item does not fit in that position.")
        "equip_item":
            if not _integer(payload.get("slot"), 0, 19) or not can_equip(str(payload.get("instance_id", "")), int(payload.slot)):
                return _reject("The item cannot be worn in that slot.")
        "use_item":
            if row.is_empty() or row.has("slot"):
                return _reject("The selected item is not in the inventory.")
            if not bool(catalog_entry(row.native_id).get("usable", false)):
                return _reject("This item has no supported use action.")
        "split_item":
            if row.is_empty() or row.has("slot") or not _integer(payload.get("count"), 1, int(row.get("count", 1)) - 1):
                return _reject("The split count must leave items in the original stack.")
            if not _integer(payload.get("x"), 0, COLUMNS - 1) or not _integer(payload.get("y"), 0, MAX_ROWS - 1):
                return _reject("The split destination is invalid.")
            # A split cannot reuse its source cells, unlike a move.
            if not can_place(row.instance_id, int(payload.x), int(payload.y)):
                return _reject("The split stack does not fit.")
            for y: int in range(int(payload.y), int(payload.y) + row.height):
                for x: int in range(int(payload.x), int(payload.x) + row.width):
                    if not item_at(x, y).is_empty():
                        return _reject("The split destination must be empty.")
        "allocate_stat":
            if payload.get("stat", "") not in ["pow", "dex", "spi", "str", "sta"] or int(_stats.get("stat_points", 0)) < 1:
                return _reject("No stat point is available for that attribute.")
        "learn_skill", "use_skill":
            if not _integer(payload.get("native_id"), 0, 4294967295):
                return _reject("The selected skill is invalid.")
            var found := false
            for skill: Dictionary in _skills:
                if skill.native_id != int(payload.native_id):
                    continue
                found = true
                if action == "learn_skill" and not can_learn_skill(skill.native_id):
                    return _reject("The skill requirements have not been met.")
                if action == "use_skill" and not is_active_skill(skill.native_id):
                    return _reject("Only learned active skills can be cast.")
            if not found:
                return _reject("The selected skill is no longer available.")
    var request := payload.duplicate(true)
    request["revision"] = revision
    if _sink.call(action, request.duplicate(true)) != true:
        return _reject("The game session did not accept this action.")
    command_requested.emit(action, request)
    return true


func _reject(message: String) -> bool:
    last_error = message
    return false


static func _integer(value: Variant, low: int, high: int) -> bool:
    return (value is int or value is float) and is_finite(float(value)) and float(value) == floor(float(value)) and value >= low and value <= high
