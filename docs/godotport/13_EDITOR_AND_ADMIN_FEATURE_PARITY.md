# Unified tools: complete existing editor and GM-tool parity inventory

## Mandatory migration rule

Every *existing executable, panel, workflow and serializer operation* must be inventoried from VS project resources, menus, dialogs, toolbar command IDs and actual source handlers before declaring parity. This table maps known tools, not every sub-dialog yet. Retire only once CREATE, OPEN, EDIT, VALIDATE, SAVE/EXPORT, IMPORT, PREVIEW, UNDO/REDO, BATCH and ERROR behavior is proven for each applicable feature. Source-of-truth editor pages: [BUILD_EDITORS](../codebase/BUILD_EDITORS.md), [source indexes](../codebase/generated/SOURCE_INDEX.md), [all directory inventories](../codebase/inventory/RanSource/README.md).

| Current RanSource/ tool | Unified RAN Studio module | Functions to discover/implement | Data/reader authority |
|---|---|---|---|
| EditorItem | Items & Equipment | item record types, slots, attributes, upgrade levels, restrictions, rarity, sockets, visuals, pricing | GLItem*, GLItemMan, GLInventory |
| EditGenItem | Drops & Generation | monster/item generation pools, rates, reward previews, probability/limits | GLItemGenerate*, GLQuestGenItem |
| EditorItemMix | Crafting & Recipes | input/output recipes, costs, chances, grade restrictions, effects | GLItemMix*, GLItemMixMan |
| EditorSkill | Skills, Combat & Buffs | skill trees, level/grade, prerequisites, targeting, radius, cost, cooldown, status, fx/sfx, animation | GLSkill*, GLSkillBasic/Apply/Special |
| EditorMobNpc | Monsters & NPCs | templates, stats, AI/reaction, schedules, drop groups, shop/exchange, spawn | GLCrowData*, GLCrowSkill |
| EditorNpcAction | NPC Dialogue & Actions | conversation branching, conditions, localization, action links | Lib_Client/NpcTalk; GLQuest* |
| EditorQuest | Quests & Dialogue | objectives, steps, triggers, rewards, area/level gating, dependencies | GLQuest*, GLQuestMan |
| EditorActivity | Activities & Events | scheduling, progression, rewards, attendance/event data | GLActivity* |
| EditorLevel | World & Level | terrain layers, objects, placement, collisions/nav, spawns, weather/fog/light, portal/gate, level metadata | GLLevelFile*, DxMapEditMan*, DxOctree |
| EditorMapsList | World Atlas | map IDs/order/groups, map transitions, minimap, level links | GLMapList*, GLMapNode |
| EditorSkinChar | Character & Skeleton | classes/characters, skin, bone hierarchy, animation preview, equipment socket | DxSkinChar*, DxSkinAni* |
| EditorSkinPiece | Piece & Equipment | mesh/skin/piece preview, materials, wearable slots, armor/weapon attachment | DxSkinPiece*, DxPiece* |
| EditorTaxi | Travel Routes | stops, routes, prices/requirements and server travel IDs | GLTaxiData*, GLBus* |
| EditorText | Localization & Text | languages, IDs, resources, search, fallback, source references, missing translations | GLStringTable, GameTextLoader |
| GameViewer | Asset Viewer | characters/maps/meshes/animation/material/effect inspection | Lib_Engine/Meshs and game viewer |
| GameEmulator | Test Harness | offline test world/stage fixture and rendering simulation | GameEmulator stage and source init |
| CryptionRCC | Archive Tools | pack/unpack/inspect/verify versioned RCC variants | GLogicData/Unzipper, Crypt |
| FileCrypt | Encryption Tools | inspect/sign/convert legacy file encoding where lawful | XMLEncrypt/Crypt; isolate secrets |
| GMTool | Administrative Operations | see detailed controlled feature registry below | GMTool/Logic + server validation |
| BugTrap | Diagnostics | crash reporting and in-game logs | original crash/logger system |

Do not conflate EditorItem vs EditGenItem vs EditorItemMix; the new tool unifies UI/navigation **without losing their distinct data formats or validations**.

## Authoring modules beyond old editors (new requirements)

World Builder (chunk streaming, navmesh, collision, object painter, material layering, NPC/event pins, minimap bake, LOD), Character Studio (rest/bind pose, bone/sockets, outfit previews and rig validation), VFX Studio (EGP/effect graph, weather/water/sky, timeline), Material Studio (DDS/MTF inspector and mobile compression), Animation Studio (blend trees and attack events), UI Studio (Godot Themes and original XML ID map), Audio Studio (SFX/BGM banks and cue triggers), Economy Simulator (shop/drops/upgrade outcome with server rule vectors), Data Diff Viewer, Localizer, Server Event Planner, Game Pack Builder, Reference Graph Viewer, Test Vector Runner and Release Publisher.

**Separate editing gameplay data from online live-game operations.** Server-approved publish/change process must be explicit; some data require restart, schema version or database migration.

## GMTool / privileged administration: mandatory behavior registry

The existing GMTool's actual commands must be discovered through GMTool/Logic and all resource command IDs, then categorized:
- **Players/accounts:** search, session status, disconnect/kick (if implemented), mute/ban/unban, security/access review, historical audit, account support; authority and permission.
- **Characters:** locate/inspect stats, gear, map, status, currency, skills, level, reset/repair and teleport (only commands actually supported by server).
- **Inventory/economy:** inspect/log item source/ownership, controlled grant/revoke/recovery, gold/currency changes, shop and item-market issues, duplicate prevention.
- **World/event:** inspect map/field, NPC/monster spawn controls, event toggles, notices, PvP, guild/club states, time/maintenance.
- **Communication:** announcement, mail/notes, moderation and customer support logs; privacy policy.
- **System operations:** server presence/health, field/world status, version deployment, logs, backed-up DB actions, crash diagnostics.
- **Reports:** user/item/GM action logs, events, economy sinks/sources, fraud detection and audit exports.

This list is a **discovery taxonomy**, not an assertion that every command exists in the old GMTool. Every existing command needs exact source file/handler, current permission/validation, affected server/database procedure, risk score, equivalent Studio API, test and signoff. Missing actual source evidence = UNVERIFIED.

## Security by design for RAN Studio Admin

- Never expose arbitrary SQL, process shell, file-browser, unauthenticated game server socket, GM raw packet or server password through Web.
- Read-only tools first; write actions require per-resource roles, whitelisted server operation, audit ID, reason, limits, confirmation, idempotency key and optionally two-person approval.
- Run on isolated management network with TLS and MFA; verify every command is checked on authority side, not just hidden in frontend.
- Distinguish editor changes vs live GM mutation; retain write journal and restore/rollback where semantically possible.
- Test permissions for each role, multioperator race, disconnected server, stale revision, duplicate request, database retry and unauthorized API.

## Feature completion ledger template

tool | original_exe/project | menu/dialog/resource ID | source handler:line | file format/read/write | feature behavior | IR schema | Web page | Godot dock | Preview test | Export/readback test | Permission | Status | Reviewer | Evidence URL.

Do not label complete until **all original menu commands and control actions** have mapped ledger entries and acceptance evidence. The full per-file source inventory is an essential audit input; the high-level [BUILD_EDITORS](../codebase/BUILD_EDITORS.md) document is not sufficient by itself.
