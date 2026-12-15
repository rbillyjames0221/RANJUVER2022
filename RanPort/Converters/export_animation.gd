extends SceneTree
## Offline asset compiler: explicit rig + decoded BIN -> native Godot scene.
## Preview only: native upper-body mixing, SQUAD and per-channel wrapping differ.
## godot --headless --path RanGodot --script ../RanPort/Converters/export_animation.gd -- rig.json clip.json res://generated/preview.tscn

func vec(a: Array) -> Vector3:
	return Vector3(float(a[0]), float(a[1]), float(a[2]))

func read_json(path: String) -> Variant:
	return JSON.parse_string(FileAccess.get_file_as_string(path))

func fail(message: String) -> void:
	push_error(message)
	quit(2)

func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	if args.size() != 3 or not args[2].begins_with("res://generated/") or ".." in args[2] or not args[2].ends_with(".tscn"):
		fail("Expected rig JSON, animation JSON, res://generated/*.tscn")
		return
	var rig: Variant = read_json(args[0])
	var clip: Variant = read_json(args[1])
	if not rig is Dictionary or not clip is Dictionary:
		fail("Invalid input JSON")
		return
	if rig.get("status") != "FRAME_HIERARCHY_EXTRACTED_UNVERIFIED" or clip.get("status") != "ANIMATION_KEYS_IR_DECODED_UNVERIFIED":
		fail("Only fully decoded IR is accepted")
		return
	var unit := float(rig["unit_scale"])
	var scene := Node3D.new()
	scene.name = "AssetPreview"
	var skeleton := Skeleton3D.new()
	skeleton.name = "Skeleton3D"
	scene.add_child(skeleton)
	skeleton.owner = scene
	var names := {}
	for frame in rig["frames"]:
		var bone := String(frame["name"])
		var parent := int(frame["parent"])
		var index := skeleton.get_bone_count()
		if bone.is_empty() or ":" in bone or "/" in bone or names.has(bone) or parent >= index or parent < -1:
			scene.free()
			fail("Invalid or duplicate bone: " + bone)
			return
		skeleton.add_bone(bone)
		names[bone] = index
		skeleton.set_bone_parent(index, parent)
		var cols: Array = frame["rest"]["basis_columns"]
		var rest := Transform3D(Basis(vec(cols[0]), vec(cols[1]), vec(cols[2])), vec(frame["rest"]["origin"]))
		skeleton.set_bone_rest(index, rest)
		skeleton.reset_bone_pose(index)
	var player := AnimationPlayer.new()
	player.name = "AnimationPlayer"
	scene.add_child(player)
	player.owner = scene
	var library := AnimationLibrary.new()
	var exported := 0
	for group in clip["groups"]:
		if group["tracks"].is_empty():
			continue
		var anim := Animation.new()
		var duration := 0.0
		var seen := {}
		for track in group["tracks"]:
			var bone := String(track["bone_name"])
			if not names.has(bone) or seen.has(bone):
				scene.free()
				fail("Unresolved or duplicate clip bone: " + bone)
				return
			seen[bone] = true
			var path := NodePath("Skeleton3D:" + bone)
			var channels := [[], [], []]
			var stepped := false
			if not track["matrix"].is_empty():
				stepped = true
				for key in track["matrix"]:
					var m: Array = key["matrix_row_d3dx"]
					var basis := Basis(Vector3(m[0], m[1], -m[2]), Vector3(m[4], m[5], -m[6]), Vector3(-m[8], -m[9], m[10]))
					var scale := basis.get_scale()
					var rotation := basis.get_rotation_quaternion()
					var reconstructed := Basis(rotation).scaled_local(scale)
					if absf(float(m[3])) > 0.0001 or absf(float(m[7])) > 0.0001 or absf(float(m[11])) > 0.0001 or absf(float(m[15])-1.0) > 0.0001 or not reconstructed.is_equal_approx(basis):
						scene.free()
						fail("Non-TRS matrix key: " + bone)
						return
					channels[0].append([key["time_key"], Vector3(m[12], m[13], -m[14]) * unit])
					channels[1].append([key["time_key"], rotation])
					channels[2].append([key["time_key"], scale])
			elif not track["quatpos"].is_empty():
				stepped = true
				for key in track["quatpos"]:
					var q: Array = key["reconstructed_quat_xyzw"]
					var rotation := Quaternion(-q[0], -q[1], q[2], q[3])
					if rotation.length_squared() < 0.000001:
						scene.free()
						fail("Zero quaternion: " + bone)
						return
					var pos := vec(key["translation_d3dx"])
					pos.z = -pos.z
					channels[0].append([key["time_key"], pos * unit])
					channels[1].append([key["time_key"], rotation.normalized()])
					channels[2].append([key["time_key"], vec(key["scale_d3dx"])])
			else:
				for key in track["translation"]:
					var pos := vec(key["xyz_d3dx"])
					pos.z = -pos.z
					channels[0].append([key["time_key"], pos * unit])
				for key in track["rotation"]:
					var q: Array = key["quat_xyzw_d3dx"]
					# Legacy separate rotation path explicitly negates w.
					var rotation := Quaternion(-q[0], -q[1], q[2], -q[3])
					if rotation.length_squared() < 0.000001:
						scene.free()
						fail("Zero quaternion: " + bone)
						return
					channels[1].append([key["time_key"], rotation.normalized()])
				for key in track["scale"]:
					channels[2].append([key["time_key"], vec(key["xyz_d3dx"])])
			var types := [Animation.TYPE_POSITION_3D, Animation.TYPE_ROTATION_3D, Animation.TYPE_SCALE_3D]
			for channel in range(3):
				if channels[channel].is_empty():
					continue
				var id := anim.add_track(types[channel])
				anim.track_set_path(id, path)
				anim.track_set_interpolation_type(id, Animation.INTERPOLATION_NEAREST if stepped else Animation.INTERPOLATION_LINEAR)
				var previous := -1
				for key in channels[channel]:
					var tick := int(key[0])
					if tick <= previous:
						scene.free()
						fail("Duplicate or unsorted key: " + bone)
						return
					previous = tick
					var seconds := tick / 4800.0
					duration = maxf(duration, seconds)
					anim.track_insert_key(id, seconds, key[1])
		if anim.get_track_count() == 0:
			continue
		anim.length = maxf(duration, 1.0 / 4800.0)
		if clip.has("timeline"):
			var timeline: Dictionary = clip["timeline"]
			anim.set_meta("ran_timeline", timeline)
			if timeline.get("loop", false):
				anim.loop_mode = Animation.LOOP_LINEAR
		anim.set_meta("source_sha256", clip["source_sha256"])
		anim.set_meta("original_parity_verified", false)
		if library.add_animation(StringName(group["name"]), anim) != OK:
			scene.free()
			fail("Duplicate animation group")
			return
		exported += 1
	if exported == 0:
		scene.free()
		fail("No usable animation channels")
		return
	player.add_animation_library("", library)
	scene.set_meta("rig_source_sha256", rig["source_sha256"])
	scene.set_meta("preview_only", true)
	var packed := PackedScene.new()
	var result := packed.pack(scene)
	if result == OK:
		result = DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path(args[2].get_base_dir()))
	if result == OK:
		result = ResourceSaver.save(packed, args[2])
	scene.free()
	if result != OK:
		fail("Scene save failed: " + str(result))
		return
	print("NATIVE_ANIMATION_PREVIEW_EXPORTED groups=", exported, " parity_verified=false")
	quit()
