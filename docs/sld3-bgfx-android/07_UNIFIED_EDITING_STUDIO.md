# Unified RAN Studio: every legacy editor + mobile and Windows effect authoring
## Product rule
Build **one versioned content model**, one set of verified original decoders/encoders and one immutable publish pipeline. Expose it through a **responsive browser/PWA usable on Android/iPhone/iPad** and (where needed) Windows/macOS desktop GPU editor and native preview; the player's game APK does NOT contain GM privileges, source databases or original MFC editors. No raw binary format is considered writable until its original format/version and serialization semantics are proven.

## Actual legacy executables/projects to account for (all RanSource/; repository root inspected)
| Original source | Complete replacement module | Must cover / read-back gate |
|---|---|---|
| `EditorItem` | Items & Equipment | definitions, stat requirements, price, class, visuals, buffs, inventory shape, restrictions, text/skill/effect IDs; byte/semantic roundtrip |
| `EditGenItem` | Generation/Drop Designer | loot/generation groups, filters, probabilities, grade and drop-conditions; run same server RNG fixture |
| `EditorItemMix` | Craft & Upgrade Designer | recipes, inputs, rates, costs, outcomes, validation, rollback |
| `EditorSkill` | Skills & Combat Designer | levels, class/job, action animation, targets, effect IDs, cooldown, cost, buff/debuff, server math |
| `EditorMobNpc` | Mob/NPC Designer (**MobNpc**) | monster/crow models, AI/pattern, spawn, boss, skills, shops, drop/quest links and preview |
| `EditorNpcAction` | NPC Dialogue/Action Designer | `NpcTalk` trees, conditions, triggers, options, localization, links |
| `EditorQuest` | Quest/Story Designer | prerequisites, goals, counters, kill/item NPC IDs, rewards and dialogues |
| `EditorActivity` | Activity/Event Planner | time windows, progress, rewards, server event conditions |
| `EditorLevel` | World/Map Editor | terrain, paint/blend, placement, gate/portal, walkability, collision/nav, weather, light, FX, spawn, minimap |
| `EditorMapsList` | World Atlas & Map registry | map ID, transition, realm, level rules, instance and portal connectivity |
| `EditorSkinChar` | Character/Animation Studio | `.chf/.abl/.abf/.vcf` etc, rigs, skin, sockets, poses, timeline, animation tags, dress/gear |
| `EditorSkinPiece` | Piece/Equipment Model Studio | `.cps/.aps/.vps/.pie/.pis/.pie15` etc, material, attach bone, wearable variants |
| `EditorTaxi` | Transit/Taxi Designer | stations, route graph, price, unlock, map/portal integration |
| `EditorText` | TextEdit/Localization | stable text IDs, Common/exact locale, placeholders, source encoding, bulk CSV, preview |
| `GameViewer` | Unified Asset Preview | mesh, piece, skeleton, character, animation, VFX, water/terrain, material and lighting turntable |
| `GameEmulator` | Offline Gameplay/Test Simulator | source-defined test scenes, dialogue/skill/item test fixtures, network simulation |
| `CryptionRCC` | Archive/Resource Inspector | examine/version and decode/encode RCC only with proven key/format and licensing |
| `FileCrypt` | Legacy File/Encoding Worker | approved import/export in isolated worker; preserve unknown bytes |
| `GMTool` | **Privileged Server Admin console** | exact user/char/pet/vehicle, shop/item/equipment lock, quest, logs, presets and commands; audit/API approvals |
| `BugTrap` | Diagnostic & Crash Monitoring | mobile/desktop crash evidence, redacted repro, per-build traces |

**Additional engine tools discovered:** `Lib_Engine/DxEffect/DxMapEditMan*, DxMapBlend*, DxEffectTiling*` and `DxEffect/Char/*` contain effect/world/character resource logic even where the source tree has **no standalone `EffectTool` or `CharEffectTool` Visual Studio project**. A tool called "Effect Tool" must be mapped by menu/resource/entrypoint evidence before claiming an existing standalone executable. Its *capabilities* still require dedicated new editors below.

## Full mobile authoring tool suite — first-class modules
1. **Effect/VFX Studio**: import `data/effect/*.egp`; inspect native effect ID+format version; graph of timed sprite/mesh/trail/ribbon/particles, envelopes, color/alpha, UV/tile, additive/multiply blend, depth, gravity/wind, force, material/texture, multi-phase emitters, attachment and source trigger; live playback scrubbing, FPS-independent timelines; fallback compatibility view for source features without a GPU/mobile equivalent.
2. **CharEffect Studio**: import `data/effect/char/*.effskin*`; character/skeleton list, attach bone/socket, offset/scale/orientation in original coordinate space, start/end frame, skill/weapon/event link, loop/stop/spawn, simultaneous VFX count; compare legacy `DxEffect/Char` and `EditorSkinChar` preview frame against bgfx preview.
3. **Material/Shader Studio**: map `DxMaterial*, DxTexEff*, DxShader*, .mtf` sources; texture channels, color space, UV flow/rotate, normal/specular, alpha clip/transparency, culling, fog, shadow, GPU quality toggles; show per-backend Vulkan/GLES/Metal preview and generated shaderc error trace.
4. **World/Level Studio**: map chunk terrain painting, water/river, collision/navigation editing, NPC/mob placement, taxi/portal gates, fog/light/day-night, weather timeline, static mesh arrangement, out-of-bounds edit, minimap baking and per-zone R2 streaming. Mobile interaction uses tap-select, drag handles, two-finger pan, pinch zoom, undo/redo and inspector sheets.
5. **Character/Equipment/Animation Studio**: attach mesh/piece/skin, assign material and sockets, import rig and animation clips, upper/lower blending and skill hit events, morph/cloth if supported, pet/vehicle passengers, deterministic preview and asset dependency validation.
6. **Data Studios**: Item, GenItem, ItemMix, Skill, MobNpc, NPCAction, Quest, Activity, MapsList, Taxi, TextEdit, Economy/drop simulator, NPCShop, itemshop, progression/class balance, schedules and localization; strongly typed forms with constraints and cross-field reference pickers.
7. **UI Studio**: original XML control ID inspector, texture atlas crop and quarter-pixel legacy UV view, responsive Android/iOS layouts, drag/resize, binding to server response, visual snapshots, gamepad/touch/keyboard/IME/accessibility toggles; edit safe-area templates, not image-only mockups.
8. **Sound/Audio Studio**: 3D attenuation, cue/event, stream/loop point, channel priority, language banks, haptic preview; media conversion and budget report.
9. **Runtime/patch Studio**: pack diff, review dependencies, manifest preview, R2 channel selection, key/version checks, staged download and rollback drill.
10. **Diagnostics/test Studio**: raw and IR inspectors, reference dependency graph, decode failures, unknown version queue, generated Golden screenshot and numeric comparison dashboards, build/health output.

## Mobile access architecture
~~~text
Android Chrome / iOS Safari PWA (touch inspector + WebGPU/WebGL fallback)
      ↓ HTTPS authenticated API (read/edit draft, never raw command pipe)
Studio Server (RBAC + OIDC/MFA + audit + project revision lock)
      ├─ Asset Catalog (native IDs, LFS references, signed provenance)
      ├─ Conversion Worker (sandboxed original format parsers/writers)
      ├─ Preview Worker (headless scene/screenshots/streamed 3D)
      ├─ Validation Worker (source game rules/IR/parity fixtures)
      ├─ Draft & Review Workflow (undo, diff, 2-person approval)
      ├─ Publisher (content-addressed immutable packs + R2)
      └─ Admin Gateway (role-specific, allowlisted server operations)
Existing Windows authoring tools remain installed as **format oracles** until retired.
~~~
Mobile PWA editing supports touch, keyboard, batch imports and visual preview through a WebGL/WebGPU approximation or streamed device render. The phone is **not required to parse legacy .wld/.egp binaries directly**: verified native converters run on controlled workers. If an exact Android-native offline editor is later required, reuse typed IR forms and device content (read-only unless signed draft) and sync through same REST API; no direct ODBC or arbitrary GM protocols. Desktop Studio and native client may share a bgfx preview library compiled per platform.

## Data model, editing, concurrency and publish
- `assets`: immutable original record and immutable conversion; `drafts`: per-field patch, revision/ETag, author and reason; `relations`: asset ID to dependencies; `previews`: renderer build + screenshots; `releases`: signed manifest hash and version; `audit`: who/what/old/new/result/approver. Use stable internal UUIDs **in addition** to, never instead of, native RAN IDs.
- Supported CRUD must be typed per native content format. Import old data → typed IR → edit diff → validation against original rules → export (if writer proven) → independent readback in legacy reader/editor → mobile preview → approval → publish immutable pack. If importer has no faithful writer, mark **ONE_WAY_IMPORT**; do not overwrite raw original.
- Item/skill/shop and mob changes may need synchronized server data update or service restart; client asset release alone cannot change authoritative stats/loot/RNG. Publish orchestrator handles server version compatibility and maintenance window.
- Conflict resolution: optimistic revision compare (409 on stale), no silent last-write-wins; stable IDs and diff for multiple editors; undo/redo changes in drafts, staged rollback with database reversal only when semantically safe.
- Quality: empty/small-screen/tablet/desktop views, keyboard/drag gestures, screen reader and required form fields, async validation errors, zoom/turntable snapshots, ≥48dp suggested touch targets, WCAG-informed contrast and focus. Power-user command palette/filters on desktop, compact tabs and inspector bottom sheets on phone.

## Checked-in mobile-friendly draft editor (starter, not parity)
[MobilePort/studio-prototype](../../MobilePort/studio-prototype/README.md) contains an actual responsive browser UI with **26 editor/preview/admin module entrypoints**, typed provisional fields, local draft add/duplicate/delete, undo, and JSON import/export. MobNpc, ItemEdit, TextEdit, Effect, CharEffect, World, Character and other areas are available as **draft forms only**; original binary import/export, authoritative server validation, 3D effects preview, RBAC and R2 publishing are deliberately absent. GMTool is read-only. This is useful UI scaffolding but **not evidence of old tool parity**.

## GMTool real commands and security
Actual inspected `RanSource/GMTool` contains `PageUser, PageChar, PagePet, PageVehicle, PageItemShop, PageEquipmentLock, DlgUser*, DlgChar*, DlgLocker*, DlgPresetItem*, DlgPresetSkill*, DlgQuest*, DlgShopItem*`. `GMTool/Logic` has `GMToolOdbcUser*, GMToolOdbcChar*, GMToolOdbcPet*, GMToolOdbcShop*, GMToolOdbcVehicle*, GMToolOdbcEquipmentLock*, GMToolLogs*`. Inventory the precise RC dialog/menu IDs and corresponding action handlers; distinguish **observed** action from merely proposed admin function. Never expose raw ODBC/SQL connection, uncontrolled script interpreter or GM packet to public web clients. Privileged writes require server policy, admin-only role, MFA, reason, rate cap, audit ID, dry run, confirm, idempotency and optional second approval.

## Full parity ledger required for each original dialog/menu/action
`legacy_exe | cpp:handler:line | menu/dialog/resource_ID | original_file_format | reader:line/writer:line | feature behavior | native_ids/dependencies | Studio route/form | mobile gestures | desktop fallback | preview fixture | original readback | server impact | RBAC/admin risk | status | reviewer | link`.

**Complete means each actual menu/button/event in every original editor and GMTool has a ledger row and passing fixture**; a tool category table is not enough. No original .rc files, controller actions or proprietary formats are declared fully audited in this proposal.

Source roots and partial inventories: [BUILD_EDITORS](../codebase/BUILD_EDITORS.md), [Godot editor mapping](../godotport/13_EDITOR_AND_ADMIN_FEATURE_PARITY.md), [legacy reference](../codebase/generated/SOURCE_INDEX.md).
