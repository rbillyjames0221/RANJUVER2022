extends SceneTree
## Source-parameter preview, not original D3D simulation or timing parity.
var visual_count := 0
var blocked_count := 0
var sequence := 0
var scene_root: Node3D

func _initialize() -> void:
	call_deferred("_run")

func vec(a: Array) -> Vector3:
	return Vector3(float(a[0]),float(a[1]),-float(a[2]))

func matrix_transform(a: Array) -> Transform3D:
	return Transform3D(Basis(Vector3(a[0],a[1],-a[2]),Vector3(a[4],a[5],-a[6]),Vector3(-a[8],-a[9],a[10])),Vector3(a[12],a[13],-a[14]))

func color_of(a: Array) -> Color:
	return Color(a[0],a[1],a[2],a[3])

func material_of(n: Dictionary) -> StandardMaterial3D:
	if not n.has("preview_png"):
		return null
	var image := Image.load_from_file(String(n["preview_png"]))
	if image == null or image.is_empty():
		return null
	var material := StandardMaterial3D.new()
	material.albedo_texture = ImageTexture.create_from_image(image)
	material.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	material.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	material.cull_mode = BaseMaterial3D.CULL_DISABLED
	material.albedo_color = color_of(n["color_start"])
	return material

func attach(parent: Node3D, child: Node3D) -> void:
	parent.add_child(child)
	child.owner = scene_root

func compile_node(n: Variant, parent: Node3D) -> void:
	if n == null:
		return
	sequence += 1
	var group := Node3D.new()
	group.name = "Effect_%d_%s" % [sequence,n["type_name"]]
	group.set_meta("native_type",n["type"])
	group.set_meta("native_version",n["version"])
	attach(parent,group)
	var supported: bool = n.get("preview_supported",false)
	if supported:
		group.transform = matrix_transform(n["matrix"])
		group.set_meta("native_begin",n["begin"])
		group.set_meta("native_lifetime",n["lifetime"])
	var made := false
	if supported and int(n["type"]) == 2:
		var m := material_of(n)
		if m != null:
			var p := CPUParticles3D.new()
			p.name = "ParticlePreview"
			p.lifetime = clampf(float(n["particle_life"]),0.01,120.0)
			p.amount = clampi(ceili(float(n["particles_per_second"])*p.lifetime),1,20000)
			p.emitting = true
			p.gravity = vec(n["gravity_start"])
			var speed := maxf(0.0,float(n["speed"]))
			var variation := absf(float(n["speed_var"]))
			p.initial_velocity_min = maxf(0.0,speed-variation)
			p.initial_velocity_max = speed+variation
			p.emission_shape = CPUParticles3D.EMISSION_SHAPE_BOX
			p.emission_box_extents = vec(n["range"]).abs()
			var quad := QuadMesh.new()
			var size := maxf(0.001,absf(float(n["size_curve"][0])))
			quad.size = Vector2(size,size)
			m.billboard_mode = BaseMaterial3D.BILLBOARD_ENABLED
			quad.material = m
			p.mesh = quad
			attach(group,p)
			made = true
	elif supported and int(n["type"]) == 3:
		var m := material_of(n)
		if m != null:
			var ground := MeshInstance3D.new()
			ground.name = "GroundPreview"
			var plane := PlaneMesh.new()
			var size := maxf(0.001,absf(float(n["size"][0])))
			plane.size = Vector2(size,size)
			plane.material = m
			ground.mesh = plane
			ground.position.y = float(n["height"][0])
			attach(group,ground)
			made = true
	elif supported and int(n["type"]) == 19:
		var light := OmniLight3D.new()
		light.name = "PointLightPreview"
		light.light_color = color_of(n["color"])
		light.light_energy = maxf(0.0,float(n["power"][0]))
		light.omni_range = maxf(0.01,absf(float(n["scale"][0])))
		attach(group,light)
		made = true
	if made:
		visual_count += 1
	else:
		blocked_count += 1
		group.set_meta("preview_blocked",true)
	compile_node(n.get("child"),group)
	compile_node(n.get("sibling"),parent)

func _run() -> void:
	var args := OS.get_cmdline_user_args()
	if args.size() != 2 or not args[1].begins_with("res://generated/") or ".." in args[1]:
		quit(2)
		return
	var data: Variant = JSON.parse_string(FileAccess.get_file_as_string(args[0]))
	if not data is Dictionary or not data.has("root"):
		quit(2)
		return
	scene_root = Node3D.new()
	scene_root.name = "OriginalEffectPreview"
	scene_root.set_meta("original_parity_verified",false)
	scene_root.position = vec(data["local"])
	compile_node(data["root"],scene_root)
	var packed := PackedScene.new()
	if visual_count == 0 or packed.pack(scene_root) != OK or ResourceSaver.save(packed,args[1],ResourceSaver.FLAG_BUNDLE_RESOURCES) != OK:
		push_error("No supported native effect preview or save failed")
		quit(2)
		return
	scene_root.free()
	var saved := load(args[1]) as PackedScene
	if saved == null:
		quit(2)
		return
	var restored := saved.instantiate()
	var visuals := restored.find_children("*","CPUParticles3D",true,false).size()+restored.find_children("*","MeshInstance3D",true,false).size()+restored.find_children("*","OmniLight3D",true,false).size()
	restored.free()
	if visuals != visual_count:
		quit(2)
		return
	print("NATIVE_EGP_PREVIEW_PASS visuals=",visual_count," blocked=",blocked_count)
	quit(0)
