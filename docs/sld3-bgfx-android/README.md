# SDL 3.4.22 + bgfx RAN Online Android port — architecture and implementation contract
**Status:** DESIGN / SOURCE-INDEXED; **not** a compiled, converted, or on-device-tested Android client. **Snapshot:** 2026-12-05, repository main at 5995eab961ed1a690191bc8dac398880782bb5e2. **Directory spelling:** `sld3` is intentionally retained because this is the exact requested path; the technology is **SDL3**, not "sld3". iOS companion is [../sdl3-bgdx-ios](../sdl3-bgdx-ios/README.md) (requested `bgdx` spelling; technology **bgfx**).

## SDL version baseline — updated 2026-12-14

Use **SDL 3.4.22** for Android, the shared native mobile platform layer, and the iOS sibling. The required upstream tag is [`release-3.4.22`](https://github.com/libsdl-org/SDL/releases/tag/release-3.4.22). SDL Java classes, native libraries, headers, and Apple frameworks must all come from this same release; do not resolve a floating `main`, `release-3.4.x`, or `latest` dependency.

The [Android build guide](01_ANDROID_STUDIO_CMAKE.md), [iOS build guide](../sdl3-bgdx-ios/01_IOS_XCODE_CMAKE.md), and [vendor references](REFERENCES.md) specify the matching packages and source pin. This is the documented dependency baseline; supplying the dependency, enforcing it in build configuration, and proving Android/iOS builds remain implementation gates.

## Nonnegotiable objectives
1. Preserve gameplay and original IDs while replacing **Windows/D3D9-only client runtime** with a native SDL3 C++ application, bgfx renderer, native Android host, and portable, separately versioned content/codec layers.
2. Keep **ServerLogin, ServerAgent, ServerField, ServerSession** and SQL/ODBC on the trusted Windows/server side. Mobile becomes an untrusted, visually responsive client; enforce mutations authoritatively.
3. Rebuild **every** HUD/window/action and data-dependent interaction from `Lib_ClientUI/Interface` and `data/gui`; adapt keyboard/mouse to touch/gamepad/IME without deleting functionality.
4. Build **all** client-required assets through deterministic offline conversion, not by loading arbitrary D3D objects or desktop DLLs on Android. Download signed, immutable content packs through Cloudflare R2.
5. Retain editing capabilities: a unified **RAN Studio** web/PWA editor with phone/tablet UI, native-device preview bridge, secured server-side format import/export and remote preview; preserve Windows editors until feature parity is proven.
6. No omissions: **every tracked original file** must have a mobile disposition, and **every original editor command** must have a parity record. Exclusion and unknown are explicit results, not silent drops.

## What is verified from this repository
- Source root: `RanSource/RanOnline.sln`, `GameClient`, `Lib_Engine`, `Lib_Client`, `Lib_ClientUI`, `Lib_Network`, 14 named editor projects, GMTool, utilities, four server projects, and bundled Windows SDK/dependencies. Original renderer is **Direct3D 9**, per [../codebase/RENDERING.md](../codebase/RENDERING.md).
- Client distribution: `RanClient/RAN EP7/` (with space), **not** `RanClient/data`. `RanClient/CFG` and `RanClient/Database` are server-only. Many assets are Git LFS pointers, not actual convertible bytes.
- Existing exhaustive Git-tree enumeration: **3,401 source + 55,950 client = 59,351** tracked paths, classified provisionally in **71 CSV shards**. See [../godotport/19_MEASURED_COVERAGE_AND_FORMAT_VARIANTS.md](../godotport/19_MEASURED_COVERAGE_AND_FORMAT_VARIANTS.md) and [manifest](../godotport/generated/manifest/README.md). Neither byte-level conversion nor runtime compatibility is proven by those counts.
- Prior source evidence and location atlas: [../codebase/README.md](../codebase/README.md), [../godotport/01_REPOSITORY_LOCATION_ATLAS.md](../godotport/01_REPOSITORY_LOCATION_ATLAS.md). This plan is a **different renderer/client path**, reusing discovery and conversion tests, **not** a claim that Godot content exports are directly bgfx-compatible.

## Read in order
| Document | Decision / deliverable |
|---|---|
| [00_BASELINE_AND_COVERAGE.md](00_BASELINE_AND_COVERAGE.md) | Root/source/client map, file-by-file manifest rules, classification and evidence |
| [01_ANDROID_STUDIO_CMAKE.md](01_ANDROID_STUDIO_CMAKE.md) | Android Studio/Gradle/NDK/CMake/SDL3/bgfx, ABI, lifecycle and packaging |
| [02_CONTENT_CONVERSION.md](02_CONTENT_CONVERSION.md) | All source data families, conversion pipeline, format variants and geometry math |
| [03_RENDERER_AND_EFFECTS.md](03_RENDERER_AND_EFFECTS.md) | World draw-order, characters, shaders, effects, weather, water, audio and tuning |
| [04_SERVER_AUTHORITY_PROTOCOL.md](04_SERVER_AUTHORITY_PROTOCOL.md) | Login→Agent→Field→Session integration, security and authoritative rules |
| [05_MOBILE_UI_PARITY.md](05_MOBILE_UI_PARITY.md) | Original-control registries, new screen layouts and touch-first input |
| [06_R2_CONTENT_DELIVERY.md](06_R2_CONTENT_DELIVERY.md) | CDN architecture, signed manifests, incremental download, recovery |
| [07_UNIFIED_EDITING_STUDIO.md](07_UNIFIED_EDITING_STUDIO.md) | MobNpc/Item/Text/Effect/CharEffect and EVERY editor/admin family |
| [08_QUALITY_RELEASE_GATES.md](08_QUALITY_RELEASE_GATES.md) | Test matrices, calculations, benchmark budgets and signoff |
| [09_SOURCE_CROSSWALK.md](09_SOURCE_CROSSWALK.md) | All top-level source modules and low-level exact file candidates |
| [10_GAPS_AND_PROOF_QUEUE.md](10_GAPS_AND_PROOF_QUEUE.md) | Fail-closed unknowns and audit ledger |
| [11_IMPLEMENTATION_SEQUENCE.md](11_IMPLEMENTATION_SEQUENCE.md) | Dependency-ordered engineering execution contracts |
| [12_MEASURED_STATIC_AUDIT.md](12_MEASURED_STATIC_AUDIT.md) | Verified 59,351-path dispositions, 3,709 editor resource-ID candidates, Python CI evidence and unknowns |
| [13_ANDROID_STUDIO_MCP.md](13_ANDROID_STUDIO_MCP.md) | Repo MCP/CLI tools, Android Studio connections, Gradle/CMake prerequisites, agent workflow and validation boundaries |
| [REFERENCES.md](REFERENCES.md) | Upstream specifications, licenses and retrieval date |

## Checked-in implementation starting point
[Android Studio + CMake + SDL3 starter](../../MobilePort/README.md) · [mobile file ledger generator](../../MobilePort/tools/generate_mobile_ledger.py) · [editor action candidate scanner](../../MobilePort/tools/generate_editor_ledger.py). These are working source/artifact **scaffolds**, not evidence of a fully converted original client, registered editors or released APK.

The [mobile-friendly Studio draft workspace](../../MobilePort/studio-prototype/README.md) provides browser-based local JSON draft editing and the [development pack tool](../../MobilePort/tools/dev_pack.py) handles explicitly pre-converted data. Neither is an original-format editor, production R2 updater, or authenticated GM console.

## Proposed runtime boundaries
~~~text
Android Activity (SDL3 SDLActivity/JNI) / iOS SDL3/UIKit
  ├─ SDL3 events, touch, controller, IME, audio, lifecycle
  ├─ RAN Mobile Core (portable C++20: stage FSM, UI view-models, content handles)
  │    ├─ Network: isolated original wire-codec + async transport + reconnect
  │    ├─ Game: server snapshots + rendering interpolation only
  │    └─ UI: ID-preserving responsive panels + accessible widgets
  ├─ bgfx render graph: world, characters, UI, alpha, VFX, sky/water/post
  └─ ContentStore: verified packs → IR runtime meshes/shaders/audio/data
                       ↑
  RAN Studio (web editor + isolated converter workers + mobile preview)
                       ↑
  Original Windows editors, format readers/writers, archived assets
Mobile → authenticated legacy-protocol-compatible gateway (if needed)
         → existing Login / Agent / Field / Session → existing DB/ODBC
Mobile → HTTPS manifest/auth endpoint → R2 custom-domain CDN or signed API GET
~~~

**Critical:** Moving every mutation to server authority can require coordinated server changes; the docs distinguish the game's already-authoritative `GLChar/GLGaeaServer` code from client-only assumptions that require auditing. No TLS, packet layout, login port, shader equivalence or working APK is invented.

## Completion semantics
`E1` means source paths inventoried, `E2` static source association, `E3` format parsed with hydrated fixtures, `E4` original/mobile parity tested, `E5` release evidence. A path is NOT "mobile compatible" until `E4/E5` with on-device proof. 100% means (a) 100% *disposition*, including excluded binaries/DB/server configs; (b) zero unexplained required content; (c) every original UI/editor action mapped; (d) green integration/performance/security gates. Current result: **documented architecture and E1/E2 mapping, not complete conversion**.

Sources: [codebase coverage](../codebase/COVERAGE.md) · [Godot proof policy](../godotport/00_EVIDENCE_AND_COMPLETENESS.md) · [generated source index](../codebase/generated/SOURCE_INDEX.md).
