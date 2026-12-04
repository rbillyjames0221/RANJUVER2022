# Toolchains, continuous validation, original parity and cross-platform delivery

## Preserve baseline before port

Capture an isolated Windows VS2022 build of RanSource/RanOnline.sln and all four servers using the actual project defines/platforms. Record compiler/link warnings, third-party SDK sources, backend config values **redacted**, original Windows client screenshots and deterministic gameplay traces. Do not run unreviewed legacy executable, SQL scripts or backups against public/live infrastructure. No tests are claimed as already executed.

## Source control and content build

- Repo: keep original RanSource/ and RanClient/ intact; put tools under RanPort, RanGodot, RanStudio and docs/godotport.
- Git LFS: verify all required OIDs and sizes before decoding; pointer text is not an asset. Keep hydration scoped per fixture and avoid unnecessary bulk transfer/quotas.
- Determinism: hash original bytes, toolchain versions, decoder/IR revisions, parameters and platform; artifact naming by hash.
- Secrets: no SQL credentials/backups/player records or embedded encryption keys in CI logs or public manifests.
- Schema migrations: versioned IR, immutable conversions, compatibility matrix, semantic diff and reversible publish/rollback.

## CI pipeline (desired workflow, not yet implemented)

| Stage | Trigger | Pass condition |
|---|---|---|
| 1 inventory | every change to RanSource, RanClient or docs/godotport/scripts | every tracked source/client file has row and status; changed tree/count reviewed |
| 2 decoder fixtures | converter/schema change | every observed supported format version and corrupt input tested; unknown count reported |
| 3 graph audit | content change | no unresolved mandatory native ID/path refs, case collision or unexpected cycle |
| 4 native builds | C++/Godot change | portable core builds Windows, Linux, macOS and Android/iOS toolchains as available; static checks |
| 5 import | asset change | pinned Godot headless import succeeds, generated resources readable |
| 6 semantic parity | original/IR/Godot change | numeric, skin, map, animation and UI ID fixtures pass |
| 7 protocol | networking change | packet fixture suite, fuzzing and disposable-server integration |
| 8 visuals/perf | rendering change | per-scene golden screenshots and budgets on actual hardware |
| 9 UI | web/plugin change | responsive layouts, controls, permissions, e2e editing, optimistic lock |
| 10 publish | release approval | immutable signed artifacts, compatibility and rollback verified |

**Important:** headless Godot import can check parsing/resource generation, but does not substitute for GPU screenshot/render/device tests; use actual target runtime for graphics. Build one native extension per ABI/platform (and retain matching Godot version).

## Cross-platform test targets

Windows x64 original baseline + Godot; Android ARM64 entry/mid-range, varied GPUs and OS; Linux x64; macOS Apple Silicon and Intel where feasible; iOS ARM64 via macOS/Xcode. Check licensing and code signing, export templates, bundled libraries, required permissions, storage, case-sensitive paths, touch/keyboard, app suspend/resume, packet reconnect and startup content verification. Pin **exact** Godot release, godot-cpp branch, SDK/NDK/Xcode versions; verify supported exports from their official documentation, not from folder names.

Web is RAN Studio interface, not necessarily a full production Godot MMORPG web client. Godot 4 HTML5 export uses the Compatibility renderer; raw legacy TCP clients cannot run in browser as-is, and a browser-built GDExtension needs explicit WebAssembly compilation and web export support. Do not assume Godot **web editor** supports the same native extensions as desktop.

## Concrete tests

1. Raw format decode: valid and corrupted/misaligned/multi-version snapshots, pointer-only, missing partner, read-only permissions, non-ASCII path/case collision.
2. Geometric: triangle winding, skin weights and skeleton at times, collision/nav vs mesh, world chunk seam.
3. Effect: alpha/depth, fog/water/sky, blend/texture semantics, particle timing.
4. Rule: deterministic source vs portable C++ calculations and wire precision (see doc 09).
5. Network: original server and Godot client on disposable accounts; login, character, world, movement, combat, inventories, guild, map transitions and reconnect.
6. UI: each original control ID/menu/click/shortcut/text value vs new Godot UI; mobile safe-area, accessibility and localization.
7. Studio: import→edit draft→validate→preview→approve→publish→rollback; prevent concurrent/lost updates; security role and audit invariants.
8. Operations: backups, health dashboards, moderation and GM actions with fail-closed defaults, dry run and rollback.

## Release gates

Alpha = one map/character full load + server login/movement + 1 editor; Beta = 100% client-required family support, editor matrix major features + complete network integration; RC = every tracked file disposition and required content fixtures green, anti-cheat replacement review, security signoff and target-device frame/memory budgets. Do not use a '100%' label for static indexes.

Original sources: [BUILD_EDITORS](../codebase/BUILD_EDITORS.md), [COVERAGE](../codebase/COVERAGE.md), [LFS_INDEX](../codebase/generated/LFS_INDEX.md).
