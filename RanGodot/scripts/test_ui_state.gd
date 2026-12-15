extends SceneTree
## Atomic state, native footprints, stale drags, and request-only UI behavior.
const UIState := preload("res://scripts/ui_state.gd")
const ItemSlot := preload("res://scripts/ui_item_slot.gd")
var failures := 0
var commands: Array[Dictionary] = []


func _initialize() -> void:
    call_deferred("_run")


func check(condition: bool, message: String) -> void:
    if not condition:
        failures += 1
        push_error("UI_STATE: " + message)


func _capture(action: String, payload: Dictionary) -> bool:
    commands.append({"action": action, "payload": payload.duplicate(true)})
    payload["instance_id"] = "sink-owned-copy"
    return true


func _run() -> void:
    var state := UIState.new()
    check(state.unlocked_rows == 4 and state.COLUMNS == 6 and state.MAX_ROWS == 30, "native grid limits")
    check(state.inventory().is_empty() and state.equipment().is_empty(), "starts without invented inventory")
    check(state.set_catalog([
        {"native_id": 0, "width": 0, "height": 0},
        {"native_id": 10, "name": "Practice coat", "description": "A two-cell coat", "category": "Clothes", "width": 2, "height": 2, "equip_slots": [1], "min_level": 5, "required_stats": {"power": 2}},
        {"native_id": 11, "name": "Test tonic", "width": 1, "height": 1, "usable": true, "category": "Medicine"},
        {"native_id": 12, "name": "School ring", "width": 1, "height": 1, "equip_slots": [9, 10], "class_mask": 2, "school_mask": 4},
    ]), "accepts metadata and ignores only the original non-item header")
    check(state.catalog_count() == 3, "catalog does not count header as owned or browsable item")
    check(state.browse("coat").total == 1 and state.browse("", "Medicine").total == 1, "catalog search and category")
    check(state.browse("", "", 1, 1).items[0].native_id == 11, "catalog paging")
    var definition := state.catalog_entry(10)
    definition.width = 6
    check(state.catalog_entry(10).width == 2, "catalog copies are isolated")
    var source := {
        "unlocked_rows": 12,
        "inventory": [
            {"instance_id": "coat", "native_id": 10, "x": 0, "y": 0, "count": 1},
            {"instance_id": "tonic", "native_id": 11, "x": 3, "y": 0, "count": 8},
            {"instance_id": "seam", "native_id": 10, "x": 0, "y": 9, "count": 1},
        ],
        "equipment": [{"instance_id": "ring", "native_id": 12, "slot": 9}],
        "skills": [
            {"native_id": 100, "name": "Learned", "level": 1, "max_level": 3, "category": 0, "learned": true},
            {"native_id": 101, "name": "Hidden", "level": 0, "max_level": 2, "category": 1, "learned": false, "hidden_until_learned": true},
            {"native_id": 102, "name": "Available", "level": 0, "max_level": 2, "category": 1, "required_level": 5, "learned": false},
        ],
        "stats": {"name": "Fixture", "level": 6, "pow": 3, "stat_points": 2, "skill_points": 2, "money": 1234, "class_mask": 2, "school_mask": 4}
    }
    check(state.apply_snapshot(source, 1), "accepts complete explicit fixture")
    check(state.item_at(1, 1).instance_id == "coat" and state.item_at(1, 10).instance_id == "seam", "footprints include all cells and page seams")
    check(state.skills().size() == 2 and state.skills(1).size() == 1, "native hidden-until-learned skill filtering")
    check(state.inventory().size() == 3 and state.equipment().size() == 1, "inventory and equipment identities")
    source.inventory[0].count = 999
    var snapshot_copy := state.inventory()
    snapshot_copy[0].x = 5
    check(state.item("coat").count == 1 and state.item("coat").x == 0, "snapshots and getters use deep copies")
    check(not state.apply_snapshot({"stats": {"money": 0}}, 1) and state.stats().money == 1234, "stale update rejected atomically")
    check(not state.apply_snapshot({"unlocked_rows": 10}, 2) and state.unlocked_rows == 12, "shrinking capacity cannot hide occupied cells")
    var collision := state.inventory()
    collision[1].x = 1
    check(not state.apply_snapshot({"inventory": collision, "stats": {"money": 99}}, 2), "overlapping cells rejected")
    check(state.stats().money == 1234 and state.revision == 1, "failed section does not partially change other sections")
    var bad_id := state.inventory()
    bad_id[1].instance_id = "ring"
    check(not state.apply_snapshot({"inventory": bad_id}, 2), "duplicate identity across bag and wearer rejected")
    var bad_width := state.inventory()
    bad_width[0].width = 1
    check(not state.apply_snapshot({"inventory": bad_width}, 2), "item footprint cannot contradict the source definition")
    var bad_position := state.inventory()
    bad_position[0].x = 0.5
    check(not state.apply_snapshot({"inventory": bad_position}, 2), "fractional grid coordinates rejected")
    check(not state.apply_snapshot({"unlocked_rows": true}, 2), "boolean is not accepted as native count")
    check(not state.apply_snapshot({"stats": {"hp": NAN}}, 2), "nonfinite stats rejected")
    check(not state.apply_snapshot({"equipment": [{"instance_id": "ring", "native_id": 12, "slot": 1}]}, 2), "wrong wearer type rejected")
    check(not state.apply_snapshot({"skills": [{"native_id": 104, "level": 0, "learned": true}]}, 2), "contradictory skill state rejected")
    check(state.can_place("coat", 0, 1), "self-overlap movement is allowed")
    check(not state.can_place("coat", 5, 2), "horizontal footprint boundary")
    check(not state.can_place("coat", 0, 11), "unlocked rows boundary")
    check(not state.can_place("coat", 3, 0), "other item collision")
    check(state.can_equip("coat", 1) and not state.can_equip("coat", 2), "requirements and native slot suitability")
    check(not state.request_command("move_item", {"instance_id": "coat", "x": 2, "y": 2}), "no commands before explicit supported sink")
    state.set_command_sink(_capture, UIState.COMMANDS)
    check(state.request_command("move_item", {"instance_id": "coat", "x": 2, "y": 2}), "valid move dispatch")
    check(commands[-1].payload.instance_id == "coat" and commands[-1].payload.revision == 1, "request carries stable identity and snapshot revision")
    check(state.item("coat").x == 0 and state.item("coat").y == 0, "no optimistic inventory mutation")
    check(not state.request_command("move_item", {"instance_id": "coat", "x": 3, "y": 0}), "invalid move never dispatched")
    check(state.request_command("equip_item", {"instance_id": "coat", "slot": 1}), "wear command uses native slot")
    check(state.equipped(1).is_empty() and state.inventory().size() == 3, "equip waits for authoritative state")
    check(state.request_command("unequip_item", {"instance_id": "ring", "x": 5, "y": 3}), "unequip validates free bag destination")
    check(not state.request_command("split_item", {"instance_id": "tonic", "count": 8, "x": 5, "y": 3}), "split cannot consume entire original stack")
    check(not state.request_command("split_item", {"instance_id": "tonic", "count": 2, "x": 3, "y": 0}), "split cannot overlap its source")
    check(state.request_command("split_item", {"instance_id": "tonic", "count": 2, "x": 5, "y": 3}), "split command uses empty destination")
    check(state.request_command("use_item", {"instance_id": "tonic"}) and not state.request_command("use_item", {"instance_id": "coat"}), "only usable item types support Use")
    check(state.request_command("allocate_stat", {"stat": "pow"}) and state.stats().pow == 3, "native stat request does not spend local points")
    check(not state.request_command("allocate_stat", {"stat": "unknown"}), "unsupported stat rejected")
    check(state.request_command("learn_skill", {"native_id": 102}) and not state.request_command("use_skill", {"native_id": 102}), "learn and cast requirements differ")
    check(state.request_command("use_skill", {"native_id": 100}), "learned skill request")
    var slot := ItemSlot.new()
    root.add_child(slot)
    slot.bind(state, {}, Vector2i(4, 3))
    var drag := {"ran_item": "coat", "model": state.get_instance_id(), "revision": state.revision}
    check(slot._can_drop_data(Vector2.ZERO, drag), "valid item drag accepted")
    var count := commands.size()
    slot._drop_data(Vector2.ZERO, drag)
    check(commands.size() == count + 1 and state.item("coat").x == 0, "drop dispatches and never moves locally")
    check(state.apply_snapshot({"stats": {"level": 6, "pow": 1}}, 2), "partial snapshot retains inventory and equipment")
    check(not slot._can_drop_data(Vector2.ZERO, drag), "stale drag rejected after snapshot refresh")
    check(not state.can_equip("coat", 1), "required stats checked after refresh")
    var alien := drag.duplicate()
    alien.revision = 2
    alien.model = state.get_instance_id() + 1
    check(not slot._can_drop_data(Vector2.ZERO, alien), "cross-model drag rejected")
    slot.free()
    state.reset()
    check(state.inventory().is_empty() and state.skills().is_empty() and state.revision == -1, "session reset clears owned state")
    check(not state.command_available("move_item") and state.catalog_count() == 3, "reset removes commands and preserves original catalog")
    var learning := UIState.new()
    check(learning.set_skill_catalog([
        {"native_id": 0, "name": "Passive prerequisite", "role": 1, "max_level": 3},
        {"native_id": 1, "name": "Active upgrade", "role": 0, "max_level": 3,
            "learn": {"class_mask": 2, "alignment": 2, "prerequisite": 0,
                "levels": [{"min_level": 5, "skill_points": 2, "required_stats": {"dexterity": 3}, "prerequisite_level": 0}]}}
    ]), "skill learning definitions loaded")
    check(learning.apply_snapshot({
        "skills": [{"native_id": 0, "level": 1}, {"native_id": 1, "level": 0}],
        "stats": {"class_mask": 2, "level": 5, "skill_points": 2, "dex": 3}
    }, 1), "owned levels derive maximum and labels from source skill catalog")
    check(learning.can_learn_skill(1) and not learning.is_active_skill(0), "zero-based native prerequisite maps to learned level one and passive stays uncastable")
    check(learning.apply_snapshot({"stats": {"class_mask": 2, "level": 5, "skill_points": 1, "dex": 3}}, 2), "insufficient learning point fixture")
    check(not learning.can_learn_skill(1), "per-level skill point cost enforced")
    check(learning.apply_snapshot({"stats": {"class_mask": 2, "level": 5, "skill_points": 2, "dex": 3}, "skills": [{"native_id": 1, "level": 0}]}, 3), "missing prerequisite fixture")
    check(not learning.can_learn_skill(1), "prerequisite native ID zero is still required")
    print("RAN_UI_STATE_OK native grid, atomic snapshots, requirements, drag/drop, and request-only interactions" if failures == 0 else "RAN_UI_STATE_FAILED %d" % failures)
    quit(0 if failures == 0 else 3)
