extends SceneTree
## Merge separately compiled original animation scenes without changing their bone paths.
func _initialize() -> void:
	call_deferred("_merge")

func fail(message: String) -> void:
	push_error(message)
	quit(2)

func _merge() -> void:
	var args := OS.get_cmdline_user_args()
	if args.size() != 2 or not args[1].begins_with("res://generated/") or ".." in args[1]:
		fail("Expected clip list and new generated scene")
		return
	var clips: Variant = JSON.parse_string(FileAccess.get_file_as_string(args[0]))
	if not clips is Array or clips.is_empty():
		fail("Missing clips")
		return
	var base: Node3D = null
	var count := 0
	for item in clips:
		var packed := load(String(item["resource"])) as PackedScene
		if packed == null:
			fail("Invalid source animation scene")
			return
		var scene := packed.instantiate() as Node3D
		var src := scene.get_node("Skeleton3D") as Skeleton3D
		var player := scene.get_node("AnimationPlayer") as AnimationPlayer
		if base == null:
			base = packed.instantiate() as Node3D
			var clear_player := base.get_node("AnimationPlayer") as AnimationPlayer
			for key in clear_player.get_animation_library_list():
				clear_player.remove_animation_library(key)
		var target := base.get_node("Skeleton3D") as Skeleton3D
		if src.get_bone_count() != target.get_bone_count():
			fail("Incompatible clip rig")
			return
		for i in range(src.get_bone_count()):
			if src.get_bone_name(i) != target.get_bone_name(i) or src.get_bone_parent(i) != target.get_bone_parent(i) or not src.get_bone_rest(i).is_equal_approx(target.get_bone_rest(i)):
				fail("Bone identity mismatch")
				return
		var dest := base.get_node("AnimationPlayer") as AnimationPlayer
		var library := AnimationLibrary.new()
		for name in player.get_animation_list():
			if library.add_animation(StringName(name), player.get_animation(name).duplicate(true)) != OK:
				fail("Duplicate clip group")
				return
			count += 1
		if dest.add_animation_library(StringName(item["name"]), library) != OK:
			fail("Duplicate clip library")
			return
		scene.free()
	var result := PackedScene.new()
	if result.pack(base) != OK or ResourceSaver.save(result,args[1]) != OK:
		fail("Cannot save merged clip rig")
		return
	print("CHARACTER_CLIP_LIBRARY_PASS clips=", clips.size(), " groups=", count)
	base.free()
	quit(0)
