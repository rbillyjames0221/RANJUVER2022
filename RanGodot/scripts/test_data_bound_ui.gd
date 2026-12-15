extends SceneTree
## Integration with real item/skill atlases and explicit offline state fixtures.
var failures := 0
var commands: Array[Dictionary] = []


func _initialize() -> void:
    call_deferred("_run")


func check(condition: bool, message: String) -> void:
    if not condition:
        failures += 1
        push_error("DATA_BOUND_UI: " + message)


func _capture(action: String, payload: Dictionary) -> bool:
    commands.append({"action": action, "payload": payload.duplicate(true)})
    return true


func _run() -> void:
    var main: Variant = (load("res://scenes/main.tscn") as PackedScene).instantiate()
    root.add_child(main)
    await process_frame
    var hud: Variant = main._hud
    var state: Variant = hud.ui_state
    check(state.catalog_count() >= 14500, "full original item catalog available")
    check(state.skill_catalog_count() == 832, "full original skill catalog available")
    check(state.inventory().is_empty(), "original catalog grants no owned inventory")
    check(not state.skill_definition(0).is_empty(), "native skill ID zero is retained")
    hud._open_panel("Inventory")
    await process_frame
    var inventory: Variant = hud._dialog.find_child("InventoryPanel", true, false)
    check(inventory != null and inventory.get_tab_count() == 3, "Bag, Browse items and Try on tabs")
    check(inventory._cells.size() == 60 and inventory._wear.size() == 12, "native grid page and wearer controls")
    check(inventory._pages[3].disabled and inventory._pages[4].disabled, "pages beyond native inventory capacity disabled")
    check(inventory._cells[24].locked and not inventory._cells[23].locked, "four default unlocked rows")
    check(inventory._catalog_list.item_count == 60, "catalog pages bound list construction")
    var first_id: int = inventory._catalog_list.get_item_metadata(0)
    inventory._browse_page(1)
    check(inventory._browse_offset == 60 and inventory._catalog_list.get_item_metadata(0) != first_id, "next catalog page shows different original records")
    inventory._search.text = "Freshman Stick"
    inventory._search_changed("Freshman Stick")
    check(inventory._catalog_list.item_count > 0 and inventory._catalog_detail.text.contains("Freshman Stick"), "native name search and detail binding")
    check(inventory._catalog_list.get_item_icon(0) != null, "real original item icon crop loaded")
    check(state.inventory().is_empty() and commands.is_empty(), "browsing has no transaction side effect")
    # Explicit test-only definitions make the page-seam footprint visible.
    check(state.set_catalog([
        {"native_id": 10, "name": "Fixture coat", "width": 2, "height": 2, "equip_slots": [1]},
        {"native_id": 11, "name": "Fixture tonic", "width": 1, "height": 1, "usable": true}
    ]), "fixture catalog accepted")
    var snapshot := {
        "unlocked_rows": 12,
        "inventory": [{"instance_id": "coat", "native_id": 10, "x": 0, "y": 0},
            {"instance_id": "tonic", "native_id": 11, "x": 3, "y": 0, "count": 7},
            {"instance_id": "seam", "native_id": 10, "x": 0, "y": 9}],
        "equipment": [{"instance_id": "worn", "native_id": 10, "slot": 1}],
        "skills": [{"native_id": 0, "level": 1, "max_level": 3, "category": 0, "learned": true},
            {"native_id": 65536, "level": 1, "max_level": 3, "category": 0, "learned": true}],
        "stats": {"name": "Explicit UI fixture", "level": 10, "pow": 10, "dex": 8, "spi": 7, "str": 12, "sta": 9, "stat_points": 3, "skill_points": 2, "money": 1234, "sp": 45, "max_sp": 100, "cp": 25, "max_cp": 50, "experience": 125, "max_experience": 500}
    }
    var game_state := root.get_node("GameState")
    check(game_state.has_method("apply_preview_ui_snapshot"), "explicit preview relay exists")
    if game_state.has_method("apply_preview_ui_snapshot"):
        check(game_state.call("apply_preview_ui_snapshot", snapshot, 10), "explicit fixture relay accepted offline")
    else:
        state.apply_snapshot(snapshot, 10)
    check(state.revision == 10 and inventory._items.size() == 3, "HUD receives state relay and renders bag instances")
    check(state == game_state.get("ui_state"), "windows use the GameState-owned validated presentation model")
    check(hud.live._bars.sp[0].value == 45 and game_state.get("stats").sp == 45, "accepted snapshot updates original SP gauge and shared statistics together")
    check(hud.live._bars.exp[0].value == 125 and hud.live._bars.exp[0].max_value == 500 and hud.live._bars.cp[0].value == 25, "native experience and CP keys drive their original gauges")
    check(hud.live._stage_label.text == "OFFLINE", "an explicit fixture retains the offline stage caption")
    var rejected := snapshot.duplicate(true)
    rejected.inventory[1].x = 1
    rejected.stats.sp = 1
    check(not game_state.call("apply_preview_ui_snapshot", rejected, 11), "inventory overlap rejects the entire proposed stats update")
    check(state.revision == 10 and state.stats().sp == 45 and hud.live._bars.sp[0].value == 45, "rejected update preserves accepted revision and original gauge")
    var retry := snapshot.duplicate(true)
    retry.stats.sp = 44
    check(not game_state.call("apply_preview_ui_snapshot", {"stats": {"cp": "invalid"}}, 11), "nonnumeric gauge values are rejected before publication")
    check(game_state.call("apply_preview_ui_snapshot", retry, 11), "rejected snapshot did not consume the next accepted revision")
    check(state.stats().sp == 44 and hud.live._bars.sp[0].value == 44, "valid retry reaches both model and gauge")
    inventory._items[0].pressed.emit()
    check(inventory.selected_instance == "coat" and inventory._detail.text.contains("Fixture coat"), "selection and tooltip details reflect snapshot")
    check(inventory._wear[2].wear_slot == 1 and inventory._wear[2].instance_id == "worn", "native IMAGE2EMSLOT equipment mapping")
    check(inventory._use.disabled and inventory._equip.disabled, "live actions remain unavailable without a supported sink")
    state.set_command_sink(_capture, state.COMMANDS)
    inventory._select_instance("tonic")
    inventory._use.pressed.emit()
    check(commands.size() == 1 and commands[0].action == "use_item" and state.item("tonic").count == 7, "Use dispatches request without consuming items")
    inventory._select_page(1)
    check(inventory._items.size() == 1 and inventory._items[0].position.y == -36, "page seam draws clipped continuation of original footprint")
    check(inventory._cells[12].locked, "extended rows remain locked after unlocked capacity")
    inventory._select_page(4)
    check(inventory.page == 1, "out-of-capacity page selection cannot change view")
    hud._open_panel("Character")
    await process_frame
    var character: Variant = hud._dialog.find_child("CharacterPanel", true, false)
    check(character._values.pow.text == "10" and not character._buttons.pow.disabled, "attribute values and points bound")
    check(character._values.sp.text == "44 / 100", "character details and original gauge show the same accepted SP")
    character._buttons.pow.pressed.emit()
    check(commands[-1].action == "allocate_stat" and state.stats().pow == 10 and state.stats().stat_points == 3, "plus button sends a request and waits for state")
    hud._open_panel("Skills")
    await process_frame
    var skills: Variant = hud._dialog.find_child("SkillsPanel", true, false)
    check(skills._list.get_child_count() == 2 and skills._list.get_child(0).name == "Skill_0", "learned native zero-ID skill displayed")
    check(skills._catalog_list.item_count == 60 and skills._catalog_list.get_item_icon(0) != null, "original skill catalog and atlas crops available")
    check(skills._catalog_level.item_count > 0 and skills._catalog_detail.text.contains("Skill points"), "per-level original learning requirements")
    var live: Variant = hud.live
    var original_bindings: Array = live.bindings.duplicate()
    var passive := {"ran_skill": 0, "model": state.get_instance_id(), "revision": state.revision}
    check(not live.accepts_binding(passive), "original passive skill cannot be dragged into a cast slot")
    check(not state.request_command("use_skill", {"native_id": 0}), "original passive skill cannot be cast")
    var drag := {"ran_skill": 65536, "model": state.get_instance_id(), "revision": state.revision}
    check(live.drop_binding(7, drag), "learned skill drag binds a quick slot")
    live._actions[7].pressed.emit()
    check(commands[-1].action == "use_skill" and commands[-1].payload.native_id == 65536, "native skill shortcut dispatch")
    var moved: Dictionary = live.drag_data(7)
    check(live.drop_binding(8, moved) and live._skill_bindings.has(8) and not live._skill_bindings.has(7), "quick slot drag swaps binding locally")
    drag.revision = 9
    check(not live.accepts_binding(drag), "stale skill drag cannot bind")
    for viewport_size: Vector2i in [Vector2i(1280, 720), Vector2i(960, 540), Vector2i(390, 844)]:
        root.content_scale_size = viewport_size
        root.size = viewport_size
        for mode: String in ["Inventory", "Character", "Skills", "Map"]:
            hud.close_panel()
            hud._open_panel(mode)
            await process_frame
            await process_frame
            hud._layout()
            var rect: Rect2 = hud._dialog.get_global_rect()
            var visible: Rect2 = hud.get_viewport().get_visible_rect()
            check(rect.position.x >= 0 and rect.position.y >= 0 and rect.end.x <= visible.end.x + 1 and rect.end.y <= visible.end.y + 1, "%s fits %s" % [mode, str(viewport_size)])
            check(hud._dialog.size.y < 720 and hud._dialog.scale.x >= 0.6, "%s keeps readable scale without transient wrapped-label height at%s" % [mode, str(viewport_size)])
    live.bindings = original_bindings
    live._skill_bindings.clear()
    live.save_bindings()
    hud.close_panel()
    game_state.call("reset_offline")
    check(state.revision == 0 and state.inventory().is_empty() and state.skills().is_empty(), "offline reset clears owned collections and seeds only validated preview defaults")
    check(game_state.get("stats").sp == 100 and hud.live._bars.sp[0].value == 100, "offline reset restores preview stats and original gauge together")
    check(state.catalog_count() == 2 and state.skill_catalog_count() == 832, "offline reset preserves source catalogs")
    game_state.set("stage", 1)  # GameState.Stage.LOGIN clears the offline defaults.
    check(state.stats().is_empty() and hud.live._bars.sp[0].value == 0 and hud.live._bars.sp[1].text == "—", "login transition clears preview gauge values")
    check(hud.live._name_label.text.ends_with("—"), "login profile shows unknown level without reading a missing stat")
    check(hud.live._stage_label.text == "LOGIN", "stage caption changes when login clears the preview")
    for stage_value: int in [2, 3, 4]:
        game_state.set("stage", stage_value)
        check(hud.live._stage_label.text == game_state.call("stage_name"), "stage caption follows lobby/world/reconnect state")
    game_state.call("reset_offline")
    check(hud.live._stage_label.text == "OFFLINE", "offline reset restores the stage caption")
    main.queue_free()
    await process_frame
    print("DATA_BOUND_UI_PASS original catalogs, atomic shared model+gauges, reset, native slots, request-only controls, drag/drop, 1280x720/960x540/390x844" if failures == 0 else "DATA_BOUND_UI_FAILED %d" % failures)
    quit(0 if failures == 0 else 3)
