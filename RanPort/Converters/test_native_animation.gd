extends SceneTree
## Headless acceptance test for generated native scenes (not native-engine parity).
func _initialize() -> void:
	call_deferred("_check")

func _check() -> void:
	var args := OS.get_cmdline_user_args()
	if args.size() != 1:
		push_error("Expected generated scene resource path")
		quit(2)
		return
	var packed := load(args[0]) as PackedScene
	if packed == null:
		push_error("Cannot load generated scene")
		quit(2)
		return
	var preview := packed.instantiate()
	root.add_child(preview)
	var skeleton := preview.get_node_or_null("Skeleton3D") as Skeleton3D
	var player := preview.get_node_or_null("AnimationPlayer") as AnimationPlayer
	if skeleton == null or player == null or skeleton.get_bone_count() == 0:
		preview.free()
		push_error("No generated skeleton or animation player")
		quit(2)
		return
	var checked := 0
	var changing := 0
	var groups := 0
	for clip_name in player.get_animation_list():
		var clip := player.get_animation(clip_name)
		if clip == null or clip.length <= 0.0:
			preview.free()
			push_error("Invalid generated clip")
			quit(2)
			return
		groups += 1
		player.play(clip_name)
		for track in range(clip.get_track_count()):
			var path := clip.track_get_path(track)
			var bone := String(path.get_subname(0))
			var index := skeleton.find_bone(bone)
			var count := clip.track_get_key_count(track)
			if index < 0 or count == 0 or String(path.get_concatenated_names()) != "Skeleton3D":
				preview.free()
				push_error("Unbound or empty generated track: " + str(path))
				quit(2)
				return
			# Check native player actually applies an authored key, not merely loads it.
			var key_idx := count / 2
			var time := clip.track_get_key_time(track, key_idx)
			var expected: Variant = clip.track_get_key_value(track, key_idx)
			player.seek(time, true)
			var matched := false
			match clip.track_get_type(track):
				Animation.TYPE_POSITION_3D:
					matched = skeleton.get_bone_pose_position(index).is_equal_approx(expected)
				Animation.TYPE_ROTATION_3D:
					matched = absf(skeleton.get_bone_pose_rotation(index).dot(expected)) > 0.9999
				Animation.TYPE_SCALE_3D:
					matched = skeleton.get_bone_pose_scale(index).is_equal_approx(expected)
			if not matched:
				preview.free()
				push_error("Authored animation key did not reach bone " + bone)
				quit(2)
				return
			if count > 1 and clip.track_get_key_value(track, 0) != clip.track_get_key_value(track, count - 1):
				changing += 1
			checked += 1
		player.stop()
	print("NATIVE_ANIMATION_KEY_PLAYBACK_PASS bones=", skeleton.get_bone_count(), " groups=", groups, " tracks=", checked, " changing_tracks=", changing)
	preview.free()
	quit(0 if checked > 0 and changing > 0 else 2)
