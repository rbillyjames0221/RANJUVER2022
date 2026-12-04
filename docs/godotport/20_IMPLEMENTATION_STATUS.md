# Active implementation checkpoint (RanClient → Godot)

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
| Safe asset staging | RanPort/Converters/pipeline.py | Stages approved hydrated image/audio, optional experimental DDS/.x, SHA256 verification; excludes DB/server/legacy binaries |
| Wire-level structure | RanPort/Protocol/framing.py | Source-anchored NET_MSG_GENERIC 8-byte LE header, opcode metadata, size bounds and fragmentation tests; no auth/LZO/gameplay |
| Godot bootstrap | RanGodot/project.godot; RanGodot/scripts/* | Godot 4.7.2 GDScript offline client, grid/actor/camera, responsive HUD/minimap, asset/UI browser, read-only TCP probe |
| Automated checks | RanPort/tests/*; .github/workflows/ran-godot-ci.yml | Synthetic codecs/pipeline tests + original 55,950 path audit + Godot headless import and scene smoke |

## Evidence observed

- Original baseline in source documents: 55,950 client paths and 3,401
  source paths, 49,126 LFS pointers, ~6.76 GB declared original bytes.
  Those numbers describe the original snapshot, not conversion success.
- Initial workflow run
  https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/47435637806 :
  Python tests passed, RanClient 55,950 file scan passed, Godot 4.7.2
  headless import/scene smoke passed. UI actual source conversion FAILED:
  5 malformed UI source XML layouts, plus 5 TEXT XML misclassified as
  unlisted layout. Recovery and TEXT separation were subsequently committed.
  Their full 6,891 control / 2,353 text parity still requires fresh CI proof.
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
| SKIN + SKELETON | 2,686 + 742 | .x to GLB exploratory; inverse-bind, skin weights, bones blocked |
| OBJECT_MESH + PIECE | 718 + 604 | .x exploratory, .pis/.pie placement opaque |
| WORLD + LEVEL | 281 + 210 | .wld/.wld0/.mmp/.lev binary source fixture blocked |
| VFX + CHARACTER_VFX | 3,247 + 203 | .egp/.effskin schedulers and shaders blocked |
| GUI (36 layouts + 5 texts + list) | 42 | decoder committed, behavior and 100% source counts unproven |
| QUEST + NPC_TALK + GAME_DATA | 883 + 314 + 302 | proprietary native records need decoders/IR/gameplay ID tests |
| SERVER_GAME_DATA | 622 | server-only by default; never package |
| Legacy DLL/EXE, Hackshield, DB/CFG | variable | excluded from mobile; successor/owner verification pending |

All numbers above are E1 filename inventories. Zero silent omissions and
full runtime gameplay/artist fidelity are separately enforced goals and are
NOT satisfied by per-file row counts.

## Blockers to reach next gate

1. Hydrate selected original Git LFS inputs and prove SHA256/size; never treat
   pointer text as a model, texture or format header.
2. Derive exact source serializers and all version branches, with original
   editor roundtrip fixtures for mesh/skeleton/animation then map/level.
3. Map texture/material/culling/coordinate conventions and dependent IDs.
4. Regenerate GUI/text catalogs and compare real-source counts 6,891 / 2,353;
   annotate recovered original invalid XML independently of truly decoded data.
5. Capture original client ↔ isolated server packet fixtures, compress/crypto
   modes, login/lobby/field state machine. Preserve authority on servers.
6. Build all native editor/GM operations in RanStudio with strict RBAC,
   history and rollback, and test existing editor save/load behavior.
7. Headless import and desktop/Android device builds using real hydrated assets,
   screenshot/rule/physics/net golden tests and security review.

Do not merge as a production client while any required gate is blocked.
