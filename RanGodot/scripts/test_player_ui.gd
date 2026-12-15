extends SceneTree

func _initialize() -> void:
    call_deferred("_run")

func _run() -> void:
    var main: Variant = (load("res://scenes/main.tscn") as PackedScene).instantiate()
    root.add_child(main)
    await process_frame
    var hud: Variant = main._hud
    if not hud.live or hud.live._bars.size() != 5 or hud._minimap._polygons.is_empty():
        push_error("Missing gauges or field navigation")
        quit(2)
        return
    for pair in hud.live._bars.values():
        if not pair[0].texture_progress:
            push_error("Missing original gauge texture")
            quit(2)
            return
    hud.live._controls.Inventory.pressed.emit()
    await process_frame
    var clothing: Variant = hud._dialog.find_child("Equipment", true, false)
    if not clothing or clothing._picker.item_count != main.roster.size():
        push_error("Wardrobe not wired")
        quit(2)
        return
    clothing._picker.item_selected.emit(8)
    clothing._buttons[1].pressed.emit()
    clothing._spin(0.3)
    await process_frame
    if main.selected != 8 or main.garment(1) != "badschoollook" or main.garment(6) != "vestschoollook" or clothing._model.rotation.y < 0.25:
        push_error("Incorrect character or garment")
        quit(2)
        return
    for node in clothing._model.get_children():
        if node is MeshInstance3D and node.visible != (node.get_meta("style") == main.garment(node.get_meta("slot"))):
            push_error("Field and equipment view differ")
            quit(2)
            return
    hud.close_panel()
    await process_frame
    hud.live._controls.Map.pressed.emit()
    var selector: OptionButton = hud._dialog.find_child("WorldSelector", true, false)
    if not selector or selector.item_count != main.maps.size() or selector.item_count < 6:
        push_error("Map count")
        quit(2)
        return
    selector.item_selected.emit(1)
    await process_frame
    var travel_deadline := Time.get_ticks_msec() + 30000
    while main.world_loading and Time.get_ticks_msec() < travel_deadline:
        await process_frame
    hud.live._actions[0].pressed.emit()
    if main.map_index != 1 or hud._dialog or hud._minimap._region != main._region or not str(main._playback.current).ends_with("_att01/whole_body"):
        push_error("Travel or animation command failed")
        quit(2)
        return
    hud.live._controls.Run.pressed.emit()
    if not main.walking or main.wear("badschoollook", 7) or main.switch_world(99) or main.select_character(-1):
        push_error("Invalid selection or movement mode")
        quit(2)
        return
    hud.live._controls.Skills.pressed.emit()
    hud.live.assign(3)
    hud.live._actions[9].pressed.emit()
    if hud.live.bindings[9] != 3:
        push_error("Cannot assign quick slot 0")
        quit(2)
        return
    var click := InputEventMouseButton.new()
    click.button_index = MOUSE_BUTTON_RIGHT
    click.pressed = true
    hud.live._actions[9].gui_input.emit(click)
    if hud.live.bindings[9] != -1:
        push_error("Cannot clear quick slot 0")
        quit(2)
        return
    hud._open_panel("Environment")
    main.set_lighting(18, 0.35)
    if not main._environment.fog_enabled or main.hour != 18:
        push_error("Lighting controls failed")
        quit(2)
        return
    hud.close_panel()
    print("PLAYER_UI_PASS wardrobe, map change, run, attack, vitals, quick slots, lighting")
    main.queue_free()
    await process_frame
    await create_timer(0.25).timeout
    quit(0)
