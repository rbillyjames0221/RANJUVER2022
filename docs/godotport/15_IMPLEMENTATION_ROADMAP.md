# Executable roadmap and go/no-go gates (asset conversion first)

**Implementation has started on godot/ranclient-implementation.** See [20_IMPLEMENTATION_STATUS.md](20_IMPLEMENTATION_STATUS.md) for measured code/evidence; no full-client parity or release is claimed. This roadmap is ordered by dependency. Every phase emits measurable evidence and can be blocked; no arbitrary completion estimates or unearned percentages.

| Gate | Work | Outputs | Blocker to proceeding |
|---|---|---|---|
| P0-A | freeze baseline/branch, enumerate full source+client, LFS pointer registry, source tool menus/forms | checked Git tree hashes and file-disposition manifest | missing tracked path, missing/changed LFS OID, secret leak |
| P0-B | identify actual readers/writers and byte versions for each family; restore fixtures only in isolated env | format schemas and exact source anchors; unknown queue | no format oracle / unsupported version for pilot fixture |
| **P1-A** | mesh + skeleton + animation + texture + equipment conversion | one full character with clips, model skin and equipment in Godot | bone/texture/material/case/ID mismatch |
| **P1-B** | world+level+minimap+collision/nav conversion | one complete playable map in Godot and scene graph | map scale, terrain, portals/spawns/collision errors |
| **P1-C** | all remaining client formats in staged batches: effects, UI XML, quests, NPC, localization, audio, package records | per-file IR and import reports; 100% tracked file dispositions | any required file silently ignored or dangling refs |
| P2-A | packet framing/codec and original server protocol fixtures | TCP/native client handshake and versioning traces | mismatched wire, auth, endian, session |
| P2-B | Godot login/lobby/character/world/authoritative actions | Windows + Android vertical slice; same original servers | server/client state mismatch |
| P3-A | character/combat, quests, inventory, guild/social, PvP, events, vehicle/pet UI | feature parity tests and desktop+touch layouts | missing original action/handler |
| P3-B | render polish: weather/water/shadow/fog/perf, texture profiles/LOD | per-platform visual and performance evidence | device crash, shader parity issue |
| P4-A | RAN Studio web catalog+forms+preview, native plugin, conversion workers | one typed content pipeline, edit/preview and publish | cannot roundtrip or recover drafts |
| P4-B | **all** legacy editor tools and GM actions migrated with RBAC | tool feature ledger 100% green; admin audit | any unverified menu operation or unsafe admin command |
| P5 | cross-platform builds, secure patches/releases, full integration | versioned deployment, rollback, operations manuals | target device/security/DB/compat failures |

## P1: data-conversion order and dependencies

1. Establish Git LFS bytes and a **portable metadata-only scanner**; build golden fixture package with *one* source map, player, NPC, items, animations, audio, VFX and corresponding data; scan every directory for file suffix/signature variants.
2. Build typed IR schemas and independent parsers for source .x and proprietary skin/piece/animation; produce GLB and animation in Godot; compare bone matrices and equipment from original editor.
3. Build LEV/WLD/WLD0/MMP/object-world conversion with coordinate transform, map placement, terrain collision/portals, minimap axes. Use original EditorLevel and viewer as oracle.
4. Build GUI parser from 41 indexed XML layouts, localization and atlas; generate ID registry and Godot controls. Do not assume every C++ handler is already indexed.
5. Implement all smaller format families, tools-only outputs, RCC, quest/NPCTalk/glogic/glogicserver, help, audio, runtime configs and patch metadata.
6. Run full 55,950 client-file disposition audit. Needed platform files must decode and import, original Win32 binaries explicitly retired, server configs/DB excluded, unknowns individually blocked. Output report and diff rather than silent failure.

## Vertical slice acceptance

- One legacy map with terrain/materials, static objects, NPC spawn, gate, minimap, collision and weather.
- One original-character archetype with baseline skeleton, equipment/weapon attachment, idle/run/attack/hit and blending.
- Original login and field server accept the Godot client, state appears correctly, movement and character state are synchronized.
- Godot UI presents HP/MP/SP, chat, inventory, skill tray, map and quest; actions server-validated.
- A basic Studio item/mesh/level edit is visible in both browser preview and Godot desktop plugin; generated content validates; no originals overwritten.
- Windows and Android work from the same converted source data, with platform-specific packaged textures/budgets.

## Work streams that can run in parallel safely

A) inventory and format discovery; B) skeleton/animation converter; C) world map converter; D) networking capture/ABI research; E) GUI ID/handler mapping; F) Studio UX/API design; G) server/DB isolated baseline. Integration occurs only after the shared canonical IR, IDs, coordinates and schema contracts are reviewed.

## Exit evidence

For each gate create short machine-readable evidence: commit/branch, pinned toolchain, source/asset hashes, fixture locations (no secret bytes), coverage count, failed and blocked records, platform logs and reviewer. Remain BLOCKED rather than claiming parity from a successful parser scan or screen render.

See [00_EVIDENCE_AND_COMPLETENESS](00_EVIDENCE_AND_COMPLETENESS.md) and [17_GAPS_AND_PROOF_QUEUE](17_GAPS_AND_PROOF_QUEUE.md).
