extends RefCounted
## Offline visual playback. Signals cannot apply game state or damage.
signal cue(kind: String, data: Dictionary)

var player: AnimationPlayer
var current: StringName
var _events: Array
var _cursor := 0
var _time := 0.0
var _length := 0.0
var _rate := 4800.0
var _loop := false
var _running := false
var _action := false


func _init(target: AnimationPlayer) -> void:
    player = target
    player.callback_mode_process = AnimationMixer.ANIMATION_CALLBACK_MODE_PROCESS_MANUAL


func play(name: StringName, blend_seconds := 0.15) -> bool:
    if not player.has_animation(name) or blend_seconds < 0.0 or not is_finite(blend_seconds):
        return false
    var clip := player.get_animation(name)
    if not clip.has_meta("ran_timeline") or clip.length <= 0:
        return false
    var info: Dictionary = clip.get_meta("ran_timeline")
    if info.get("ticks_per_second", 0) <= 0 or not info.get("events") is Array:
        return false
    current = name
    _rate = float(info.ticks_per_second)
    _length = clip.length
    _events = info.events
    _loop = clip.loop_mode == Animation.LOOP_LINEAR
    # A BIN can contain more than one gait cycle. DxSkinAniControl uses
    # m_dwETime, not the last stored key. Never discard a late event.
    var end := float(info.get("end", 0)) / _rate
    if _loop and info.get("start", 0) == 0 and end > 0.0 and end < _length:
        if _events.is_empty() or _events[-1].tick <= info.end:
            _length = end
    _cursor = 0
    _time = 0.0
    _running = true
    player.play(name, blend_seconds)
    player.seek(0.0, true)
    _emit_through(0.0)
    return true


func _emit_through(seconds: float) -> void:
    while _cursor < _events.size() and _events[_cursor].tick <= seconds * _rate + 0.001:
        var entry: Dictionary = _events[_cursor]
        _cursor += 1
        cue.emit(entry.kind, entry.data.duplicate(true))


func advance(delta: float) -> void:
    if not _running or not is_finite(delta) or delta <= 0:
        return
    player.advance(delta)
    _time += delta
    while _time + 0.0000001 >= _length:
        _emit_through(_length)
        if not _loop:
            _running = false
            return
        _time = maxf(0.0, _time - _length)
        _cursor = 0
        if _length < player.get_animation(current).length:
            player.seek(fmod(_time, _length), true)
    _emit_through(_time)


func find_clip(suffix: String) -> StringName:
    for name in player.get_animation_list():
        if String(name).ends_with("/whole_body") and String(name).get_slice("/", 0).to_lower().ends_with(suffix):
            return name
    return &""


func action(suffix: String) -> bool:
    var name := find_clip(suffix)
    if name.is_empty() or not play(name, 0.09):
        return false
    _action = true
    return true


func locomotion(moving: bool, walking := false) -> void:
    if _action and _running and not moving and _time < _length and not _loop:
        return
    if _action and _running and _loop and not moving:
        return
    _action = false
    var suffixes := ["_walk", "_run"] if walking else ["_run", "_walk"]
    if not moving:
        suffixes = ["_wait", "_idle", "_stay"]
    for suffix in suffixes:
        var name := find_clip(suffix)
        if not name.is_empty():
            if current != name or not _running:
                play(name)
            return
