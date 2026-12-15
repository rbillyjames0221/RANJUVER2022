extends SceneTree
const Catalog := preload("res://scripts/world_catalog.gd")
var failures := 0

class TestField:
    extends Node
    signal world_loading_changed(index: int, progress: float)
    var maps: Array = [{"source": "origin.wld0", "scene": "world.tscn"}]
    var world_loading := false

class TestHUD:
    extends CanvasLayer
    var requests: Array[int] = []
    func _label(value: String, font_size: int = 13) -> Label:
        var label := Label.new()
        label.text = value
        label.add_theme_font_size_override("font_size", font_size)
        return label
    func _button(value: String) -> Button:
        var button := Button.new()
        button.text = value
        return button
    func _travel(index: int) -> void:
        requests.append(index)


func _initialize() -> void:
    call_deferred("_run")


func check(condition: bool, message: String) -> void:
    if not condition:
        failures += 1
        push_error("WORLD_CATALOG_UI: " + message)


func _exists(path: String) -> bool:
    return path in ["res://generated/world.tscn", "res://generated/explicit.tscn"]


func _fixtures() -> Array:
    return [
        {"native_id": 0, "name": "Origin", "used": true, "world_file": "ORIGIN.WLD", "runtime_flags": {"peace_zone": true, "move": true},
            "level": {"spawn_schedule_count": 5, "gates": [
                {"gate_id": 0, "name": "Entrance", "can_enter": true, "can_exit": false, "target_map_id": 0, "target_gate_id": 0, "spawn_positions": [[1, 2, 3]]},
                {"gate_id": 1, "name": "Disabled destination", "can_enter": true, "can_exit": true, "target_map_id": 1, "target_gate_id": 4, "spawn_positions": []}]}},
        {"native_id": 1, "name": "Disabled", "used": false, "world_file": "Origin.wld0",
            "level": {"spawn_schedule_count": 0, "gates": [{"gate_id": 4, "name": "Return", "can_exit": true, "can_enter": true, "target_map_id": 0, "target_gate_id": 0}]}},
        {"native_id": 2, "name": "Not installed", "used": true, "world_file": "missing.wld0"},
        {"native_id": 3, "name": "Explicit preview", "used": true, "world_file": "unrelated.wld", "preview_scene": "explicit.tscn"},
        {"native_id": 4, "name": "Unsafe preview", "used": true, "world_file": "origin.wld", "preview_scene": "../scenes/main.tscn"}
    ]


func _run() -> void:
    var catalog := Catalog.new()
    var roster := [{"source": "origin.wld0", "scene": "world.tscn"}, {"source": "different.wld0", "scene": "explicit.tscn"}]
    check(catalog.set_maps(_fixtures()), "valid compact metadata accepted")
    check(catalog.count() == 5 and catalog.entry(0).name == "Origin", "native map ID0 retained")
    check(catalog.preview(0, roster, _exists).index == 0, "case-insensitive WLD/WLD0 stem resolves to installed preview")
    check(catalog.preview(3, roster, _exists).index == 1, "explicit converted scene resolves independently of source stem")
    check(not catalog.preview(2, roster, _exists).installed, "unavailable original map does not invent a scene")
    check(not catalog.preview(4, roster, _exists).installed, "invalid explicit scene cannot fall back to unrelated valid source")
    check(not catalog.preview(0, roster + [roster[0]], _exists).installed, "ambiguous scene mappings fail closed")
    check(catalog.can_preview(0, roster, true, false, _exists), "installed ID0 map can open offline")
    check(not catalog.can_preview(1, roster, true, false, _exists), "disabled source map cannot open through native browser")
    check(not catalog.can_preview(0, roster, false, false, _exists) and not catalog.can_preview(0, roster, true, true, _exists), "live mode and loading both block travel")
    check(catalog.gate_description(1, 0).contains("Exit to Origin"), "gate target ID0 resolves to the real map name")
    check(not catalog.gate_description(0, 0).contains("Exit to Origin"), "entrance-only placeholder target is not an outgoing transition")
    check(catalog.gate_description(0, 1).contains("disabled"), "disabled gate destination remains explicit")
    check(catalog.rule_text(0) == "Peace zone" and catalog.entry(0).spawn_schedule_count == 5, "native flags and schedule counts retained")
    var duplicate := _fixtures()
    duplicate.append(duplicate[0])
    check(not catalog.set_maps(duplicate) and catalog.count() == 5, "duplicate native IDs rejected atomically")
    check(not catalog.set_maps([{"native_id": true, "used": true}]), "boolean cannot masquerade as native map ID")
    check(catalog.browse(roster, "Origin", 0, 0, _exists).total == 3, "search source name and WLD filename")
    check(catalog.browse(roster, "", 1, 0, _exists).total == 3, "installed filter uses verified scene presence")
    var many := []
    for index in 85:
        many.append({"native_id": index, "name": "Map %d" % index, "used": true})
    check(catalog.set_maps(many), "bounded page fixture accepted")
    check(catalog.browse([], "", 0, 0).items.size() == 40 and catalog.browse([], "", 0, 80).items.size() == 5, "map list only builds forty records per page")
    var original := Catalog.new()
    check(original.load_catalog() and original.count() == 120, "real original map catalog loads all120 entries")
    check(original.entry(0).name == "SG_Campus1F", "real original map zero has its source identity")
    var field := TestField.new()
    root.add_child(field)
    var hud := TestHUD.new()
    root.add_child(hud)
    var browser: Variant = load("res://scripts/world_catalog_browser.gd").new()
    hud.add_child(browser)
    browser.setup(field, hud)
    check(browser.catalog.count() == 120 and browser._maps.item_count == 40, "native browser initially renders a bounded real page")
    browser.catalog.set_maps(_fixtures())
    browser._refresh()
    check(browser.selected_native_id == 0 and not browser._travel.disabled, "native zero selection activates installed preview")
    browser._gates.item_selected.emit(0)
    browser._gates.item_selected.emit(1)
    check(hud.requests.is_empty(), "inspecting gates never travels")
    browser._travel.pressed.emit()
    check(hud.requests == [0], "only explicit preview action dispatches existing roster index")
    browser._maps.item_selected.emit(1)
    browser._travel.pressed.emit()
    check(browser._travel.disabled and hud.requests.size() == 1, "disabled-map click cannot bypass button state")
    browser._maps.item_selected.emit(2)
    browser._travel.pressed.emit()
    check(browser._travel.disabled and hud.requests.size() == 1, "uninstalled-map click cannot bypass button state")
    browser._maps.item_selected.emit(0)
    field.world_loading = true
    field.world_loading_changed.emit(0, 0.5)
    browser._travel.pressed.emit()
    check(browser._travel.disabled and hud.requests.size() == 1, "loading blocks duplicate requests")
    field.world_loading = false
    field.world_loading_changed.emit(0, 1.0)
    var game_state := root.get_node("GameState")
    game_state.set("stage", 1)
    game_state.emit_signal("stage_changed", "LOGIN")
    browser._travel.pressed.emit()
    check(browser._travel.disabled and hud.requests.size() == 1, "online stage blocks native preview travel")
    game_state.set("stage", 0)
    game_state.emit_signal("stage_changed", "OFFLINE")
    browser._search.text = "Not installed"
    browser._search_changed("Not installed")
    check(browser._maps.item_count == 1 and browser.selected_native_id == 2 and browser._travel.disabled, "search retains unavailable state without generating a level")
    hud.queue_free()
    field.queue_free()
    await process_frame
    print("WORLD_CATALOG_UI_PASS 120 original maps, bounded paging, native ID 0, gate links, unavailable/disabled/live/loading guards" if failures == 0 else "WORLD_CATALOG_UI_FAILED %d" % failures)
    quit(0 if failures == 0 else 3)
