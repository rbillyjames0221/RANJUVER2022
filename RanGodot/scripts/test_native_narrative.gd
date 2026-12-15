extends SceneTree
## Source-only malformed-data/capability tests, plus installed corpus integration.
const Catalog := preload("res://scripts/narrative_catalog.gd")
const Text := preload("res://scripts/narrative_text.gd")
var failures := 0

class TestHUD:
    extends CanvasLayer
    var quest_requests: Array[int] = []
    func _button(value: String) -> Button:
        var button := Button.new()
        button.text = value
        return button
    func open_native_quest(native_id: int) -> bool:
        quest_requests.append(native_id)
        return true


func _initialize() -> void:
    call_deferred("_run")


func check(condition: bool, message: String) -> void:
    if not condition:
        failures += 1
        push_error("NATIVE_NARRATIVE: " + message)


func _quest_row() -> Dictionary:
    return {"source": "data/glogic/quest/original.qst", "source_sha256": "a".repeat(64),
        "data": "narrative/quests/" + "b".repeat(64) + ".json", "native_ids": [0],
        "title": "Student [b]literal[/b]", "description": "Original definition", "step_count": 1}


func _quest() -> Dictionary:
    var row := _quest_row()
    return {"source": row.source, "source_sha256": row.source_sha256, "native_ids": [0],
        "title": row.title, "description": row.description, "start": null,
        "steps": [{"title": "Original first step", "description": "Talk to the instructor",
            "talk": {"crow_id": 0, "text": "Source objective"}, "gift_items": [{"native_id": 0, "quantity": 2}]}],
        "rewards": {"experience": 200, "items": [{"native_id": 0, "quantity": 20}]},
        "references": [{"kind": "crow", "native_id": 0, "name": "Instructor"}, {"kind": "item", "native_id": 0, "name": "Source item"}]}


func _dialogue_row() -> Dictionary:
    return {"source": "data/glogic/npctalk/original.ntk", "source_sha256": "c".repeat(64),
        "data": "narrative/dialogues/" + "d".repeat(64) + ".json", "npc_ids": [0],
        "counts": {"pages": 3, "cases": 4, "talks": 7}, "entry_page_id": 1, "entry_page_present": true}


func _choice(native_id: int, global_id: int, action: int, number: int, text: String, targets: Array) -> Dictionary:
    return {"native_id": native_id, "global_id": global_id, "action": action, "action_number": number,
        "text": text, "action_kind": "basic" if action == 2 else "page_move", "basic_kind": "market",
        "target_page_ids": targets, "quest_start_ids": [], "random_page_ids": [], "condition": null}


func _dialogue() -> Dictionary:
    var row := _dialogue_row()
    var choices := [_choice(1, 0, 2, 1, "Item trading", []), _choice(2, 1, 1, 9, "Listen", [9]),
        _choice(3, 2, 4, 9, "Accept immediately", [9]), _choice(4, 3, 1, 404, "Missing page", [404]),
        _choice(5, 4, 2, 15, "Random candidates", [0, 9]), _choice(6, 5, 99, 0, "Unknown action", [])]
    choices[2].action_param1 = 0
    choices[2].action_param2 = 3
    choices[2].condition = {"quest_id": 0, "quest_step": 3, "enabled_native": false}
    choices[4].random_page_ids = [0, 9, Catalog.NULL_ID, 404]
    return {"source": row.source, "source_sha256": row.source_sha256, "npc_ids": [0],
        "entry_page_id": 1, "entry_page_present": true,
        "pages": [{"native_id": 0, "cases": [{"text": "Page zero", "condition": null, "talks": []}]},
            {"native_id": 1, "cases": [{"text": "Welcome [b]literal[/b]", "condition": {"enabled_native": false, "level": 999}, "talks": choices},
                {"text": "Original fallback", "condition": null, "talks": []}]},
            {"native_id": 9, "cases": [{"text": "What are you looking for?", "condition": null,
                "talks": [_choice(1, 6, 1, 1, "Return", [1])]}]}]}


func _model_checks() -> void:
    var catalog := Catalog.new()
    check(catalog.set_entries(Catalog.QUESTS, [_quest_row()]) and catalog.native_index(Catalog.QUESTS, 0) == 0, "registered quest ID0 retained")
    check(catalog.set_entries(Catalog.DIALOGUES, [_dialogue_row()]) and catalog.native_index(Catalog.DIALOGUES, 0) == 0, "native NPC ID0 retained")
    var unresolved := _dialogue_row()
    unresolved.features = {"commission": null}
    check(catalog.set_entries(Catalog.DIALOGUES, [unresolved]) and Text.dialogue_overview(unresolved).contains("invalid source flag"), "unresolved commission flag stays descriptive and unavailable")
    check(catalog.validate_document(Catalog.QUESTS, _quest_row(), _quest()), "source quest identity and objectives accepted")
    check(catalog.validate_document(Catalog.DIALOGUES, _dialogue_row(), _dialogue()), "native entry page1 and linked page0 accepted: " + catalog.last_error)
    var copy := catalog.entry(Catalog.QUESTS, 0)
    copy.title = "Changed"
    check(catalog.entry(Catalog.QUESTS, 0).title != "Changed", "catalog copies cannot mutate source state")
    check(catalog.browse(Catalog.QUESTS, "literal").total == 1 and catalog.browse(Catalog.QUESTS, "absent").items.is_empty(), "original title/source search")
    var bad := _quest_row()
    bad.data = "../quest_catalog.json"
    check(not catalog.set_entries(Catalog.QUESTS, [bad]) and catalog.count(Catalog.QUESTS) == 1, "unsafe detail path rejected atomically")
    for path: String in ["narrative/quests/../" + "b".repeat(64) + ".json", "res://generated/quest_catalog.json", "narrative/dialogues/" + "b".repeat(64) + ".json", "narrative/quests/" + "B".repeat(64) + ".json", "narrative/quests/" + "b".repeat(64) + ".gd"]:
        check(Catalog.data_path(Catalog.QUESTS, path).is_empty(), "generated detail path containment: " + path)
    bad = _quest_row()
    bad.native_ids = [true]
    check(not catalog.set_entries(Catalog.QUESTS, [bad]), "boolean native ID rejected")
    var duplicate := _quest_row()
    duplicate.data = "narrative/quests/" + "e".repeat(64) + ".json"
    check(not catalog.set_entries(Catalog.QUESTS, [_quest_row(), duplicate]), "ambiguous native quest IDs rejected")
    var many: Array = []
    for index in 85:
        var row := _quest_row()
        row.data = "narrative/quests/%064x.json" % index
        row.native_ids = [index]
        many.append(row)
    check(catalog.set_entries(Catalog.QUESTS, many) and catalog.browse(Catalog.QUESTS).items.size() == 40 and catalog.browse(Catalog.QUESTS, "", 80).items.size() == 5, "catalog pages render at most40 source rows")
    var too_many: Array = []
    too_many.resize(Catalog.MAX_ENTRIES + 1)
    check(not catalog.set_entries(Catalog.QUESTS, too_many), "oversized catalog rejected before row parsing")
    bad = _dialogue()
    bad.pages.append(bad.pages[0].duplicate(true))
    check(not catalog.validate_document(Catalog.DIALOGUES, _dialogue_row(), bad), "duplicate page or incorrect count rejected")
    bad = _dialogue()
    bad.pages[1].cases[0].talks[0].target_page_ids = [9]
    check(not catalog.validate_document(Catalog.DIALOGUES, _dialogue_row(), bad), "market action cannot fabricate page navigation")
    bad = _dialogue()
    bad.pages[1].cases[0].talks[4].target_page_ids = [0, 9, 404]
    check(not catalog.validate_document(Catalog.DIALOGUES, _dialogue_row(), bad), "random page candidates stop at native sentinel")
    bad = _dialogue()
    bad.pages[1].cases[0].talks[0].text = "a".repeat(Catalog.MAX_TEXT + 1)
    check(not catalog.validate_document(Catalog.DIALOGUES, _dialogue_row(), bad), "oversized source text rejected")
    bad = _dialogue()
    bad.pages[1].cases.resize(Catalog.MAX_CASES + 1)
    check(not catalog.validate_document(Catalog.DIALOGUES, _dialogue_row(), bad), "excessive cases rejected")
    bad = _dialogue()
    bad.pages[1].cases[0].talks.resize(Catalog.MAX_CHOICES + 1)
    check(not catalog.validate_document(Catalog.DIALOGUES, _dialogue_row(), bad), "excessive choices rejected")
    bad = _dialogue()
    bad.entry_page_id = 0
    check(not catalog.validate_document(Catalog.DIALOGUES, _dialogue_row(), bad), "entry page cannot silently become minimumID0")
    bad = _dialogue()
    bad.source_sha256 = "f".repeat(64)
    check(not catalog.validate_document(Catalog.DIALOGUES, _dialogue_row(), bad), "mismatched original source rejected")
    bad = _quest()
    bad.limits = {"begin_money": "invalid"}
    check(not catalog.validate_document(Catalog.QUESTS, _quest_row(), bad), "invalid numeric quest metadata rejected before presentation")
    bad = _quest()
    bad.rewards.skill_ids = "invalid"
    check(not catalog.validate_document(Catalog.QUESTS, _quest_row(), bad), "malformed reward list rejected before presentation")
    var path := "user://narrative-size-test.json"
    var file := FileAccess.open(path, FileAccess.WRITE)
    file.store_string('{"size": "bounded"}')
    file.close()
    check(catalog._read_json(path, 10) == null, "file byte limit applied before JSON parsing")
    check(catalog._read_json(path, 128) is Dictionary, "small valid JSON accepted by bounded reader")
    DirAccess.remove_absolute(path)
    check(Text.quest_step(_quest(), 0).contains("Instructor (#0)") and Text.quest_step(_quest(), 0).contains("Source item (#0)"), "zero-ID source objectives and items resolve by original reference")
    check(Text.quest_rewards(_quest()).contains("Experience: 200") and Text.quest_rewards(_quest()).contains("× 20"), "reward data displayed without granting it")


func _panel_checks() -> void:
    var state: Variant = root.get_node("GameState")
    var before_stats: Dictionary = state.stats.duplicate(true)
    var before_inventory: Array = state.ui_state.inventory()
    var before_revision: int = state.ui_state.revision
    var catalog := Catalog.new()
    catalog.set_entries(Catalog.QUESTS, [_quest_row()])
    catalog.set_entries(Catalog.DIALOGUES, [_dialogue_row()])
    var hud := TestHUD.new()
    root.add_child(hud)
    var panel: Variant = load("res://scripts/native_dialogue_panel.gd").new()
    hud.add_child(panel)
    panel.setup(catalog, hud)
    check(panel.open_document(0, _dialogue(), 0), "offline original dialogue can open with NPCID0")
    check(panel.page_id == 1 and panel._page_text.text == "Welcome [b]literal[/b]", "starts explicitly at page1 despite page0 existing")
    check(not panel._page_text.bbcode_enabled and panel._case_picker.item_count == 2, "source markup stays plain and conditional cases remain inspectable")
    var missing_entry := _dialogue()
    missing_entry.pages.remove_at(1)
    missing_entry.entry_page_present = false
    check(not panel.open_document(0, missing_entry, 0) and panel.page_id == 1, "missing entry page never falls back to page0")
    check(panel._choice_list.item_count == 6 and panel.case_index == 0, "stored enabled_native false does not discard a case")
    panel.inspect_choice(0)
    check(panel._follow.disabled and not panel.preview_selected_target() and panel.page_id == 1, "market action has no invented page or transaction")
    panel.inspect_choice(5)
    check(panel._follow.disabled and not panel.preview_selected_target(), "unknown source action has no executable fallback")
    panel.inspect_choice(1)
    check(not panel._follow.disabled and panel.page_id == 1, "selecting a choice only inspects metadata")
    check(panel.preview_selected_target() and panel.page_id == 9 and panel._page_text.text == "What are you looking for?", "explicit preview follows original direct page link")
    check(panel.go_back() and panel.page_id == 1, "back restores source page")
    panel.inspect_choice(3)
    check(panel._follow.disabled and not panel.preview_selected_target(), "missing native target remains unavailable")
    panel.inspect_choice(4)
    check(panel._targets.item_count == 2 and panel.preview_selected_target() and panel.page_id == 0, "random candidates are manual previews and retain valid targetID0")
    panel.go_back()
    panel.inspect_choice(2)
    check(panel._quest_links.item_count == 1 and int(panel._quest_links.get_item_metadata(0)) == 0, "source quest-step referenceID0 remains browsable")
    panel._open_quest()
    check(hud.quest_requests == [0], "quest definition request uses nativeID0, without acceptance")
    for index in 90:
        panel.preview_page(9 if index % 2 == 0 else 1)
    check(panel.history.size() == panel.HISTORY_LIMIT, "cyclic source links cannot grow navigation history without bound")
    check(state.stats == before_stats and state.ui_state.inventory() == before_inventory and state.ui_state.revision == before_revision, "source browsing changes no player state or authoritative revision")
    state.stage = state.Stage.LOGIN
    check(not panel.open_document(0, _dialogue(), 0) and not panel.preview_page(0) and not panel.inspect_choice(0), "live session stage denies offline NPC browsing at action time")
    state.stage = state.Stage.OFFLINE
    hud.queue_free()
    await process_frame


func _installed_checks() -> void:
    if not FileAccess.file_exists(Catalog.INDEX_PATHS[Catalog.QUESTS]) or not FileAccess.file_exists(Catalog.INDEX_PATHS[Catalog.DIALOGUES]):
        print("NATIVE_NARRATIVE_SOURCE_ONLY no generated narrative corpus installed")
        return
    var catalog := Catalog.new()
    catalog.ensure_loaded()
    check(catalog.count(Catalog.QUESTS) == 882 and catalog.count(Catalog.DIALOGUES) == 313, "complete supplied quest/dialogue indexes load")
    var quest := catalog.document(Catalog.QUESTS, catalog.native_index(Catalog.QUESTS, 0))
    check(quest.get("title", "").strip_edges() == "Student's Registration" and quest.get("steps", []).size() == 6, "real registered questID0 resolves six original steps")
    check(Text.quest_rewards(quest).contains("Bread (#4)") and Text.quest_rewards(quest).contains("Experience: 200"), "real source reward references and quantities are readable")
    var merchant := catalog.dialogue_for_npc(196616)
    check(not merchant.is_empty(), "real Grocery Merchant resolves installed original graph")
    if not merchant.is_empty():
        check(Catalog.page(merchant.data, 1).cases[0].text == "Welcome", "original merchant entry text")
        check(Catalog.page(merchant.data, 9).cases[0].text == "What are you looking for?", "original merchant linked page text")
    # Exercise every lazily loaded definition, not just easy display samples.
    for kind: String in [Catalog.QUESTS, Catalog.DIALOGUES]:
        for index in catalog.count(kind):
            check(not catalog.document(kind, index).is_empty(), "%s source detail %d: %s" % [kind, index, catalog.last_error])
    check(catalog._cache.size() <= Catalog.MAX_CACHE, "detail cache remains bounded across the full corpus")
    var main: Variant = (load("res://scenes/main.tscn") as PackedScene).instantiate()
    root.add_child(main)
    await process_frame
    var hud: Variant = main._hud
    var state: Variant = root.get_node("GameState")
    var stats: Dictionary = state.stats.duplicate(true)
    var revision: int = state.ui_state.revision
    check(hud.open_native_dialogue(196616), "real field HUD opens merchant original dialogue")
    check(hud._dialog_mode == "Dialogue" and hud._narrative_view.page_id == 1, "actual HUD binds entry page")
    var panel: Variant = hud._narrative_view
    panel.inspect_choice(1)
    check(panel.preview_selected_target() and panel.page_id == 9, "real merchant conversation follows original link to page9")
    check(hud.open_native_dialogue(196616) and hud._dialog_mode == "Dialogue", "repeated NPC inspection reopens instead of toggling dialogue closed")
    check(not hud.open_native_dialogue(4294967295), "missing original NPC definition returns false")
    state.stage = state.Stage.LOGIN
    check(hud._dialog == null and not hud.open_native_dialogue(196616), "stage change closes preview and denies further NPC open")
    state.stage = state.Stage.OFFLINE
    check(hud.open_native_quest(0), "actual HUD opens source questID0")
    var browser: Variant = hud._narrative_view
    check(browser._list.item_count <= 40 and browser._document.steps.size() == 6, "quest browser binds bounded source list and actual steps")
    for viewport_size: Vector2i in [Vector2i(1280, 720), Vector2i(960, 540), Vector2i(390, 844)]:
        root.content_scale_size = viewport_size
        root.size = viewport_size
        hud._layout()
        for _frame in 4:
            await process_frame
        var bounds: Rect2 = hud._dialog.get_global_rect()
        check(bounds.position.x >= 0 and bounds.position.y >= 0 and bounds.end.x <= viewport_size.x + 1 and bounds.end.y <= viewport_size.y + 1, "quest modal stays in viewport %s" % viewport_size)
        check(hud._dialog.scale.x >= 0.9, "narrative text remains readable without shrinking in %s" % viewport_size)
    state.stage = state.Stage.LOGIN
    var caption: Label = hud._dialog.find_child("DialogStageCaption", true, false)
    check(caption.text.ends_with("LOGIN"), "read-only catalog modal stage caption follows current session")
    state.stage = state.Stage.OFFLINE
    check(hud.open_native_dialogue(196616), "portrait original NPC preview reopens")
    for viewport_size: Vector2i in [Vector2i(390, 844), Vector2i(960, 540)]:
        root.content_scale_size = viewport_size
        root.size = viewport_size
        hud._layout()
        for _frame in 4:
            await process_frame
        var bounds: Rect2 = hud._dialog.get_global_rect()
        check(bounds.position.x >= 0 and bounds.position.y >= 0 and bounds.end.x <= viewport_size.x + 1 and bounds.end.y <= viewport_size.y + 1, "NPC modal stays in viewport %s" % viewport_size)
        check(hud._dialog.scale.x >= 0.9, "NPC text remains readable in %s" % viewport_size)
    check(state.stats == stats and state.ui_state.revision == revision, "real content browse grants no inventory/stats/revision")
    main.queue_free()
    await process_frame


func _run() -> void:
    _model_checks()
    await _panel_checks()
    if "--fixtures-only" not in OS.get_cmdline_user_args():
        await _installed_checks()
    print("NATIVE_NARRATIVE_PASS bounded source catalogs, native IDs, original page links, read-only actions, responsive UI" if failures == 0 else "NATIVE_NARRATIVE_FAILED %d" % failures)
    quit(0 if failures == 0 else 1)
