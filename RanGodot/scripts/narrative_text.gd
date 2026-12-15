extends RefCounted
## Plain text presentation of decoded source data; no condition evaluation.
const NULL_ID := 4294967295


static func ids(values: Array) -> String:
    var result := PackedStringArray()
    for value: Variant in values:
        result.append(str(int(value)))
    return ", ".join(result)


static func reference_name(data: Dictionary, kind: String, native_id: int) -> String:
    for value: Variant in data.get("references", []):
        if value is Dictionary and str(value.get("kind", "")) == kind and int(value.get("native_id", -1)) == native_id:
            var name := str(value.get("name", "")).strip_edges()
            if not name.is_empty():
                return "%s (#%d)" % [name, native_id]
    return "%s #%d" % [kind.capitalize(), native_id]


static func quest_overview(data: Dictionary) -> String:
    var native_ids: Array = data.get("native_ids", [])
    var lines := PackedStringArray([str(data.get("title", "")), "",
        str(data.get("description", "")), "",
        "Native quest " + ids(native_ids) if not native_ids.is_empty() else "Unregistered source definition",
        "%d original steps" % data.get("steps", []).size()])
    var start: Variant = data.get("start")
    if start is Dictionary:
        lines.append("")
        lines.append("Original start requirements (not evaluated)")
        for key: String in ["level", "class_mask", "school"]:
            if start.has(key):
                lines.append("%s: %s" % [key.replace("_", " ").capitalize(), number(start[key])])
        for pair: Array in [["skill_id", "skill"], ["item_id", "item"], ["map_id", "map"]]:
            if has_id(start.get(pair[0])):
                lines.append("Required " + reference_name(data, pair[1], int(start[pair[0]])))
    else:
        lines.append("No start block was stored in this legacy definition.")
    var flags: Array = data.get("flag_names", [])
    if not flags.is_empty():
        lines.append("Source flags: " + ", ".join(flags))
    var limits: Variant = data.get("limits", {})
    if limits is Dictionary:
        for key: String in ["begin_party_members", "begin_money", "time_limit", "non_die", "party_member_limit"]:
            var value: Variant = limits.get(key)
            var active: bool = value if value is bool else (value != null and value != 0)
            if active:
                lines.append("%s: %s" % [key.replace("_", " ").capitalize(), number(limits[key])])
    lines.append("")
    lines.append(quest_rewards(data))
    lines.append("")
    lines.append("Source: " + str(data.get("source", "")))
    return "\n".join(lines)


static func quest_step(data: Dictionary, index: int) -> String:
    var steps: Array = data.get("steps", [])
    if index < 0 or index >= steps.size():
        return "Select an original quest step."
    var step: Dictionary = steps[index]
    var lines := PackedStringArray(["Step %d / %d  •  %s" % [index + 1, steps.size(), step.title], "", str(step.description), ""])
    var objectives := PackedStringArray()
    for key: String in ["talk", "kill", "guard"]:
        var objective: Variant = step.get(key)
        if objective is Dictionary and has_id(objective.get("crow_id")):
            var prefix: String = {"talk": "Talk to", "kill": "Defeat", "guard": "Guard"}[key]
            var text := "%s %s" % [prefix, reference_name(data, "crow", int(objective.crow_id))]
            if key == "kill":
                text += "  × " + number(objective.get("count", 0))
            objectives.append(text)
            if not str(objective.get("text", "")).strip_edges().is_empty():
                objectives.append(str(objective.text))
    for key: String in ["reach", "defend", "map_move"]:
        var objective: Variant = step.get(key)
        if objective is Dictionary and has_id(objective.get("map_id")):
            objectives.append("%s: %s at %s" % [key.replace("_", " ").capitalize(), reference_name(data, "map", int(objective.map_id)), str(objective.get("position", []))])
            if key == "defend":
                objectives.append("Duration: " + number(objective.get("duration", 0)))
            elif key == "map_move":
                objectives.append("Gate: " + number(objective.get("gate_id", 0)))
    var level: Variant = step.get("required_level")
    if level != null and level != 65535 and level != 0:
        objectives.append("Required level: " + number(level))
    var generated: Variant = step.get("generated_items")
    if generated is Dictionary:
        append_items(objectives, data, generated.get("items", []), "Generated objective item")
    append_items(objectives, data, step.get("gift_items", []), "Source step item")
    for item: Variant in step.get("reset_item_ids", []):
        if has_id(item):
            objectives.append("Source item reset: " + reference_name(data, "item", int(item)))
    lines.append("Original objective data")
    lines.append("\n".join(objectives) if not objectives.is_empty() else "No additional objective fields are active in this step.")
    lines.append("")
    lines.append("Read-only definition. No step progress, items or rewards are applied.")
    return "\n".join(lines)


static func quest_rewards(data: Dictionary) -> String:
    var lines := PackedStringArray(["Original reward data (not granted)"])
    var rewards: Dictionary = data.get("rewards", {})
    for key: String in ["money", "experience", "skill_points", "stat_points", "life_points", "dis_pk", "element"]:
        if rewards.get(key, 0) != 0:
            lines.append(key.replace("_", " ").capitalize() + ": " + number(rewards[key]))
    append_items(lines, data, rewards.get("items", []), "Item")
    for value: Variant in rewards.get("skill_ids", []):
        if has_id(value):
            lines.append("Skill: " + reference_name(data, "skill", int(value)))
    if has_id(rewards.get("quest_id")):
        lines.append("Source quest reference: " + reference_name(data, "quest", int(rewards.quest_id)))
    if lines.size() == 1:
        lines.append("No nonzero rewards are stored.")
    return "\n".join(lines)


static func append_items(lines: PackedStringArray, data: Dictionary, items: Variant, prefix: String) -> void:
    if not items is Array:
        return
    for item: Variant in items:
        if item is Dictionary and has_id(item.get("native_id", item.get("item_id"))):
            var native_id := int(item.get("native_id", item.get("item_id")))
            lines.append("%s: %s  × %s" % [prefix, reference_name(data, "item", native_id), number(item.get("quantity", item.get("count", 1)))])


static func dialogue_overview(row: Dictionary) -> String:
    var counts: Dictionary = row.get("counts", {})
    var lines := PackedStringArray([str(row.get("source", "")).get_file(), "",
        "Native NPC IDs: " + ids(row.get("npc_ids", [])),
        "%d pages  •  %d cases  •  %d choices" % [int(counts.get("pages", 0)), int(counts.get("cases", 0)), int(counts.get("talks", 0))],
        "Original entry page: 1", "", "Stored features (not executed)"])
    var features: Variant = row.get("features", {})
    if features is Dictionary:
        for key: String in features:
            if features[key] == true:
                lines.append("• " + key.replace("_", " ").capitalize())
            elif features[key] == null:
                lines.append("• " + key.replace("_", " ").capitalize() + " — invalid source flag")
    lines.append("")
    lines.append("All source cases and choices can be inspected. Player conditions are not evaluated; original actions are not sent to a server.")
    return "\n".join(lines)


static func choice_info(data: Dictionary, choice: Dictionary) -> String:
    var lines := PackedStringArray([str(choice.get("text", "")), ""])
    var action := str(choice.get("action_kind", "Unknown action"))
    if int(choice.get("action", -1)) == 2:
        action = str(choice.get("basic_kind", "basic"))
    lines.append("Source action: %s  /  %s:%s" % [action.replace("_", " "), number(choice.get("action", 0)), number(choice.get("action_number", 0))])
    lines.append("Choice ID %s  •  Global talk ID %s" % [number(choice.get("native_id", 0)), number(choice.get("global_id", 0))])
    if int(choice.get("action", -1)) == 4 and has_id(choice.get("action_param1")):
        lines.append("Source quest step: %s  /  index %s" % [reference_name(data, "quest", int(choice.action_param1)), number(choice.get("action_param2", 0))])
    for value: Variant in choice.get("quest_start_ids", []):
        if has_id(value):
            lines.append("Source quest start: " + reference_name(data, "quest", int(value)))
    lines.append("")
    lines.append(condition(choice.get("condition")))
    return "\n".join(lines)


static func condition(value: Variant) -> String:
    if value == null:
        return "No condition block is stored. Gameplay actions remain unavailable in preview."
    return "Stored conditions — not evaluated\n" + JSON.stringify(value, "  ").left(12000)


static func quest_links(choice: Dictionary) -> Array[int]:
    var values: Array = choice.get("quest_start_ids", []).duplicate()
    if int(choice.get("action", -1)) == 4:
        values.append(choice.get("action_param1"))
    var source_condition: Variant = choice.get("condition")
    if source_condition is Dictionary:
        values.append(source_condition.get("quest_id"))
    var result: Array[int] = []
    for value: Variant in values:
        if has_id(value) and int(value) not in result:
            result.append(int(value))
    return result


static func number(value: Variant) -> String:
    return str(int(value)) if value is float and is_finite(value) and value == floor(value) else str(value)


static func has_id(value: Variant) -> bool:
    return (value is int or value is float) and is_finite(float(value)) and value == floor(value) and value >= 0 and value < NULL_ID
