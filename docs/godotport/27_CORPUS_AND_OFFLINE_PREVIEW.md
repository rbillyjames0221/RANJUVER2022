# Client conversion audit and playable preview

**December 15, 2026 · Godot 4.7.2**

This historical baseline used one map and a test creature. The [current player preview](28_PLAYER_AND_WORLD_PREVIEW.md) adds human characters, six fields and a live wardrobe. All 55,950
tracked client paths have a recorded outcome. File counts measure the conversion
pipeline. They do not measure overall gameplay completion.

## Evidence and downloads

| Evidence | Result |
|---|---|
| [Full source run](https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/49480399633) | All 48,417 in-scope LFS paths passed size and SHA-256 checks. The conversion step returned exit code 2 on 1,723 failed files. |
| [Verified retry](https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/49484233089) | Verified the baseline report hash and the current source identities. Retried all 1,723 errors plus 6,734 animation configurations. Recovered 1,135 files. The audit succeeded with the remaining errors below. |
| [World, collision, movement and effects](https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/49483645855) | Saved and reloaded the original waiting room, checked a route and tested object, particle and ground-effect previews. |
| [Character assembly and animation](https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/49484386616) | Verified weighted movement, animation transitions, timed cues and textured assembly samples. |
| [Godot scene checks](https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/49484386780) | Boot, seven panels, original layout inspection and bounded receive-only packet tests passed. |
| [Android and desktop preview downloads](https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/49482236253) | Exported from d465e2e7. Linux booted. Windows passed a PE executable check. Android package ID, architecture and APK v2/v3 signatures passed. |
| [Rendered preview frames](https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/49484797586) | Verified the exported Linux executable by SHA-256 and rendered at 1280 × 720 with Mesa llvmpipe. Captured the starting position and movement after W input. |

Build artifacts expire. The [export workflow](../../.github/workflows/ran-godot-preview.yml)
can recreate the offline packages. The later converter changes affect additional
assets. The downloadable preview contains only the waiting room and mob_egg sample.

## File outcomes

The source run verified 46,301 unique LFS objects across 48,417 paths, representing
6,709,942,911 logical bytes. The runner fetched the objects into its temporary LFS
cache. It retained audit records, without committing hydrated assets or the bulk
generated tree. Server data, runtime binaries and editor-only paths are outside
the playable export. The original RanClient and RanSource trees are unchanged.

| Outcome | Paths | Meaning |
|---|---:|---|
| Produced one or more outputs | 49,889 | Includes partial metadata, exported geometry, intermediate key data, staged audio and PNG previews |
| Failed | 588 | A supported converter rejected the file or could not export it |
| No decoder | 4,745 | Unsupported input type or variant |
| Excluded | 728 | Intentionally outside the player conversion |
| Total | 55,950 | Distinct paths, including aliases that share LFS content |

Of 588 failures, 508 are in the skin family. These include 309 conflicting bind
offsets between meshes, 105 weight-sum failures and 49 invalid joint or weight
records. Preserve the originals and resolve the per-mesh bind spaces before
accepting those skins. Missing readers include 1,005 ABL files, 882 QST files,
486 APS files, 476 ABF files, 313 NPC dialogue files and 210 level files.

## Tested scope and remaining work

| Area | Verified | Still open |
|---|---|---|
| Roster and equipment | 1,154 CHF paths. 1,089 have all direct paths indexed, 63 have 218 unresolved references and 2 are empty. 691 decoded fully at the current schema level and 461 retain unknown bytes. | Resolve the missing files, opaque trailers, attachments, material mappings and character selection. An indexed path is only a reference check. |
| Skeletons and skins | 735 skeleton hierarchy outputs, 1,823 skin previews, 283 rigid previews awaiting attachment. Missing binary X frames can be derived from consistent inverse binds. | Validate hierarchies against the real rig and preserve mesh-local offsets, normals, UVs, equipment placement and deformation. |
| Animation | 6,205 of 6,228 BIN files produced key data. All 6,734 CFG files yielded metadata. Effects use the frame duration, while strike and sound keys stay in native ticks. | 23 BIN errors and 2,848 CFG files with trailing data. Verify root motion, layered blending, original interpolation, sounds and actual VFX spawning. |
| Textures and effects | 16,491 texture previews and 867 audio files staged. 2,633 EGP trees and 601 root-only records. | Eight empty EGP inputs and five errors. Complete the remaining effect types, shader behavior, alpha handling, original mip chains and render comparisons. |
| Worlds | 74 WLD headers, 150 MMP axis records and 51 of 56 WLD0 static geometry previews. | Sea_Death and sps_ground have no supported geometry. Three innerzone files contain nonfinite values. Dynamic objects, terrain, gates, map streaming, lighting, day/night, weather, water and server navigation remain open. |
| UI | 36 layouts, 6,891 indexed controls and 2,353 text records. Seven local panels open and close. | Port original event handlers, interaction rules, live data bindings, minimap imagery, accessibility and touch behavior. |
| Networking and gameplay | Godot checks bounded plain and LZO1X envelopes offline. 1,298 independently compressed samples matched the expected bytes. | Verify session encryption, authentication, login, lobby and field handoff with authorized test fixtures. Implement authoritative movement, NPCs, combat, skills, quests, dialogue, inventory and economy. No production login was attempted. |
| Tooling and release | [RanStudio](../../RanStudio/README.md) searches the reports and saves review lists. Godot debug previews exist for three platforms. | Complete content editing and admin tooling. Test Windows and mobile hardware, iOS packaging, production signing, device performance, original-client parity and release readiness. The native SDL Android project is separate. |

The two zero-byte originals are `mob_zombie_m01.chf` and `mob_zt_01_e1.chf`.
Of the missing references, 161 are animation paths, 47 are slot paths and 10 are
skeleton paths. They refer to 166 distinct case-insensitive names.

## Runtime checks

The waiting room has 11 textured surfaces, 14,234 vertices, 10,264 source collision
triangles and 20,517 collision tree nodes. Godot baked 316 polygons for local
navigation. The offline avatar grounded on the source collider and followed a
three-unit route to within 0.14 units. A 0.1 scale and a nearby navigation polygon
provide the temporary preview scale and spawn. These need original-client validation.

Local full-clip samples passed the CPU weighted vertex motion test on saved scenes.

| Character | Clips | Weighted vertices | Remaining limitations |
|---|---:|---:|---|
| 101_5F_enemy_BOSS | 10 | 2,729 | Two skinned pieces, six absent source textures numbered 01 through 06 |
| mob_bat_gangster | 9 | 2,560 | Body textured, two rigid attachment slots unresolved |
| mob_blue_snowman | 7 | 1,535 | Textured, original-client comparison pending |
| mob_egg | 7 | 873 | Textured, used in the offline build |

## Reproduce the audit

Use a pointer checkout. Keep originals, cache and generated outputs separate.
Install Python 3.12, Git LFS, Pillow 12.0.0 and Assimp. The repository supports
the Assimp executable or its shared library. The complete scan uses substantial
disk space for LFS objects and generated assets.

```sh
python -m unittest discover -s RanPort/tests
python -m unittest discover -s MobilePort/tests
git lfs fetch --include='RanClient/RAN EP7/data/**,RanClient/RAN EP7/textures/**,RanClient/RAN EP7/sounds/**,RanClient/RAN EP7/*.bin' --exclude='RanClient/RAN EP7/data/glogicserver/**,RanClient/RAN EP7/data/editor/**,RanClient/RAN EP7/data/help/**' origin HEAD
python -m RanPort.Converters.corpus --objects .git/lfs/objects --out ../ran-audit --workers 3 --expect-files 55950 --expect-lfs 48417
python -m RanStudio.roster --objects .git/lfs/objects --out ../ran-audit/roster.json
```

The converter emits reports before returning a nonzero status for errors or missing
objects. Rerunning with unchanged inputs verifies cached output hashes before reuse.
The [retry workflow](../../.github/workflows/ran-recheck.yml) takes a previous run ID
and the SHA-256 of its extracted corpus.json. It preserves previously observed rows
with a flag. The combined audit retains source-matched records. Generate the full output
tree again before distribution.

To inspect individual records, open RanStudio/index.html from the checkout and
choose the extracted corpus.json or roster.json. Reports contain hashes and source
paths. Never treat a preview status as a production release gate.
