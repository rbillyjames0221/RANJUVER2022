# Mobile quality, calculation proof, CI and release gate policy

## Required SDL baseline

All new Android/iOS build and device evidence must identify **SDL 3.4.22**, tag `release-3.4.22`, and the selected source/package hash from [the vendor pins](REFERENCES.md). Verify matching headers and linked runtime; include the Android AAR or Apple framework provenance. A different SDL version does not satisfy this baseline. Dependency installation, automated enforcement, compilation, and device validation remain pending; historical static-audit results do not establish SDL runtime compatibility.

## Target matrix and status
**None of the following device tests have been run by this documentation effort.** Build stage numbers reflect required exit evidence, not measured compatibility.

| Dimension | Required samples / fixtures |
|---|---|
| Android | low/mid/high arm64, Mali/Adreno/PowerVR where possible, Vulkan vs GLES 3 fallback, OS min↔current, Wi‑Fi↔mobile data, phone/tablet/foldable |
| iOS | physical iPhone/iPad Apple GPUs, supported iOS range, safe areas, background, IPv6-only, Metal and asset downloads |
| desktop oracle | original Windows D3D9 client/server, isolated DB and source editors, fixed camera/character/content snapshot |
| content | 74 WLD + 56 WLD0 + 150 MMP path families, every tracked LEV, character/skin/piece/animation/effect subformat and UI XML variant; no unhydrated required file |
| feature | 6,891 original control occurrences, every original editor dialog/action, each packet enum/handler, all gameplay rules and all four service lifecycle transitions |
| attack surface | malformed packet, LFS/zip corruption, unknown codec, login theft/replay, GM privilege abuse, R2 tamper/stale/rollback, untrusted editor content |
| lifecycle | first download, rotation and resize, low disk/memory, thermal throttling, low power, call interruption, suspend/resume, server restart, reconnection |

## Calculations and target budgets (proposed, to measure)
- **Frame deadline** `B=1000/FPS` ms: 60 FPS → 16.67 ms; 30 FPS → 33.33 ms. Target comfortable headroom **≤80% average GPU/CPU budget** at selected quality (13.33 ms at 60 FPS); cap P99 spikes from real device data. Do not conflate desktop baseline from a different renderer with Android performance.
- **Texture budget**: per mip level `bytes = ceil(w/blockW) × ceil(h/blockH) × bytesPerBlock`, summed for mips; for full-level 2D textures sum ≈4/3 of level-zero blocks if dimensions large. Multiply by simultaneous resident textures; add memory allocator/mip/stream overhead. Mobile max budget must come from device telemetry, not a fixed "all phones" figure.
- **Character skin cost**: `skinned_vertices × weighted_bones × operations_per_skin + draw/material overhead`; profile shader variants, active character count, bone upload/instance/update frequency and screen resolution. Per-actor animation CPU cost = `active_rigs × bones_per_rig × blends_per_bone × update_rate`; do not infer total FPS from triangles alone.
- **World asset streaming**: RAM peak `resident_scene + decode_scratch + download_staging + temporary_renderer_targets + UI`. Disk peak = old manifest packs + new pack staging + temporary decompression + rollback retention; prevent no-space corruption.
- **Network**: input send budget depends on authoritative server tick and bandwidth `bytes/sec = packet_bytes×messages_per_sec×active_clients` plus TLS/gateway overhead and retransmits; measure queues/latency/jitter and original Field/Session update time. Avoid client-driven 60Hz sending if service only supports slower actions.
- **Coordinate/parity tolerance**: source basis/scale and precision first; compare `|p_mobile - T(p_source)|≤εposition` justified by quantization and world units, reprojection pixel error after aspect transform, quaternion dot absolute closeness for sign-invariant rotation, native ID exact equality, wire byte parity where required. Tolerance is fixture-specific and source-measured.
- **Legacy UI**: `u0=(x+0.25)/Sx` and `v0=(y+0.25)/Sy` source atlas offset, not universal new sampling rule; test actual crop on screens. Old blend-in/out alpha clamps and original inventory occupancy need numeric golden fixtures.
- **Release asset amount**: `totalRequiredDownload = Σdeduplicated_pack_download_bytes`; estimate slowest supported profile download and battery/data impact with measured network throughput.

## Device performance profiles (proposal, not benchmark)
| Tier | Target | Renderer priorities |
|---|---|---|
| low | stable 30 FPS | GLES fallback if Vulkan unstable, reduced VFX emitters, conservative render resolution, 1 shadow tier/none, texture LOD |
| mid | stable 45/60 when measured | Vulkan preferred on proven drivers, selective bloom/terrain shadow, balanced skin update frequency |
| high | stable 60 or display-policy cap | higher resolution and distance, full checked shader variants, water refraction/sky transitions |
Thermal degradation and battery draw should drive adaptive quality by measured sustained performance, not peak first-minute frame time. Provide resolution scale, shadow, grass, weather, effects, texture and FPS settings visible to users.

## Golden test suites
1. **C++ protocol** original framed bytes → portable codec: all enums/length variants, Unicode, endianness/packing, encryption/compression exact state, fuzzing, limit bypass and deterministic errors.
2. **Conversion** hydrated original → format parser → typed IR → backend material/mesh → optional legacy roundtrip. Validate source GUID/native IDs, hierarchy, normals/winding, mesh bounds, animation timing, cloth attachments, water/fog/alpha pass state, collision/nav and minimap.
3. **World** original and mobile camera anchored at known coordinates across day/night, weather, shadows and transparent objects; automated screenshot compare plus manual art review.
4. **UI** every control ID on relevant common/language XML, original event handler, mobile responsive visible target, keyboard/gamepad/touch, IME/localization and response result.
5. **Game rules** movement validation, skill/range/cooldown, HP/MP/SP, XP, drop RNG, inventory non-square items, item options/rates and PvP scoring; assert server state after every client action.
6. **Editor** import/edit/draft/conflict/preview/validate/approve/publish/rollback and re-open in old editor; mobile Chrome/Safari and keyboard desktop, multi-user edits.
7. **Content delivery** metadata+signatures, resume/ETag mismatch, 403 expired, 404, corrupt chunk, low disk, half activation, interrupted download, key rotation, downgrade/revocation, stale CDN and offline fallback.
8. **Load + safety** four original servers under gameplay/asset throughput, gateway latency and connection count, concurrent logins, SQL load, mobile attack surface and privacy crash logs.

## CI stages
`inventory-git-ls-files` → `hydrated-lfs-sanity` → `format-fixtures` → `dependency-graph-validation` → `portable-core-unit` → `Android-Gradle-CMake-build` → `iOS-Xcode-build` → `original-server-disposable-integration` → `GPU-golden-device` → `Studio-web-E2E` → `SBOM/license/secret-scan` → `R2-staging-sign-publish`. Each stage emits SHA/checksum, platform/toolchain, reproducible logs, failures and owner. CI must never run old Windows binaries/backups without isolated approval.

## Release exit gates
| Gate | Required proof |
|---|---|
| A: baseline frozen | confirmed source/client SHAs, full 59,351-path snapshot registry + diff for changes, LFS hydration status |
| B: first playable vertical slice | original map with collisions/NPC/player/equipment/skill/VFX + Login/Agent/Field/Session connectivity |
| C: complete mandatory client data | per-file disposition, no undecoded required files, dependency DAG and shader variant completeness |
| D: UI and gameplay parity | every source UI action and client-side system row mapped to a server-confirmed behavior; no client grants |
| E: authoring/editor parity | ALL original tools/actions either proven replacement or approved retained/blocked; audit/API security |
| F: platform delivery | signed AAB/IPA, R2 update/rollback, real devices, uptime/reconnect, store policy and ownership signoff |

A passing Android smoke build is **not** evidence of completed full client conversion. Track gate failure and blocker explicitly.
