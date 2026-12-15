# Native animation preview export

Run with Godot 4 from the repository root, using a decoded rig and BIN belonging to the same original character.

```sh
godot --headless --path RanGodot --script ../RanPort/Converters/export_animation.gd -- /absolute/rig.json /absolute/clip.json res://generated/preview.tscn
```

The compiler emits a PackedScene containing Skeleton3D and AnimationPlayer, with separate animation groups and source hashes. Exact bone names are required. Matrix tracks take precedence over packed quaternion/position tracks, which take precedence over separate channels, following SAnimation::SetTime. Z reflection and the rig's unit scale are applied. Separate rotations use the original negated W convention.

Status: implemented, not yet executed in Godot. This is not a mesh or skin exporter. Nearest interpolation is a preview approximation of the original lower-bound sampling; separate quaternion tracks use Godot interpolation rather than native SQUAD. Per-track wrap, rest translation fallback, blending, additive transforms and packed quaternion downstream composition need original-engine parity tests. No release approval.

Acceptance: run the exporter against a matched original rig and BIN, load the resulting scene headlessly, verify each track resolves to a bone, compare sampled transforms against the original engine and validate deformation using a real skinned mesh. Preserve all failures as blocked.
