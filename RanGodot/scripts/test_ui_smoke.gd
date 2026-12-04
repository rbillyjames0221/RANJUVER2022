extends SceneTree
## UI interactivity smoke: off-line only; uses generated REAL UI/text catalogs.
## Verifies every shipped HUD panel can open/close in Godot, not original MMO parity.

const PANELS := ["Inventory", "Character", "Assets", "Controls", "Quests", "Settings", "Party"]


func _initialize() -> void:
    call_deferred("_run_smoke")


func _run_smoke() -> void:
    var failures := 0
    var source: Resource = load("res://scenes/main.tscn")
    if not source is PackedScene:
        push_error("RAN_UI_SMOKE_FAILURE missing main scene")
        quit(2)
        return
    var main_node: Node = (source as PackedScene).instantiate()
    root.add_child(main_node)
    await process_frame
    var layer: Variant = main_node.get("_hud")
    if not layer is CanvasLayer:
        push_error("RAN_UI_SMOKE_FAILURE missing HUD layer")
        quit(2)
        return
    var hud: CanvasLayer = layer
    for mode in PANELS:
        hud.call("_open_panel", mode)
        await process_frame
        var dialog: Variant = hud.get("_dialog")
        if dialog == null or not dialog is PanelContainer:
            push_error("RAN_UI_SMOKE_FAILURE failed to open " + mode)
            failures += 1
            continue
        print("RAN_UI_SMOKE_OK opened ", mode)
        hud.call("close_panel")
        await process_frame
        if hud.get("_dialog") != null:
            push_error("RAN_UI_SMOKE_FAILURE failed to close " + mode)
            failures += 1
    var catalog: Node = root.get_node_or_null("AssetCatalog")
    if catalog == null or catalog.get("ui_controls").size() == 0:
        push_error("RAN_UI_SMOKE_FAILURE original control IDs unavailable")
        failures += 1
    else:
        print("RAN_UI_SMOKE_OK original UI IDs available")
    var text_registry: Variant = catalog.get("text_by_id") if catalog != null else {}
    if text_registry is Dictionary and text_registry.is_empty():
        push_error("RAN_UI_SMOKE_FAILURE original localized TEXT values unavailable")
        failures += 1
    root.size = Vector2i(390, 844)
    hud.call("_layout")
    hud.call("_open_panel", "Controls")
    await process_frame
    var mobile_dialog: Variant = hud.get("_dialog")
    if mobile_dialog == null or mobile_dialog.scale.x <= 0 or mobile_dialog.scale.x > 1.0:
        push_error("RAN_UI_SMOKE_FAILURE portrait controls modal scale invalid")
        failures += 1
    else:
        print("RAN_UI_SMOKE_OK portrait dialog scale=", mobile_dialog.scale)
    hud.call("close_panel")
    main_node.queue_free()
    await process_frame
    if failures > 0:
        print("RAN_UI_SMOKE_FAILURE total=", failures)
        quit(3)
    else:
        print("RAN_UI_SMOKE_OK 7 client panels and responsive UI")
        quit(0)
