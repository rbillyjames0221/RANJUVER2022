# Phase 2 — original CPS, skinned mesh and native animation evidence

Scope: offline asset conversion only. Original RanClient and RanSource files remain immutable.

## Verified evidence

- Corrected CPS CSerialFile header: 128-byte default file type, 4-byte file ID, then version DWORD. Encryption begins after the version, not before the header. Supported prefix layouts now cover 17 original versions; material/effect/user-slot parity remains open.
- Python regression suite: 27 locally executed tests for CPS, MXF, GLB skin validation, and guarded export (fixture-based); full repo CI passed 81 tests.
- Three original CPS-linked meshes decoded and exported with verified original LFS hashes. Godot imported boss_1 (51 bones, 1 mesh), boss_2 (1 bone, 1 mesh), and 2011_npc_art (18 bones, 2 meshes). These are separate previews, not a complete character roster or material parity proof.
- Original matched boss animation CFG, BIN and skeleton passed native export and headless playback. 159 frames; 80 source tracks with no unresolved names; 240 authored native channels checked; 45 channels have changing keys. This proves key application, not original blending/sampling or deformation equivalence.
- MXF wrapper follows CMemoryXFile: version 0x100, 12-byte header, payload size, modulo-256 addition and XOR. Original and decoded hashes recorded independently. The regression checks every possible byte. The real original b_blackcatyb_motordr.mxf (1,904 bytes) was SHA-256 verified, decoded, byte-exact re-encoded and parsed into 11 frames.

Evidence:
- https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/47475168451 (first successful original CPS imports)
- https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/47475287501 (81 regressions and original skinned imports)
- https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/47475438467 (matched native animation playback)
- https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/47475690089 (successful combined-character acceptance)

- https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/47475735370 (original MXF byte-exact roundtrip)

## Combined character assembly

New offline scripts assemble source-derived full native Skeleton3D / AnimationPlayer scenes with original GLB skin meshes. Exact joint-name mapping is required. Imported rest skin transforms are preserved by the rest correction T_rest^-1 * S_rest * original_bind. The final scene stores remapped skin bind indices and source mesh names. Weighted-motion verification reloads the scene, resolves each mesh's Skeleton3D, reads vertex bone and weight arrays, and computes CPU-predicted motion at multiple animation times. Actual combined original boss test passed: 2 meshes, 47 mapped binds, 47 rest corrections, 2,729 weighted vertices; maximum sampled CPU-predicted displacement 44.2089004516602 native preview units. The generated boss_character.tscn reloads and uses the full 159-frame rig. This is a retargeted preview, not original GPU rendering parity. Rest correction was required for every bind; numerical DX9 equivalence remains unproven.

## Reproduce

From repository root:
```sh
python -m unittest discover -s RanPort/tests -v
python -m RanPort.Converters.export_skin_piece "RanClient/RAN EP7/data/skinobject/101_5F_enemy_BOSS_1.cps" --data-root "RanClient/RAN EP7/data" --out /tmp/boss_1.glb
```

Hydrate and verify the exact CPS, skeleton and mesh objects before running the exporter. Use the workflow for isolated Godot headless tests. Do not publish generated assets as releasable without dependency, material, coordinate and visual parity evidence.

## Remaining conversion

- Full corpus hydration and batch aggregation; only selected original examples are proven.
- Exact CPS mesh container selection, per-piece textures/material overrides, alpha classification, native Z-bias, trace, user slot, attachment and VFX payloads.
- Original animation interpolation/wrap, root motion, blending, events, clip-to-character mapping and DX9 comparison.
- World/terrain/object geometry, LEV/WLD0, EGP, complete texture/audio staging, platform performance and export checks.
