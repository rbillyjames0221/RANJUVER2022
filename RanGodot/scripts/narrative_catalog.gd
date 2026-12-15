extends RefCounted
## Source definitions only. This object has no player state, timers or transport.
const QUESTS := "quests"
const DIALOGUES := "dialogues"
const INDEX_PATHS := {QUESTS: "res://generated/quest_catalog.json", DIALOGUES: "res://generated/dialogue_catalog.json"}
const MAX_INDEX_BYTES := 4 * 1024 * 1024
const MAX_DETAIL_BYTES := 4 * 1024 * 1024
const MAX_ENTRIES := 4096
const MAX_STEPS := 256
const MAX_PAGES := 512
const MAX_CASES := 128
const MAX_CHOICES := 256
const MAX_TOTAL_CHOICES := 32768
const MAX_TEXT := 32768
const MAX_CACHE := 3
const PAGE_SIZE := 40
const NULL_ID := 4294967295
var last_error := ""
var errors := {}
var _entries := {QUESTS: [], DIALOGUES: []}
var _native := {QUESTS: {}, DIALOGUES: {}}
var _attempted := false
var _cache := {}
var _cache_order: Array[String] = []
var _npc_names := {}
var _names_attempted := false


func ensure_loaded() -> void:
    if _attempted:
        return
    _attempted = true
    for kind: String in INDEX_PATHS:
        var parsed: Variant = _read_json(INDEX_PATHS[kind], MAX_INDEX_BYTES)
        if not parsed is Dictionary or not parsed.get("entries") is Array:
            errors[kind] = last_error if not last_error.is_empty() else "Original %s catalog is not installed." % kind
        elif not set_entries(kind, parsed.entries):
            errors[kind] = last_error


func set_entries(kind: String, rows: Array) -> bool:
    if not _entries.has(kind) or rows.size() > MAX_ENTRIES:
        return _reject("Narrative catalog type or entry count is invalid.")
    if not _bounded_tree(rows, 0, [150000]):
        return _reject("Narrative index exceeds the supported text or structure limits.")
    var candidates: Array[Dictionary] = []
    var ids := {}
    var paths := {}
    var id_key := "native_ids" if kind == QUESTS else "npc_ids"
    for value: Variant in rows:
        if not value is Dictionary or not _text(value.get("source")) or not _hash(value.get("source_sha256")):
            return _reject("A narrative source identity is invalid.")
        if not value.get("data") is String or data_path(kind, value.data).is_empty() or paths.has(value.data):
            return _reject("A narrative detail path is unsafe or duplicated.")
        if not _ids(value.get(id_key), 64):
            return _reject("A narrative native ID list is invalid.")
        for native_id: Variant in value[id_key]:
            if int(native_id) == NULL_ID or ids.has(int(native_id)):
                return _reject("Narrative native IDs must resolve to one source definition.")
            ids[int(native_id)] = candidates.size()
        var row: Dictionary = value.duplicate(true)
        if kind == QUESTS:
            if not _text(row.get("title")) or not _text(row.get("description")) or not _uint(row.get("step_count")) or int(row.step_count) > MAX_STEPS:
                return _reject("A quest title, description or step count is invalid.")
        else:
            if not row.get("counts") is Dictionary or not _uint(row.counts.get("pages")) or int(row.counts.pages) > MAX_PAGES:
                return _reject("A dialogue page count is invalid.")
            for key: String in ["cases", "talks"]:
                if not _uint(row.counts.get(key, 0)):
                    return _reject("A dialogue source count is invalid.")
            if not row.get("features", {}) is Dictionary:
                return _reject("Dialogue feature flags are invalid.")
            for flag: Variant in row.get("features", {}).values():
                if flag != null and not flag is bool:
                    return _reject("A dialogue feature flag must be boolean or unresolved.")
            if not row.get("entry_page_present") is bool or not _uint(row.get("entry_page_id")) or int(row.entry_page_id) != 1:
                return _reject("Native dialogue entry page must be exactly 1.")
        row["index"] = candidates.size()
        row["_search"] = (str(row.get("title", "")) + " " + str(row.get("description", "")) + " " + str(row.source) + " " + str(row[id_key])).to_lower()
        paths[row.data] = true
        candidates.append(row)
    _entries[kind] = candidates
    _native[kind] = ids
    _cache.clear()
    _cache_order.clear()
    errors.erase(kind)
    last_error = ""
    return true


func count(kind: String) -> int:
    return _entries.get(kind, []).size()


func entry(kind: String, index: int) -> Dictionary:
    var rows: Array = _entries.get(kind, [])
    return rows[index].duplicate(true) if index >= 0 and index < rows.size() else {}


func native_index(kind: String, native_id: int) -> int:
    return int(_native.get(kind, {}).get(native_id, -1))


func browse(kind: String, term: String = "", offset: int = 0) -> Dictionary:
    var query := term.left(256).strip_edges().to_lower()
    var items: Array[Dictionary] = []
    var total := 0
    for row: Dictionary in _entries.get(kind, []):
        if not query.is_empty() and not String(row._search).contains(query):
            continue
        if total >= maxi(0, offset) and items.size() < PAGE_SIZE:
            var result: Dictionary = row.duplicate(true)
            result.erase("_search")
            items.append(result)
        total += 1
    return {"items": items, "total": total}


func document(kind: String, index: int) -> Dictionary:
    var row := entry(kind, index)
    if row.is_empty():
        _reject("This original definition is not in the installed catalog.")
        return {}
    var key := kind + "/" + str(index)
    if _cache.has(key):
        _cache_order.erase(key)
        _cache_order.append(key)
        last_error = ""
        return _cache[key].duplicate(true)
    var parsed: Variant = _read_json(data_path(kind, row.data), MAX_DETAIL_BYTES)
    if not parsed is Dictionary:
        return {}
    if not validate_document(kind, row, parsed):
        return {}
    if _cache_order.size() >= MAX_CACHE:
        _cache.erase(_cache_order.pop_front())
    _cache_order.append(key)
    _cache[key] = parsed
    return parsed.duplicate(true)


func validate_document(kind: String, row: Dictionary, data: Dictionary) -> bool:
    if not _entries.has(kind) or str(data.get("source", "")) != str(row.get("source", "")) or str(data.get("source_sha256", "")) != str(row.get("source_sha256", "")):
        return _reject("Narrative detail does not match its catalog source.")
    var budget := [150000]
    if not _bounded_tree(data, 0, budget):
        return _reject("Narrative content exceeds the supported text or structure limits.")
    var id_key := "native_ids" if kind == QUESTS else "npc_ids"
    if not _ids(data.get(id_key), 64) or data[id_key] != row.get(id_key):
        return _reject("Narrative detail has a different native ID assignment.")
    if not data.get("references", []) is Array or data.get("references", []).size() > 16384:
        return _reject("Narrative references are invalid or excessive.")
    for reference: Variant in data.get("references", []):
        if not reference is Dictionary or not _uint(reference.get("native_id")) or not _text(reference.get("kind")) or not _text(reference.get("name", "")):
            return _reject("A narrative cross-reference is invalid.")
    if kind == QUESTS:
        return _validate_quest(row, data)
    return _validate_dialogue(row, data)


func _validate_quest(row: Dictionary, data: Dictionary) -> bool:
    if not _text(data.get("title")) or not _text(data.get("description")) or not data.get("steps") is Array or data.steps.size() > MAX_STEPS:
        return _reject("Quest text or steps are invalid.")
    if data.steps.size() != int(row.get("step_count", -1)) or data.title != row.get("title"):
        return _reject("Quest title or step count differs from the catalog.")
    if data.get("start") != null and not data.start is Dictionary:
        return _reject("Quest start metadata is invalid.")
    if not data.get("limits", {}) is Dictionary or not data.get("flag_names", []) is Array:
        return _reject("Quest limits or flags are invalid.")
    for flag: Variant in data.get("flag_names", []):
        if not _text(flag):
            return _reject("A quest flag name is invalid.")
    for value: Variant in data.get("limits", {}).values():
        if value != null and not value is bool and not _uint(value):
            return _reject("A quest limit value is invalid.")
    for step: Variant in data.steps:
        if not step is Dictionary or not _text(step.get("title")) or not _text(step.get("description")):
            return _reject("A quest step has invalid text.")
        for key: String in ["kill", "talk", "guard", "reach", "defend", "generated_items", "map_move"]:
            if step.get(key) != null and not step[key] is Dictionary:
                return _reject("A quest objective has invalid metadata.")
            if step.get(key) is Dictionary:
                var objective: Dictionary = step[key]
                for id_key: String in ["crow_id", "map_id"]:
                    if objective.has(id_key) and not _uint(objective[id_key]):
                        return _reject("A quest objective ID is invalid.")
        for key: String in ["gift_items", "reset_item_ids"]:
            if not step.get(key, []) is Array or step.get(key, []).size() > 256:
                return _reject("A quest step has invalid item metadata.")
    if not data.get("rewards", {}) is Dictionary:
        return _reject("Quest rewards or references are invalid.")
    var rewards: Dictionary = data.get("rewards", {})
    if not rewards.get("items", []) is Array or rewards.get("items", []).size() > 256 or not _ids(rewards.get("skill_ids", []), 256):
        return _reject("Quest reward item/skill metadata is invalid.")
    for key: String in ["money", "experience", "skill_points", "stat_points", "life_points", "dis_pk", "element", "quest_id"]:
        if rewards.get(key) != null and not _uint(rewards[key]):
            return _reject("A quest reward value is invalid.")
    last_error = ""
    return true


func _validate_dialogue(row: Dictionary, data: Dictionary) -> bool:
    if not data.get("pages") is Array or data.pages.size() > MAX_PAGES or data.pages.size() != int(row.get("counts", {}).get("pages", -1)):
        return _reject("Dialogue pages exceed the limit or differ from the catalog.")
    if not _uint(data.get("entry_page_id")) or int(data.entry_page_id) != 1 or not data.get("entry_page_present") is bool:
        return _reject("Native dialogue entry page must be exactly 1.")
    var pages := {}
    var globals := {}
    var total := 0
    for page: Variant in data.pages:
        if not page is Dictionary or not _uint(page.get("native_id")) or pages.has(int(page.native_id)):
            return _reject("Dialogue page IDs are invalid or duplicated.")
        if not page.get("cases") is Array or page.cases.size() > MAX_CASES:
            return _reject("A dialogue page has invalid or excessive cases.")
        pages[int(page.native_id)] = true
        for item: Variant in page.cases:
            if not item is Dictionary or not _text(item.get("text")) or (item.get("condition") != null and not item.condition is Dictionary):
                return _reject("A dialogue case has invalid text or conditions.")
            if not item.get("talks") is Array or item.talks.size() > MAX_CHOICES:
                return _reject("A dialogue case has invalid or excessive choices.")
            var talks := {}
            total += item.talks.size()
            if total > MAX_TOTAL_CHOICES:
                return _reject("Dialogue choice count exceeds the supported limit.")
            for talk: Variant in item.talks:
                if not talk is Dictionary or not _uint(talk.get("native_id")) or talks.has(int(talk.native_id)) or not _uint(talk.get("global_id")) or globals.has(int(talk.global_id)):
                    return _reject("Dialogue choice identities are invalid or duplicated.")
                talks[int(talk.native_id)] = true
                globals[int(talk.global_id)] = true
                if not _text(talk.get("text")) or not _uint(talk.get("action")) or not _uint(talk.get("action_number")) or not _ids(talk.get("target_page_ids"), 256):
                    return _reject("A dialogue choice has invalid text or action metadata.")
                if not _ids(talk.get("quest_start_ids", []), 32) or not _ids(talk.get("random_page_ids", []), 256) or (talk.get("condition") != null and not talk.condition is Dictionary):
                    return _reject("A dialogue choice has invalid references or conditions.")
                var expected: Array[int] = []
                if int(talk.action) in [1, 3, 4]:
                    expected.append(int(talk.action_number))
                elif int(talk.action) == 2 and int(talk.action_number) == 15:
                    for target: Variant in talk.get("random_page_ids", []):
                        if int(target) == NULL_ID:
                            break
                        expected.append(int(target))
                if not _same_ids(expected, talk.target_page_ids):
                    return _reject("Dialogue page links disagree with the original action metadata.")
    if bool(data.entry_page_present) != pages.has(1) or bool(row.entry_page_present) != pages.has(1):
        return _reject("Dialogue entry page presence differs from the catalog.")
    last_error = ""
    return true


func dialogue_for_npc(native_id: int) -> Dictionary:
    var index := native_index(DIALOGUES, native_id)
    var data := document(DIALOGUES, index) if index >= 0 else {}
    if data.is_empty() or page(data, 1).get("cases", []).is_empty():
        _reject("No original dialogue with entry page 1 is installed for this NPC.")
        return {}
    return {"index": index, "data": data, "native_id": native_id}


func npc_name(native_id: int) -> String:
    # Only the small installed actor-preview index is needed for clicked NPCs;
    # never load the multi-megabyte full crowd database into this UI model.
    if not _names_attempted:
        _names_attempted = true
        var previous_error := last_error
        var data: Variant = _read_json("res://generated/crow_previews.json", MAX_INDEX_BYTES)
        if data is Dictionary and data.get("entries") is Array and data.entries.size() <= MAX_ENTRIES:
            for row: Variant in data.entries:
                if row is Dictionary and _uint(row.get("native_id")) and row.get("kind") == "npc" and _text(row.get("name")) and str(row.name).length() <= 256:
                    _npc_names[int(row.native_id)] = str(row.name).strip_edges()
        last_error = previous_error
    return str(_npc_names.get(native_id, "NPC #%d" % native_id))


static func page(data: Dictionary, native_id: int) -> Dictionary:
    for row: Dictionary in data.get("pages", []):
        if int(row.native_id) == native_id:
            return row.duplicate(true)
    return {}


static func data_path(kind: String, relative: String) -> String:
    if kind not in [QUESTS, DIALOGUES]:
        return ""
    var prefix := "narrative/" + kind + "/"
    if not relative.begins_with(prefix) or not relative.ends_with(".json"):
        return ""
    var filename := relative.trim_prefix(prefix)
    if filename != filename.get_file() or not _hash(filename.trim_suffix(".json")):
        return ""
    return "res://generated/" + relative


func _read_json(path: String, maximum: int) -> Variant:
    if path.is_empty() or not FileAccess.file_exists(path):
        _reject("Original narrative data is not installed.")
        return null
    var file := FileAccess.open(path, FileAccess.READ)
    if file == null or file.get_length() <= 0 or file.get_length() > maximum:
        _reject("Original narrative data is empty, unreadable or exceeds the byte limit.")
        return null
    var parsed := JSON.new()
    if parsed.parse(file.get_as_text()) != OK or not parsed.data is Dictionary:
        _reject("Original narrative JSON is invalid.")
        return null
    last_error = ""
    return parsed.data


static func _bounded_tree(value: Variant, depth: int, budget: Array) -> bool:
    budget[0] -= 1
    if depth > 24 or budget[0] < 0:
        return false
    if value is String:
        return value.length() <= MAX_TEXT
    if value is Array:
        if value.size() > MAX_TOTAL_CHOICES:
            return false
        for item: Variant in value:
            if not _bounded_tree(item, depth + 1, budget):
                return false
    elif value is Dictionary:
        if value.size() > 256:
            return false
        for key: Variant in value:
            if (not key is String and not key is StringName) or str(key).length() > 256 or not _bounded_tree(value[key], depth + 1, budget):
                return false
    elif value is float and not is_finite(value):
        return false
    elif value != null and not (value is bool or value is int or value is float):
        return false
    return true


static func _uint(value: Variant) -> bool:
    return (value is int or value is float) and is_finite(float(value)) and float(value) == floor(float(value)) and value >= 0 and value <= NULL_ID


static func _ids(value: Variant, maximum: int) -> bool:
    if not value is Array or value.size() > maximum:
        return false
    for item: Variant in value:
        if not _uint(item):
            return false
    return true


static func _same_ids(first: Array, second: Array) -> bool:
    if first.size() != second.size():
        return false
    for index in first.size():
        if int(first[index]) != int(second[index]):
            return false
    return true


static func _text(value: Variant) -> bool:
    return value is String and value.length() <= MAX_TEXT


static func _hash(value: Variant) -> bool:
    if not value is String or value.length() != 64:
        return false
    for character: String in value:
        if character not in "0123456789abcdef":
            return false
    return true


func _reject(message: String) -> bool:
    last_error = message
    return false
