extends Node3D
## Optional real-source rig REST-PREVIEW. Constructs a native Skeleton3D
## from RanPort's decoded X Frame matrices and visible bone-position markers.
## Scale is normalized for viewing ONLY, never copied into gameplay animation.
## Does not bind a MeshInstance3D / Skin or claim source animation parity.

const BUILDER = preload("res://scripts/legacy_x_skeleton.gd")

var has_original_rig: bool = false
var last_error: String = ""
var bone_count: int = 0
var source_sha256: String = ""


func load_source(path: String) -> bool:
    if not FileAccess.file_exists(path):
        last_error = "No hydrated source rig at " + path
        return false
    var data: Variant = JSON.parse_string(FileAccess.get_file_as_string(path))
    if not data is Dictionary:
        last_error = "Invalid native X hierarchy JSON"
        return false
    var skeleton: Skeleton3D = BUILDER.create_rest_skeleton(data)
    if skeleton == null:
        last_error = "Original Frame rest hierarchy failed validation"
        return false
    for child in get_children():
        remove_child(child)
        child.queue_free()
    skeleton.name = "OriginalXFrames_Skeleton3D_NO_SKIN"
    add_child(skeleton)
    has_original_rig = true
    bone_count = skeleton.get_bone_count()
    source_sha256 = str(data.get("source_sha256", ""))
    _make_gizmos(skeleton)
    return true


func _make_gizmos(skeleton: Skeleton3D) -> void:
    var points: Array[Vector3] = []
    var minimum := Vector3(INF, INF, INF)
    var maximum := Vector3(-INF, -INF, -INF)
    for i in range(skeleton.get_bone_count()):
        var point: Vector3 = skeleton.get_bone_global_rest(i).origin
        points.append(point)
        minimum = minimum.min(point)
        maximum = maximum.max(point)
    if points.is_empty():
        return
    var center: Vector3 = (minimum + maximum) * 0.5
    var extent: Vector3 = maximum - minimum
    var longest: float = maxf(extent.x, maxf(extent.y, extent.z))
    # This view-only scale has no relationship to actual RAN world units.
    var visual_scale: float = 2.6 / longest if longest > 0.0001 else 1.0
    visual_scale = clampf(visual_scale, 0.00001, 10000.0)
    var mesh := ImmediateMesh.new()
    mesh.surface_begin(Mesh.PRIMITIVE_LINES)
    for i in range(points.size()):
        var parent: int = skeleton.get_bone_parent(i)
        if parent < 0 or parent >= points.size():
            continue
        mesh.surface_add_vertex((points[parent] - center) * visual_scale + Vector3(0, 1.7, 0))
        mesh.surface_add_vertex((points[i] - center) * visual_scale + Vector3(0, 1.7, 0))
    mesh.surface_end()
    var material := StandardMaterial3D.new()
    material.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
    material.albedo_color = Color(0.34, 0.83, 0.99)
    var line_node := MeshInstance3D.new()
    line_node.name = "OriginalFrameLinks_Unverified"
    line_node.mesh = mesh
    line_node.material_override = material
    add_child(line_node)
    var joint := SphereMesh.new()
    joint.radius = 0.045
    joint.height = 0.09
    var marker_material := StandardMaterial3D.new()
    marker_material.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
    marker_material.albedo_color = Color(1.0, 0.78, 0.36)
    for i in range(points.size()):
        var dot := MeshInstance3D.new()
        dot.name = "Frame_%d_%s" % [i, skeleton.get_bone_name(i)]
        dot.mesh = joint
        dot.material_override = marker_material
        dot.position = (points[i] - center) * visual_scale + Vector3(0, 1.7, 0)
        add_child(dot)
