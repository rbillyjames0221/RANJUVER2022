# Native rest-frame hierarchy gizmo in the playable Godot client

The offline Godot preview now loads the exact SHA256-proven X Frame hierarchy
when generated/rigs/b_3lvl_f.rig.json is available, then exposes **F9** to
toggle an original-source skeleton and joint marker visualization near the
calibration avatar. The real fixture has 29 Frame objects. The preview does
not fabricate character skinning: bone positions, hierarchy and D3DX-to-Godot
rest transforms come from native x_skeleton.py IR, while the preview rescales
marker positions to fit in 2.6 units ONLY for editor inspection.

The network client, server auth, editable production animation, skinning
weights, equipment, material parity and character control remain blocked.
The F9 preview is a diagnostic visualizer, not a playable RAN character.
CI in ran-godot-rig-pilot.yml asserts both the generated Skeleton3D and
actual non-empty visible original bone joint gizmos load successfully.
