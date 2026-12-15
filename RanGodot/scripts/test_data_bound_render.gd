extends SceneTree
## Real raster captures for review. Run with a rendering display (for example Xvfb).
## Outputs are diagnostic artifacts, never evidence of original visual parity.
var _output := "res://generated/validation/ui"


func _initialize() -> void:
    call_deferred("_run")


func _capture(name: String) -> bool:
    for _frame in 4:
        await process_frame
    await RenderingServer.frame_post_draw
    var image := root.get_texture().get_image()
    if image == null or image.is_empty():
        push_error("UI_RENDER empty raster: " + name)
        return false
    var path := _output.path_join(name + ".png")
    if image.save_png(path) != OK:
        push_error("UI_RENDER could not save " + path)
        return false
    print("UI_RENDER_SAVED ", path, " ", image.get_width(), "x", image.get_height())
    return true


func _run() -> void:
    if DisplayServer.get_name() == "headless":
        push_error("UI_RENDER requires a rendering display; use Xvfb or a desktop session.")
        quit(77)
        return
    var arguments := OS.get_cmdline_user_args()
    if not arguments.is_empty():
        _output = arguments[0]
    DirAccess.make_dir_recursive_absolute(_output)
    root.size = Vector2i(1280, 720)
    root.content_scale_size = Vector2i(1280, 720)
    var main: Variant = (load("res://scenes/main.tscn") as PackedScene).instantiate()
    root.add_child(main)
    await process_frame
    var hud: Variant = main._hud
    var okay := true
    hud._toast_card.hide()
    hud._open_panel("Inventory")
    var inventory: Variant = hud._dialog.find_child("InventoryPanel", true, false)
    inventory.current_tab = 1
    okay = await _capture("inventory_catalog_1280x720") and okay
    hud._open_panel("Skills")
    var skills: Variant = hud._dialog.find_child("SkillsPanel", true, false)
    skills.current_tab = 1
    okay = await _capture("skills_catalog_1280x720") and okay
    hud._open_panel("Map")
    var map_tabs: TabContainer = hud._dialog.find_child("MapTabs", true, false)
    map_tabs.current_tab = 1
    var map_browser: Variant = hud._dialog.find_child("WorldCatalogBrowser", true, false)
    for gate_index in map_browser.catalog.entry(map_browser.selected_native_id).get("gates", []).size():
        if map_browser.catalog.entry(map_browser.selected_native_id).gates[gate_index].can_exit:
            map_browser._gates.select(gate_index)
            map_browser._select_gate(gate_index)
            break
    okay = await _capture("world_catalog_1280x720") and okay
    if main.roster.size() > 8:
        main.select_character(8)
    var options: Array = main.accessory_options() if main.has_method("accessory_options") else []
    if not options.is_empty():
        okay = main.equip_accessory(0) and okay
    hud._open_panel("Character")
    var character: Variant = hud._dialog.find_child("CharacterPanel", true, false)
    character.current_tab = 1
    var wardrobe: Variant = character.find_child("Equipment", true, false)
    wardrobe._spin(0.35)
    if wardrobe._accessory_picker.item_count > 1:
        wardrobe._accessory_picker.select(1)
        wardrobe._accessory_selected(1)
    okay = await _capture("character_appearance_1280x720") and okay
    root.content_scale_size = Vector2i(960, 540)
    root.size = Vector2i(960, 540)
    hud._layout()
    okay = await _capture("character_appearance_960x540") and okay
    root.content_scale_size = Vector2i(390, 844)
    root.size = Vector2i(390, 844)
    hud._open_panel("Inventory")
    inventory = hud._dialog.find_child("InventoryPanel", true, false)
    inventory.current_tab = 1
    hud._layout()
    okay = await _capture("inventory_catalog_390x844") and okay
    hud._open_panel("Map")
    map_tabs = hud._dialog.find_child("MapTabs", true, false)
    map_tabs.current_tab = 1
    hud._layout()
    okay = await _capture("world_catalog_390x844") and okay
    main.queue_free()
    await process_frame
    print("UI_RENDER_PASS seven original-asset UI raster captures" if okay else "UI_RENDER_FAILED")
    quit(0 if okay else 3)
