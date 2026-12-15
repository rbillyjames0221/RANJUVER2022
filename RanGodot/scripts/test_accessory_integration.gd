extends SceneTree
## Exercise field selection and the real wardrobe clone with all six source links.
const Wardrobe := preload("res://scripts/wardrobe.gd")
var _old_nodes: Array[WeakRef] = []
var _checks := 0


func _initialize() -> void:
    call_deferred("_run")


func _check(condition: bool, message: String) -> bool:
    _checks += 1
    if not condition:
        push_error("ACCESSORY_INTEGRATION_FAILED: " + message)
        quit(2)
    return condition


func _remember(wardrobe: Control) -> void:
    if is_instance_valid(wardrobe._preview_rig):
        _old_nodes.append(weakref(wardrobe._preview_rig))


func _visible_style(body: Node3D, slot: int, style: String) -> bool:
    var count := 0
    for node in body.get_children():
        if node is MeshInstance3D and int(node.get_meta("slot", -1)) == slot and node.visible:
            if String(node.get_meta("style")) != style:
                return false
            count += 1
    return count == 1


func _run() -> void:
    var main: Variant = (load("res://scenes/main.tscn") as PackedScene).instantiate()
    root.add_child(main)
    main.set_physics_process(false)
    var wardrobe := Wardrobe.new()
    root.add_child(wardrobe)
    wardrobe.setup(main, false)
    wardrobe.set_process(false)
    var profiles := {}
    for i in range(main.roster.size()):
        var gender: String = main.roster[i].source.substr(2, 1)
        if not profiles.has(gender):
            profiles[gender] = i
    if not _check(profiles.has("m") and profiles.has("w"), "Missing original male/female profiles"):
        return
    for gender in ["m", "w"]:
        _remember(wardrobe)
        _old_nodes.append(weakref(main._avatar))
        _old_nodes.append(weakref(wardrobe._model))
        if not _check(main.select_character(profiles[gender]), "Character switch failed"):
            return
        var options: Array = main.accessory_options()
        if not _check(options.size() == 3 and main._accessory_rig.entries().is_empty(), "Wrong gender options or retained previous equipment"):
            return
        if not _check(main.wear("vestschoollook"), "Initial real outfit selection failed"):
            return
        for i in range(options.size()):
            _remember(wardrobe)
            if not _check(main.equip_accessory(i), "Could not equip source " + String(options[i].id)):
                return
        if not _check(main._accessory_rig.entries().size() == 3 and wardrobe._preview_rig.entries().size() == 3,
                "Field/wardrobe accessories differ"):
            return
        if not _check(main.play_action(0) and String(main._accessory_rig._equipped[4].driver.current).contains("_attack/"),
                "Field attack did not select the native accessory clip"):
            return
        main._playback.play(main._playback.find_clip("_stay"), 0.0)
        _remember(wardrobe)
        if not _check(main.wear("badschoollook", 1) and main.garment(1) == "badschoollook"
                and wardrobe._preview_rig.base_style(1) == "badschoollook", "Mask erased underlying garment selection"):
            return
        for rig in [main._accessory_rig, wardrobe._preview_rig]:
            if not _check(rig._equipped.has(1) and is_instance_valid(rig._equipped[1].mask), "Native torso mask missing"):
                return
        main._playback.advance(0.28)
        main._accessory_rig.advance(0.28)
        wardrobe._player.advance(0.28)
        wardrobe._preview_rig.advance(0.28)
        _remember(wardrobe)
        if not _check(main.unequip_accessory(1), "Cloak removal failed"):
            return
        if not _check(_visible_style(main._avatar, 1, "badschoollook") and _visible_style(wardrobe._model, 1, "badschoollook"),
                "Field or clone did not restore selected original top"):
            return
        for slot in [8, 4]:
            _remember(wardrobe)
            if not _check(main.unequip_accessory(slot), "Accessory removal failed"):
                return
        if not _check(main._accessory_rig.entries().is_empty() and wardrobe._preview_rig.entries().is_empty(),
                "Removal left an accessory on field/clone"):
            return
        await process_frame
        # The initial model is reused for the first same-profile refresh.
        for ref in _old_nodes:
            var node: Variant = ref.get_ref()
            if is_instance_valid(node) and node != wardrobe._model and node != main._avatar:
                if not _check(false, "Replaced avatar or wardrobe controller leaked"):
                    return
        _old_nodes.clear()
    _old_nodes.append(weakref(wardrobe._model))
    _old_nodes.append(weakref(wardrobe._preview_rig))
    _old_nodes.append(weakref(main._avatar))
    wardrobe.queue_free()
    main.queue_free()
    await process_frame
    await process_frame
    for ref in _old_nodes:
        if not _check(ref.get_ref() == null, "Closing preview left a source model/controller alive"):
            return
    print("ACCESSORY_INTEGRATION_PASS profiles=2 links=6 checks=", _checks)
    quit(0)
