# iOS/Android consistency, Metal QA and App Store release gates

**SDL baseline:** all iOS archives and device evidence must use **SDL 3.4.22** (`release-3.4.22`), matching Android. Record framework/source provenance, extracted dependency hashes, and actual header/runtime versions using the [shared vendor pins](../sld3-bgfx-android/REFERENCES.md). This requirement does not mark any iOS build or device gate as passed.

iOS intentionally shares original source catalog, protocol codec, gameplay snapshots, data IR and editor web service. Android-first renderer Vulkan/GLES and iOS Metal require separate shader outputs and GPU certification. Master [QA gates](../sld3-bgfx-android/08_QUALITY_RELEASE_GATES.md) and [unknown queue](../sld3-bgfx-android/10_GAPS_AND_PROOF_QUEUE.md).

## Matrix
| Feature | Android | iOS | Shared assertion |
|---|---|---|---|
| bootstrap host | SDL3 SDLActivity/NDK | SDL3/UIKit/Xcode | correct entrypoint, stop/resume |
| renderer | bgfx Vulkan/GLES | bgfx Metal | identical map geometry, camera math, actor animation, alpha/water/sky/FX sequencing |
| asset data | platform textures/shaders | ASTC/Metal shaders | exact native IDs and event timing, same canonical asset IR revision |
| storage | app internal files | app sandbox support/caches | signed immutable pack and active manifest/rollback |
| network | native TCP or compatible TLS/IPv6 gateway | NAT64/IPv6 compliant | same Login/Agent/Field/Session and authoritative server snapshots |
| input | SDL3 touch/controllers/IME | SDL3+UIKit safe area/keyboard/accessibility | per-control ID and action response parity |
| remote Studio | Android browser/PWA | iOS Safari/PWA | same typed edit, approvals, readback and audit |
| store update | Play Store binaries | App Store binaries | R2 delivers assets only, no unreviewed executable changes |

## Required real-device cases
- Original server disposable test: account creation/login, version failure, character/field handoff, movement, cast, NPC purchase, quest reward, trade cancel/commit, inventory reconnect and duplicate-login prevention. All server authority events recorded (redacted).
- Renderer: original Windows reference vs physical iOS/Android screenshot (exact camera/scene/t), water alpha+fog+shadow, skeletal bone animation, item material, CharEffect, VFX timeline, daylight/weather transition and video capture; report variances instead of asserting pixel perfection.
- iOS lifecycle: notification/call interruption, app background/resume, memory warning, heating/battery adaptation, safe area/rotation, keyboard/IME, external controller and accessibility tree.
- iOS downloads: first-install size disclosure, R2 HTTPS connection, validation of signed manifest and per-pack hash, signed key rotation, 403/404/5xx/network fail, partial/resume, low disk and rollback. Ensure not shipping APK or .so into app data.
- Network edge: test IPv6-only NAT64 actual device, mobile hotspot, airplane-mode, time drift, captive portal and flaky TLS; no hardcoded IPv4 host strings in wire stage handoff.
- Export compliance: device build `arch -arm64`, appropriate Apple signing and TestFlight, crash symbol/dSYM and App Store review materials; provenance/license/privacy review.

## Release approval evidence fields
`source_git_sha | mobile_git_sha | SDL3_sha | bgfx_sha | Xcode_version | SDK_version | device_model | iOS_version | renderer_backend | shader_variant_hash | asset_manifest_hash | protocol_fixture_version | server_config_fingerprint_redacted | approved_test_cases | app_archive_hash | reviewer | release_status`.

No iOS "ready" designation based solely on SDL3/bgfx upstream platform-support marketing, CMake generation or Android screenshots. A physical Apple device, Mac/Xcode, compatible asset pack and original server integration must all be demonstrated.
