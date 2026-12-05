# Phase 3 — original asset conversion and native scene previews

This work remains asset-only. The original client, source and gameplay systems are unchanged.
No original visual, animation or simulation parity is claimed.

## Validated source data and Godot results

- Python regression suite: 90 passing tests at phase-3 integration run 47478113047. That run hydrated and SHA-256 verified ten original LFS assets. Both original CHF compositions and both original EGP trees decoded.
- Waiting-room Lead01_waitingroom.wld0: 11 mesh chunks, 14,234 vertices, 10,264 triangles; all 11 texture surfaces imported into a saved/reloaded native Godot scene.
- Original 01_plane.x: one native mesh, 8 vertices and 4 triangles.
- EGP 001_shock.egp: one supported visual node, five blocked; 101_5f_boss_attack1_01.egp: five supported visual nodes, seven blocked. Both exported and reloaded native scenes. Supported classes are particle, ground, and point light previews, not the original D3D runtime.
- 2011cos_m01_d_a.mtf: original encrypted texture decoded to a 512x512 RGBA PNG.
- Boss CHF: two original CPS equipment slots and all ten referenced BIN animation clips compiled into native scene and libraries. The strict texture test originally failed because the six referenced DDS texture names and their MTF alternatives were absent from the tracked client asset tree. Do not replace them with invented textures.

Evidence:
- https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/47478113047
- https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/47478556850
- https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/47478462291

## Commands

Use Python 3.12, Pillow, Assimp CLI and Godot 4.7.2 (matching CI). Start with bounded batches and fresh output directories outside RanClient.

    python -m unittest discover -s RanPort/tests -v
    python -m RanPort.Converters.batch_character_build --runtime "RanClient/RAN EP7" --out ./asset-build/characters --select data/skinobject/101_5F_enemy_BOSS.chf --max-characters 1 --godot /path/to/godot --hydrate-lfs
    python -m RanPort.Converters.world_build --runtime "RanClient/RAN EP7" --source "RanClient/RAN EP7/data/map/Lead01_waitingroom.wld0" --out ./asset-build/world --godot /path/to/godot --hydrate-lfs
    python -m RanPort.Converters.effect_build --runtime "RanClient/RAN EP7" --source "RanClient/RAN EP7/data/effect/001_shock.egp" --out ./asset-build/effect --godot /path/to/godot --hydrate-lfs

Without --select, the CHF batch uses sorted discovery and a bounded max-characters count; deferred entries are recorded. --max-clips 0 attempts all referenced clips. Explicit hydration checks each original object against Git LFS SHA-256 and byte length; all output reports include source integrity and unresolved dependencies. Generated projects contain the scene and resources, plus JSON conversion reports. Never overwrite an original asset.

## Remaining blockers

- Restore original missing boss textures (101_5F_enemy_BOSS_01.dds through _06.dds, or proven native MTF equivalents).
- CPS multi-material overrides use only uniquely proven original MeshMaterialList slot names or texture identity, and remain blocked when ambiguous. Native Z bias, other flags, UV/material layers, non-CPS attachments, and opaque CPS effect/attachment tails are incomplete.
- Other CHF versions and asset references require source-aligned testing; not all characters or animations have been converted. Native bone interpolation and animation events need original runtime parity.
- WLD0 terrain sidecars, collision octrees, dynamic objects/placement, navigation, lighting, texture effects and day/night rendering are incomplete. Geometry preview does not establish playable maps.
- EGP subclasses beyond supported native property layouts, particle motion/timing, sprite sheets, sound playback, render blending and child simulation need original parity tests. Unsupported effect data is retained, not fabricated.
- Desktop and Android/iOS release packaging and visual/performance tests are not performed in this phase.

CI artifacts are generated evidence, not a production asset library.
