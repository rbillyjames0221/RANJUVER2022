extends SceneTree
## In CI, load the SHA-verified original b_3lvl_f.x native frame hierarchy.

const BUILDER = preload("res://scripts/legacy_x_skeleton.gd")
const VISIBLE_RIG = preload("res://scripts/legacy_rig_preview.gd")
const RIG_PATH := "res://generated/rigs/b_3lvl_f.rig.json"


func _initialize() -> void:
    var text_data := FileAccess.get_file_as_string(RIG_PATH)
    if text_data.is_empty():
        push_error("RAN_RIG_IMPORT_FAILURE: missing original rig IR")
        quit(3)
        return
    var data: Variant = JSON.parse_string(text_data)
    if not data is Dictionary:
        push_error("RAN_RIG_IMPORT_FAILURE: bad JSON")
        quit(3)
        return
    var result: Skeleton3D = BUILDER.create_rest_skeleton(data)
    if result == null or result.get_bone_count() < 2:
        push_error("RAN_RIG_IMPORT_FAILURE: no native rest-pose hierarchy")
        quit(3)
        return
    print("RAN_RIG_IMPORT_PASS: bone rest hierarchy=", result.get_bone_count(),
          " source=", data.get("source_sha256", ""),
          "  NOT skinning or animation parity")
    result.free()
    var visible_rig: Node3D = VISIBLE_RIG.new()
    root.add_child(visible_rig)
    if not visible_rig.load_source(RIG_PATH) or not visible_rig.has_original_rig:
        push_error("RAN_RIG_IMPORT_FAILURE: visible original Frame rig not created")
        quit(3)
        return
    if visible_rig.bone_count != int(data.get("frame_count", -1)) or visible_rig.get_child_count() < 2:
        push_error("RAN_RIG_IMPORT_FAILURE: bone visual source count mismatch")
        quit(3)
        return
    print("RAN_RIG_VISUAL_PREVIEW_PASS: original frame joint markers=", visible_rig.bone_count,
          " source=", visible_rig.source_sha256, " no animated mesh parity")
    quit(0)
