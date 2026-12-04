extends SceneTree
## E3 Godot resource import and instantiate smoke of REAL hydrated RanClient files.
## Legacy visual, rig, texture and gameplay parity remain unproven.

const SCENE_PATHS := PackedStringArray([
    "res://generated/assets/data/object/01_plane.glb",
    "res://generated/assets/data/skeleton/b_3lvl_f.glb"
])
const TEXTURE_PATH := "res://generated/assets/textures/gui/11th_12th.png"


func _initialize() -> void:
    call_deferred("_check_assets")


func _count_descendants(node: Node, statistics: Dictionary) -> void:
    statistics["total_nodes"] += 1
    if node is MeshInstance3D:
        statistics["meshes"] += 1
    if node is Skeleton3D:
        statistics["skeletons"] += 1
    if node is AnimationPlayer:
        statistics["animation_players"] += 1
    for child in node.get_children():
        _count_descendants(child, statistics)


func _check_assets() -> void:
    var failures := 0
    for asset_path in SCENE_PATHS:
        if not ResourceLoader.exists(asset_path):
            push_error("RAN_IMPORT_FAILURE: Godot ResourceLoader missing " + asset_path)
            failures += 1
            continue
        var resource: Resource = load(asset_path)
        if not resource is PackedScene:
            push_error("RAN_IMPORT_FAILURE: GLB did not import as PackedScene: " + asset_path)
            failures += 1
            continue
        var instance: Node = (resource as PackedScene).instantiate()
        if not instance is Node3D:
            push_error("RAN_IMPORT_FAILURE: Imported GLB has no Node3D root: " + asset_path)
            failures += 1
            instance.free()
            continue
        var observed := {"total_nodes": 0, "meshes": 0, "skeletons": 0, "animation_players": 0}
        _count_descendants(instance, observed)
        if observed["total_nodes"] <= 0:
            push_error("RAN_IMPORT_FAILURE: Empty GLB node graph: " + asset_path)
            failures += 1
        else:
            print("RAN_IMPORT_OK ", asset_path, " ", observed,
                  " ; visual/skin/animation parity NOT verified")
        instance.free()

    if not ResourceLoader.exists(TEXTURE_PATH):
        push_error("RAN_IMPORT_FAILURE: Converted original DDS texture missing")
        failures += 1
    else:
        var image: Resource = load(TEXTURE_PATH)
        if not image is Texture2D:
            push_error("RAN_IMPORT_FAILURE: Converted DDS did not load as Texture2D")
            failures += 1
        else:
            var texture: Texture2D = image
            if texture.get_width() <= 0 or texture.get_height() <= 0:
                push_error("RAN_IMPORT_FAILURE: Invalid Texture2D size")
                failures += 1
            else:
                print("RAN_IMPORT_OK texture dimensions=", texture.get_width(), "x",
                      texture.get_height(), " ; pixel/material parity NOT verified")
    if failures > 0:
        print("RAN_IMPORT_FAILURE total=", failures)
        quit(2)
    else:
        print("RAN_IMPORT_OK 3 original source assets imported by Godot. " +
              "This is resource validity ONLY; no gameplay parity.")
        quit(0)
