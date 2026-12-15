extends SceneTree
## Real 101_5F_enemy_BOSS assembled preview, including a simultaneous cue.
const Driver := preload("res://scripts/clip_playback.gd")
var received: Array = []

func _initialize() -> void:
    call_deferred("_run")

func _run() -> void:
    var instance := (load("res://generated/character.tscn") as PackedScene).instantiate()
    root.add_child(instance)
    var player := instance.get_node("AnimationPlayer") as AnimationPlayer
    var driver := Driver.new(player)
    driver.cue.connect(func(kind, _data): received.append(kind))
    driver.locomotion(false)
    if not String(driver.current).ends_with("_wait/whole_body"):
        push_error("Idle missing")
        quit(2)
        return
    driver.advance(0.2)
    driver.locomotion(true)
    driver.advance(0.40)
    driver.advance(0.45)
    if received != ["sound", "sound", "sound"]:
        push_error("Lost or duplicated loop cues %s" % [received])
        quit(2)
        return
    received.clear()
    if not driver.play("101_5f_enemy_boss_attack1/whole_body", 0.12):
        push_error("Missing attack")
        quit(2)
        return
    driver.advance(0.5)
    if received != ["strike"]:
        push_error("Effect fired before the intended frame")
        quit(2)
        return
    driver.advance(0.5)
    driver.advance(1.5)
    driver.advance(1.0)
    if received != ["strike", "sound", "effect", "effect"]:
        push_error("Incorrect non-looping cue order %s" % [received])
        quit(2)
        return
    print("RAN_CLIP_PLAYBACK_PASS clips=", player.get_animation_list().size(), " attack=", received)
    instance.free()
    quit(0)
