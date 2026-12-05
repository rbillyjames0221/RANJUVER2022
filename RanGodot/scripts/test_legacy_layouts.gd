extends SceneTree
## Original 36 XMLList layouts are actually instantiated as read-only rectangles.

func _initialize() -> void:
    call_deferred("_verify")


func _verify() -> void:
    var inspector: Node = root.get_node_or_null("LegacyUIInspector")
    if inspector == null:
        push_error("RAN_LAYOUT_PREVIEW_FAILURE: no autoload")
        quit(2)
        return
    var total: int = inspector.get_layout_count()
    var shown: int = inspector.preview_layout("uiinnercfg01.xml")
    if total != 36 or shown < 1:
        push_error("RAN_LAYOUT_PREVIEW_FAILURE: original layout source count or geometry missing " +
                   str(total) + " " + str(shown))
        quit(2)
        return
    print("RAN_LAYOUT_PREVIEW_PASS: layouts=", total, " sample rectangles=", shown,
          " source pixel/handler parity NOT verified")
    quit(0)
