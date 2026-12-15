# Initial implementation checkpoint (historical)

**Current work is on `main`. See [the integrated port checkpoint](33_INTEGRATED_PORT_CHECKPOINT.md) for the latest implemented scope, evidence and remaining work.** The material below preserves the first implementation milestone; its blocked-state tables are historical.

Status: **IMPLEMENTATION STARTED, NOT COMPLETE; NOT RELEASABLE**.

Branch: godot/ranclient-implementation.
Review: https://github.com/rbillyjames0221/RANJUVER2022/pull/1

This document records checked-in source and measured evidence; it supersedes
the old "documentation-only" status without implying that the remainder of
the docs/godotport roadmap has been implemented.

## Delivered code (file ownership)

| Component | New path | Actual status |
|---|---|---|
| Original full-client scan | RanPort/Converters/pipeline.py; RanPort/cli.py | Per-file worktree inventory, LFS pointer detection, classifications, casefold check; 55,950 baseline assertion |
| XML layout import | RanPort/Converters/ui.py | Original XMLEncrypt byte transform, XMLList NOR/ENC, 0.25 atlas UV math, per-control source IDs; tolerant XML fallback flags |
| Text/localization | RanPort/Converters/localization.py | Five original TEXT XML files, SENTENSE/WORD, Lang/Index/Ver and duplicate preservation; schema 1 |
| Non-lossy source inspection | RanPort/Converters/formats.py | DDS, .x, standard image/audio headers with bounded metadata checks; no mesh skinning decoder |
| Safe asset staging | RanPort/Converters/pipeline.py, dependencies.py, gltf_audit.py | Hydrated image/audio staging, experimental DDS/.x, GLB structure validation, exact external image sidecar indexing, SHA256 checks, no arbitrary ambiguous texture lookup |
| Wire-level structure | RanPort/Protocol/framing.py | Original NET_MSG_GENERIC 8-byte LE framing, split/coalesced TCP frames, uncompressed NET_COMPRESS multi-packet inspection, bounded redacted metadata; no auth/LZO/gameplay |
| Godot bootstrap | RanGodot/project.godot; RanGodot/scripts/* | Godot 4.7.2 GDScript offline client, grid/actor/camera, responsive HUD/minimap, asset/UI browser, read-only TCP probe |
| Automated checks | RanPort/tests/*; .github/workflows/ranport-corpus.yml, ran-godot-scene-check.yml, ran-godot-lfs-pilot.yml | Synthetic Python tests, measured 55,950 original-client path audit, exact original UI/TEXT source record counts, Godot headless import/runtime; bounded real-LFS source fixtures |

## Evidence observed

- Original baseline in source documents: 55,950 client paths and 3,401
  source paths, 49,126 LFS pointers, ~6.76 GB declared original bytes.
  Those numbers describe the original snapshot, not conversion success.
- **Original-source audit PASSED** on
  https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/47437201566
  and subsequently on
  https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/47437482801 :
  every original **55,950** RanClient path accounted for; **36** GUI layouts,
  **6,891** recovered CONTROL records, **5** TEXT files,
  **2,353** recovered SENTENSE/WORD records, **zero structural parse blockers**.
  Those counts are source-structure parity, NOT UI event/texture/locale runtime
  equivalence. The original XML has malformed comments in source, so tolerant
  recovery is explicitly tagged instead of falsely reporting strict XML.
- **Actual executable Godot 4.7.2 standard scene headless import AND runtime
  smoke PASSED** on
  https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/47437667518
  and again on
  https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/47438318306 .
  This establishes basic GDScript runtime viability, not game parity.
- **Real original LFS byte-level conversion PASSED** on
  https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/47437000658 .
  Three exact SHA256/size-verified inputs converted: 01_plane.x
  (1,540 bytes→GLB 1,948 bytes), b_3lvl_f.x
  (4,460 bytes→GLB 8,816 bytes), and 11th_12th.dds
  (349,680 bytes→PNG 87,502 bytes). A former Godot import attempt exposed
  an actual texture dependency sfx_003.tga, tracked by Git LFS at
  RanClient/RAN EP7/textures/effect/skill/sfx_003.tga (64,790 bytes).
  **The complete four-file SHA256 check, external TGA staging and actual
  Godot 4.7.2 resource import/instantiate PASSED** in
  https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/47438769342 .
  Source-derived texture sfx_003.tga (TGA RLE, 256x256) was resolved to its
  exact Git LFS SHA and copied to the GLB's expected relative directory.
  Godot loaded 01_plane.glb as 3 nodes and 1 mesh; loaded b_3lvl_f.glb as
  30 nodes, but **0 Skeleton3D and 0 animation players**: this explicitly
  PROVES the current Assimp result does not yet implement faithful skeletal
  animation/rigging. Original DDS loaded as 512x512 Texture2D. These facts
  support E3 importability only, NOT source renderer visual or material parity.
  Download the four sample output files (7-day retention):
  https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/47438769342/artifacts/15896333996
- Headless seven-window HUD opening/closing and portrait modal layout smoke
  passed in scene-check CI (e.g. run 47438488454). This validates the new
  preview UI interactions, NOT the behavior of the original RAN GUI.
- No actual client-server login test, Windows/Android export or golden
  original model/world visual comparison has been executed.
- Current preview's actor, grid, HP/MP/SP, quests and inventory are not
  server-backed. Never present them as functioning MMO gameplay.

## Source family coverage constraints

| Family | Observed files (source+client family inventory) | Implementation gate |
|---|---:|---|
| TEXTURE | 16,497 | hydrated standard images can be staged; DDS conversion opt-in, not verified |
| ANIMATION | 12,963 | .cfg/.bin/.rcc bytes and original animation timeline decoder blocked |
| SKINOBJECT | 14,654 | .cps/.chf/.abl/.aps/.abf relationships/packing blocked |
| SKIN + SKELETON | 2,686 + 742 | REAL b_3lvl_f.x→GLB Godot import passed but 30 nodes/0 Skeleton3D/0 animations: dedicated inverse-bind/rig/weights pipeline BLOCKED |
| OBJECT_MESH + PIECE | 718 + 604 | .x exploratory, .pis/.pie placement opaque |
| WORLD + LEVEL | 281 + 210 | .wld/.wld0/.mmp/.lev binary source fixture blocked |
| VFX + CHARACTER_VFX | 3,247 + 203 | .egp/.effskin schedulers and shaders blocked |
| GUI (36 layouts + 5 texts + list) | 42 | 6,891 UI and 2,353 TEXT source records count-verified; synthetic HUD panel opening + portrait smoke passed, but original UI hierarchy, event binding and runtime behavior unverified |
| QUEST + NPC_TALK + GAME_DATA | 883 + 314 + 302 | proprietary native records need decoders/IR/gameplay ID tests |
| SERVER_GAME_DATA | 622 | server-only by default; never package |
| Legacy DLL/EXE, Hackshield, DB/CFG | variable | excluded from mobile; successor/owner verification pending |

All numbers above are E1 filename inventories. Zero silent omissions and
full runtime gameplay/artist fidelity are separately enforced goals and are
NOT satisfied by per-file row counts.

## Blockers to reach next gate

1. Limited original Git LFS examples are hydrated and SHA256-verified in CI;
   a broad controlled hydration/coverage sweep is still required. Never
   treat pointer text as original model, texture or other format bytes.
2. Derive exact source serializers and all version branches, with original
   editor roundtrip fixtures for mesh/skeleton/animation then map/level.
3. Map texture/material/culling/coordinate conventions and dependent IDs.
4. GUI/TEXT source counts have passed 6,891 / 2,353 structural audit; next
   rebuild original UI hierarchy, behavior, texture atlas lookup and locale
   fallback and verify against the original executable.
5. Capture original client ↔ isolated server packet fixtures, compress/crypto
   modes, login/lobby/field state machine. Preserve authority on servers.
6. Build all native editor/GM operations in RanStudio with strict RBAC,
   history and rollback, and test existing editor save/load behavior.
7. Headless import and desktop/Android device builds using real hydrated assets,
   screenshot/rule/physics/net golden tests and security review.

Do not merge as a production client while any required gate is blocked.


## P1 native X hierarchy + original XML inspection increment (Dec 5, 2026)

**Checked in:** x_skeleton.py extracts bounded uncompressed DirectX X
0302/0303 txt/bin Frame and FrameTransformMatrix blocks into lossless
named original rest-matrix JSON and proposed Godot transform IR. It writes
source SHA256, every parent index and explicit BLOCKED states for pointer,
unsupported encoding and corrupt records. Original source and four servers
remain unmodified. The standalone tool and RanPort.cli convert
--allow-rig-ir now share this converter, and normal conversion reports
contain a separate rigs array, including SHA256/provenance verification.
This is not a full skinned character decoder and does not port any clip.

**Proof already passed:** real Git LFS b_3lvl_f.x (4,460 bytes, SHA256
13d5e5b46e3ac05aff476dc54d683f124623960856256df0ffdfb2f988fae738)
was parsed into 29 named native Frame rest entries and instantiated as
a Skeleton3D in pinned Godot 4.7.2, source:
https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/47460575683
Subsequent real-source Godot headless job also instantiated the 29 original
rest frames with visible debug joint markers (NOT skinned animated mesh):
https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/47460994606

**Godot UI increment:** F8 browses all 36 decoded XMLList source layouts,
draws bounded raw CONTROL rectangles, filters source control IDs and exposes
recorded UV/texture metadata, without pretending parent alignment and
handler parity. F9 toggles the optional real-source 29-frame rest gizmo when
the generated JSON exists (otherwise reports missing hydrated IR). The
7-panel offline HUD remains preview-only. GDScript headless UI/scene
validation passed after fixing an unsupported OptionButton method:
https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/47460853060
Subsequent source-rig preview and 55,950 source-path corpus also passed:
https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/47461000613
https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/47461000812

**Current blockers remain:** binary X skinned mesh-to-Skeleton3D weights,
inverse bind, original animation clips and timing; verified WLD/LEV/WLD0/MMP
terrain/objects; EGP VFX; C++ UI event handlers and parent-relative anchors;
login/lobby/field protocol/auth including encryption and compression;
server-authoritative gameplay, RAN Studio editor/GM feature parity,
device exports and original-vs-Godot visual/combat golden tests. These remain
unverified regardless of clean headless boot or count-perfect source audit.
