extends SceneTree
## Actual original quest/dialogue raster captures, not legacy visual parity.
var _output := "res://generated/validation/narrative-ui"


func _initialize() -> void:
    call_deferred("_run")


func _capture(filename: String) -> bool:
    for _frame in 5:
        await process_frame
    await RenderingServer.frame_post_draw
    var raster := root.get_texture().get_image()
    if raster == null or raster.is_empty():
        push_error("NARRATIVE_RENDER empty raster: " + filename)
        return false
    var path := _output.path_join(filename + ".png")
    if raster.save_png(path) != OK:
        push_error("NARRATIVE_RENDER cannot save: " + path)
        return false
    print("NARRATIVE_RENDER_SAVED ", path, " ", raster.get_width(), "x", raster.get_height())
    return true


func _run() -> void:
    if DisplayServer.get_name() == "headless":
        push_error("NARRATIVE_RENDER requires a rendering display; use Xvfb or a desktop.")
        quit(77)
        return
    var arguments := OS.get_cmdline_user_args()
    if not arguments.is_empty():
        _output = arguments[0]
    DirAccess.make_dir_recursive_absolute(_output)
    root.content_scale_size = Vector2i(1280, 720)
    root.size = Vector2i(1280, 720)
    var main: Variant = (load("res://scenes/main.tscn") as PackedScene).instantiate()
    root.add_child(main)
    await process_frame
    var hud: Variant = main._hud
    hud._toast_card.hide()
    var okay: bool = hud.open_native_quest(0)
    if not okay:
        push_error("NARRATIVE_RENDER requires the installed original narrative catalogs.")
        main.queue_free()
        await process_frame
        quit(3)
        return
    okay = await _capture("quest_original_overview_1280x720") and okay
    var browser: Variant = hud._narrative_view
    browser._steps.select(1)
    browser._select_step(1)
    okay = await _capture("quest_original_step_1280x720") and okay
    okay = hud.open_native_dialogue(196616) and okay
    var dialogue: Variant = hud._narrative_view
    dialogue.inspect_choice(0)
    okay = await _capture("merchant_dialogue_entry_1280x720") and okay
    dialogue.inspect_choice(1)
    okay = dialogue.preview_selected_target() and okay
    okay = await _capture("merchant_dialogue_links_1280x720") and okay
    root.content_scale_size = Vector2i(960, 540)
    root.size = Vector2i(960, 540)
    hud._layout()
    okay = await _capture("merchant_dialogue_links_960x540") and okay
    root.content_scale_size = Vector2i(390, 844)
    root.size = Vector2i(390, 844)
    hud._layout()
    okay = await _capture("merchant_dialogue_links_390x844") and okay
    okay = hud.open_native_quest(0) and okay
    browser = hud._narrative_view
    browser._steps.select(1)
    browser._select_step(1)
    hud._layout()
    okay = await _capture("quest_original_step_390x844") and okay
    main.queue_free()
    await process_frame
    print("NARRATIVE_RENDER_PASS seven original-content raster captures" if okay else "NARRATIVE_RENDER_FAILED")
    quit(0 if okay else 3)
