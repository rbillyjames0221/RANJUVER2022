extends SceneTree

func _initialize() -> void:
    call_deferred("_run")


func _check_portrait_movement(hud: Variant) -> bool:
    var original_size := root.size
    var original_scale := root.content_scale_size
    var desktop_menu: Rect2 = hud.live._menu.get_global_rect()
    var desktop_tray: Rect2 = hud.live._tray.get_global_rect()
    root.content_scale_size = Vector2i(390, 844)
    root.size = Vector2i(390, 844)
    for _frame in 4:
        await process_frame
    hud._layout()
    await process_frame
    var touch: Control = hud._touch_card
    var touch_bounds := touch.get_global_rect()
    if not touch.visible or not root.get_visible_rect().encloses(touch_bounds):
        push_error("Portrait movement controls are outside the viewport")
        return false
    for ribbon: Control in [hud.live._menu, hud.live._tray]:
        if touch_bounds.intersects(ribbon.get_global_rect()):
            push_error("Portrait menu or quick slots cover movement controls")
            return false
    var directions := {"▲": Vector2.UP, "◀": Vector2.LEFT, "▶": Vector2.RIGHT, "▼": Vector2.DOWN}
    var checked := 0
    for button: Button in touch.find_children("*", "Button", true, false):
        if not directions.has(button.text):
            continue
        var center := button.get_global_rect().get_center()
        var motion := InputEventMouseMotion.new()
        motion.position = center
        motion.global_position = center
        root.push_input(motion, true)
        var click := InputEventMouseButton.new()
        click.button_index = MOUSE_BUTTON_LEFT
        click.button_mask = MOUSE_BUTTON_MASK_LEFT
        click.position = center
        click.global_position = center
        click.pressed = true
        root.push_input(click, true)
        await process_frame
        if hud.touch_direction != directions[button.text]:
            push_error("Portrait movement button did not receive input: " + button.text)
            return false
        click = click.duplicate()
        click.pressed = false
        click.button_mask = 0
        root.push_input(click, true)
        await process_frame
        if hud.touch_direction != Vector2.ZERO:
            push_error("Portrait movement button did not release: " + button.text)
            return false
        checked += 1
    if checked != 4:
        push_error("Portrait movement controls are incomplete")
        return false
    root.content_scale_size = original_scale
    root.size = original_size
    for _frame in 4:
        await process_frame
    hud._layout()
    await process_frame
    if not hud.live._menu.get_global_rect().is_equal_approx(desktop_menu) or not hud.live._tray.get_global_rect().is_equal_approx(desktop_tray):
        push_error("Desktop menu or quick-slot layout changed after portrait resize")
        return false
    return true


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
    await process_frame
    if not await _check_portrait_movement(hud):
        quit(2)
        return
    print("PLAYER_UI_PASS wardrobe, map change, run, attack, vitals, quick slots, lighting, portrait movement input")
    main.queue_free()
    await process_frame
    await create_timer(0.25).timeout
    quit(0)
