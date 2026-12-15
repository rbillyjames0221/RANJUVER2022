extends RefCounted
## Builds a Skeleton3D rest-pose inspection node from RanPort x_skeleton IR.
## No MeshInstance3D, skinning weights, animation or gameplay is inferred.
## The reflected-axis profile remains UNVERIFIED against original DX9 output.

const MAX_BONES: int = 4096


static func create_rest_skeleton(rig: Dictionary) -> Skeleton3D:
    if int(rig.get("schema_version", -1)) != 1:
        return null
    if str(rig.get("status", "")) != "FRAME_HIERARCHY_EXTRACTED_UNVERIFIED":
        return null
    var frames: Array = rig.get("frames", [])
    if frames.is_empty() or frames.size() > MAX_BONES:
        return null
    var skeleton := Skeleton3D.new()
    skeleton.name = "UNVERIFIED_RAN_REST_HIERARCHY"
    var names: Dictionary = {}
    for i in range(frames.size()):
        var frame: Variant = frames[i]
        if not frame is Dictionary:
            skeleton.free()
            return null
        var parent: int = int(frame.get("parent", -2))
        var name_value: String = str(frame.get("name", ""))
        if int(frame.get("index", -1)) != i or name_value.is_empty() or names.has(name_value.to_lower()):
            skeleton.free()
            return null
        if parent < -1 or parent >= i:
            skeleton.free()
            return null
        var rest: Dictionary = frame.get("rest", {})
        var cols: Array = rest.get("basis_columns", [])
        var origin: Array = rest.get("origin", [])
        if cols.size() != 3 or origin.size() != 3:
            skeleton.free()
            return null
        if not cols[0] is Array or not cols[1] is Array or not cols[2] is Array:
            skeleton.free()
            return null
        if cols[0].size() != 3 or cols[1].size() != 3 or cols[2].size() != 3:
            skeleton.free()
            return null
        var basis := Basis(
            Vector3(float(cols[0][0]), float(cols[0][1]), float(cols[0][2])),
            Vector3(float(cols[1][0]), float(cols[1][1]), float(cols[1][2])),
            Vector3(float(cols[2][0]), float(cols[2][1]), float(cols[2][2]))
        )
        if absf(basis.determinant()) < 0.000000001:
            skeleton.free()
            return null
        var local_rest := Transform3D(
            basis, Vector3(float(origin[0]), float(origin[1]), float(origin[2])))
        skeleton.add_bone(name_value)
        skeleton.set_bone_rest(i, local_rest)
        if parent >= 0:
            skeleton.set_bone_parent(i, parent)
        names[name_value.to_lower()] = true
    return skeleton
