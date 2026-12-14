# Dependency-ordered complete Android + iOS delivery program
This is an actionable, gate-driven execution spec, **not** a forecast or a claim of full implementation. Every phase can run in workstreams, but no "complete" label until defined evidence exists.

## P0 — repository evidence and preservation
- Tag/record current source and client Git tree SHA + LFS pointers; run existing `docs/godotport/tools/build_manifest.py` and mobile ledger generator; compare 59,351 baseline rows and reconcile changes.
- Inventory **every** original editor .rc menu/command/ID, UI XML control, source format reader/writer, compiled region/feature macro, all named server handlers and socket/session links. Produce ledger CSV and unknown/blocker list, not a narrative-only inventory.
- Isolate original Windows client+four servers with disposable DB and no real users; capture fixed baseline of map and characters, packet exchanges, original editor output screenshots and checksums.
- Write provenance/license/secrets policy; never run unreviewed original binaries on public endpoints or commit keys.

## P1 — portable foundations (can parallelize)

**SDL baseline:** use **3.4.22** (`release-3.4.22`) for both mobile platforms, with matching headers/runtime/Java or framework artifacts. Record the [source and package pins](REFERENCES.md) in build evidence; dependency acquisition and version enforcement must be implemented before claiming reproducible builds.

1. `RanMobileCore`: exact legacy ID wrappers, typed event/message queues, coordinate and numeric test fixtures, bounded stream readers, localization, Unicode paths and casefold reference resolution. Build desktop host first for fast tests.
2. `FormatLab`: hydrate LFS fixture set; implement versioned decoders/writers → canonical IR with strict unknown field retention and dependency graph. All source assets classification must remain visible.
3. `MobileShell`: Android Studio Gradle + SDL 3.4.22 host + CMake, bgfx Vulkan/GLES, input/SDL lifecycle; iOS Xcode + SDL 3.4.22 + bgfx Metal. Minimal explicit geometry/present and platform checks before game content.
4. `ShaderLab`: shaderc backend targets, fixed-function state adapters, material variants and GPU texture compression; software reflection/texel tests.
5. `R2Patcher`: signed manifest library, verified chunk downloader, interrupted-download journal, atomic pack activate/rollback, cache and mobile consent UI.
6. `ProtocolLab`: original byte capture corpus, replayable decoder, fuzz and stage FSM; coordinate server/gateway test environment.

## P2 — real first playable original-content slice
- Convert **one representative school/map zone** with correct terrain/grid/static objects, collision/nav, gates, spawn entities and minimap; render identical fixed camera golden images.
- Convert one **original class/archetype character**: skeleton/skin, gear/piece/materials, idle/run/attack/hit, pets/vehicle preview and bone-bound CharEffect; VFX/sky/water/weather representative.
- Authenticate using original **Login → Agent → Field/Session** topology; enter zone, movement, targeting, chat, inventory read, skill intent and server confirmation. All caches are replicas, never authoritative grants.
- HUD for avatar HP/MP/SP, quest/party/minimap, inventory, skill bar, buff, chat; adapt tap/drag/IME/gamepad and tablet. Test boot/download/reconnect and verified game world on real Android mid-tier.
- Single full Studio chain for ItemEdit and Effect/CharEffect: original import → draft → edit → validation → visual preview → approved export/rollback.

## P3 — full client data and feature parity
- Convert and test **every mobile-required original data file**, based on 71-shard registry; all observed format versions and anomalous files either supported or BLOCKED with documented asset/runtime consequence. Never discard unknown .bin suffix arbitrarily.
- All world zones, models/animations, gear/pets/vehicles, quests, NPC/dialogue, weather/grass/cloth/water, HUD windows and event sounds with transcoded Android/iOS runtime formats and shader variants.
- Every UI source widget action mapped, functional and responsive across every original mode: login/character, shop/trade/economy, crafting/mix, rankings/PvP, clubs/party/social, NPC/quest/maps, options/accessibility and GM-relevant read-only displays.
- Per-legacy protocol handler/packet family byte fixture; strict authoritativeness server validation matrix for every mutable operation, including item/EXP/currency/GM. Remediate field/agent/session issues with isolated Windows server changes and regression tests.
- Performance tiers, streaming/texture budgets, actor culling, animation LOD, VFX fallback, power/thermal tuning on actual mobile devices.

## P4 — unified tools feature parity
- Author **every original Editor*** tool and `EditGenItem`, `GMTool`, `GameViewer`, `GameEmulator`, `CryptionRCC/FileCrypt` successor; include all Windows effects tools' behaviors through VFX/CharEffect/Material/World Studio.
- Studio PWA/mobile uses touch 3D preview, typed inspectors, reference graph, version history, native IDs, job queue and release gateway; desktop companion native preview for exact bgfx fidelity, plus read-only reference of original client/editor images.
- Full import/export compatibility wherever source writer proven. If no readback parser, mark explicitly as one-way and do **not** retire legacy tool.
- Separate admin from player endpoints; whitelisted operations, approvals/MFA/RBAC, audit/transaction/idempotency, no direct SQL from phone/browser.

## P5 — platform hardening, publish, retirement
- Android signed App Bundle plus proven Vulkan/GLES configs; iOS signed app/Xcode test device, Metal and IPv6/NAT64; platform-specific asset packs through R2.
- Repeat Golden screenshot, network, UI, content and editor test suites; security review, asset/third-party rights, store privacy review, release rollback.
- Retire old Windows runtime/editors **only per approved feature gate**, keep original source and data as oracle. Four original servers remain running and authoritative unless separately approved for future modernization.

## Dependencies to track explicitly
- Original bytes+loaders block conversion; conversion IR blocks renderer and Studio writer; packet spec blocks real server login; server safety blocks gameplay mutations; shader/material variants block VFX; UI handler map blocks full touch parity; pack hash/signature blocks launch; Xcode/macOS+signing blocks iOS E5; GPU test hardware blocks performance signoff.
- Work in parallel with agreed `asset-schema version / coordinate profile / ID schema / packet schema / content pack format` to prevent incompatible outputs.

## "100% complete" checklist
(a) 59,351 original rows including server and retired actions reconciled against actual current Git tree, (b) every client-required format variant E3+, (c) required files E4+ and no references missing, (d) original network/authority/parity fixed and tested, (e) 6,891 original control occurrences and editor commands functionally tracked, (f) render/world/effects/audio parity across device profiles, (g) R2 signed patch & rollback tested, (h) Android APK/AAB and iOS IPA on devices, (i) owner security/legal signoff. Any missing evidence: mark **INCOMPLETE**, not silently 100%.
