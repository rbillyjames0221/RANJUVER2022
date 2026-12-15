extends SceneTree
## Extended offline audit of every packaged player variant and UI atlas region.

func _initialize() -> void:
    call_deferred("_run")


func _art() -> bool:
    var catalog: Variant = root.get_node("AssetCatalog")
    var records: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://generated/ui_registry.json"))
    var sheets := {}
    var layouts := {}
    var matched := 0
    var unresolved := 0
    for record in records.controls:
        layouts[record.source] = true
        if not record.has("texture"):
            continue
        var icon: AtlasTexture = catalog.atlas(record)
        if icon and icon.get_size().x > 0 and icon.get_size().y > 0:
            sheets[icon.atlas.resource_path] = icon.atlas
            matched += 1
        else:
            unresolved += 1
    print("UI_ART crops=", matched, " unresolved=", unresolved, " sheets=", sheets.size(), " layouts=", layouts.size())
    return matched >= 2709 and unresolved <= 61 and sheets.size() >= 83 and layouts.size() >= 36


func _run() -> void:
    if not _art():
        push_error("Original interface texture coverage regressed")
        quit(2)
        return
    var main: Variant = (load("res://scenes/main.tscn") as PackedScene).instantiate()
    root.add_child(main)
    main.set_physics_process(false)
    var count := 0
    var all_clips := {}
    for index in main.roster.size():
        if not main.select_character(index):
            push_error("Unable to select player profile " + str(index))
            quit(2)
            return
        var row: Dictionary = main.roster[index]
        for path in row.clips:
            var clip := str(path).get_basename() + "/whole_body"
            if not main._playback.play(clip):
                push_error("Cannot play " + clip)
                quit(2)
                return
            main._playback.advance(main._playback._length * 0.85)
            all_clips[clip] = true
            count += 1
        for style in main.OUTFITS:
            if not main.wear(style) or main.garment(1) != style or main.garment(2) != style or main.garment(6) != style:
                push_error("Incompatible outfit on " + row.source)
                quit(2)
                return
        await process_frame
    if count < 118 or all_clips.size() < 14 or main._voices.size() < 9:
        push_error("Character clip or audio coverage regressed")
        quit(2)
        return
    print("ALL_PROFILES_PASS combinations=", count, " clips=", all_clips.size(), " voices=", main._voices.size())
    main.queue_free()
    await process_frame
    await create_timer(0.4).timeout
    quit(0)
