# Verified static mobile-port inventory and original editor resource scan
**Audit date:** 2026-12-05 (Asia/Manila). **Code revision:** `c8c237a8101557297549fa2463cd05a1806413bb`. **GitHub Actions evidence:** [successful source and editor audit run](https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/47438333012). **Status:** **10/10 Python tests green**, static inventory and editor scanner succeeded, artifacts uploaded; **zero converted/mobile-runtime verified original paths** and **zero old editor actions proven functionally equivalent**. This is an E1/E2 audit, NOT an APK/iOS/MFC editor parity test.

## Full original file disposition as measured by script
Source of raw rows is [original 71-shard manifest](../godotport/generated/manifest/README.md); measured with [generate_mobile_ledger.py](../../MobilePort/tools/generate_mobile_ledger.py).

| Platform-proposed disposition | Original files | Meaning |
|---|---:|---|
| MOBILE_CONVERSION_REQUIRED | **55,216** | likely device-required original client content; not decoded/converted |
| SPLIT_AND_PORTABILITY_AUDIT | **2,283** | shared C++ engine/network/client/helper code needs port/keep-server split |
| STUDIO_ONLY_REIMPLEMENT | **691** | source editor/GM/viewer/project files to replace with secured Studio |
| SERVER_ONLY_NOT_SHIPPED | **680** | original server source, original database/config/server-game-data; keep confidential |
| VENDOR_OR_LEGACY_REVIEW | **357** | third-party/Win32 resources and dependency provenance |
| RETIRED_NOT_SHIPPED | **65** | desktop/Hackshield Windows binaries and client components |
| ISOLATED_CONVERTER_ONLY | **23** | legacy crypto/resource import/export utility code kept off device |
| REPLACE_WINDOWS_CLIENT | **16** | Windows client shell/solution; native SDL3/bgfx host replacement |
| REVIEW_MOBILE_SAFE_SUBSET | **10** | client help/runtime settings require content/security selection |
| STUDIO_ONLY | **8** | original authoring-only art; don't put in game APK |
| REPLACE_WITH_SIGNED_MANIFEST | **2** | original launcher/patch metadata replaced by R2 content delivery |
| **TOTAL** | **59,351** | **55,950 client + 3,401 source**, no missing/duplicate original paths in inventory |

**Important:** This is automated *path-family classification* and proposed disposition. Not every item assigned `MOBILE_CONVERSION_REQUIRED` has been proven needed on mobile. The 55,216 is an engineering review queue, **not** 55,216 assets already compatible. All counts are tied to the original Git-tree snapshot; rerun on changes.

## Original UI and editor action candidate counts
The existing UI XML parser indexed **6,891 control occurrences / 6,516 unique IDs** across the original client, but mobile touch interaction parity is NOT validated. The new editor scanner inspected original editor `resource.h`, `.rc` tokens and C++ message-map/switch-case candidates: **3,709 distinct (project, resource ID) pairs** across 20 original tool/engine roots. These are *resource ID candidates*, NOT verified button clicks/actions. Some are dialogs, strings and noninteractive labels.

| Original project | Candidate resource IDs | Replacement |
|---|---:|---|
| `EditorItem` | 404 | Items/Equipment |
| `EditGenItem` | 50 | Drop/Generation |
| `EditorItemMix` | 78 | ItemMix/Crafting |
| `EditorSkill` | 259 | Skill/Combat |
| `EditorMobNpc` | 211 | Monster/NPC |
| `EditorNpcAction` | 223 | NPC dialog/action |
| `EditorQuest` | 301 | Quests |
| `EditorActivity` | 71 | Activities |
| `EditorLevel` | 340 | Level/World |
| `EditorMapsList` | 57 | World Atlas |
| `EditorSkinChar` | 250 | Character/Rig/Animation |
| `EditorSkinPiece` | 570 | Equipment/Piece |
| `EditorTaxi` | 37 | Transit/Taxi |
| `EditorText` | 72 | Text/Localization |
| `GMTool` | 583 | RBAC Admin (not in public client) |
| `GameViewer` | 133 | Asset Preview |
| `GameEmulator` | 31 | Test Scenarios |
| `CryptionRCC` | 20 | RCC Import/Export Worker |
| `FileCrypt` | 19 | Source Codec Worker |
| `Lib_Engine/DxEffect` | **0 UI resource IDs** | Effect/CharEffect Studio needs **non-RC** decoder/opcode/animation graph audit |
| **TOTAL** | **3,709** | All require function/handler and mobile interaction tests |

The zero for `DxEffect` **does not mean no effect features**. It has many C++ effect systems (Char/EffAni/EffKeep/EffProj/Single, water, particle, textures, and effect frame serializers), but **no Editor*.rc resource keys** under that engine folder. Enumerate source effect schema opcodes, typed reader/writer branches, native effect IDs, attachment sockets and all possible edit operations separately. Do not claim an actual original standalone EffectTool exists unless independently located.

## What passed in GitHub Actions
- **10 unit tests passed:** developer-only converted pack deterministic hashing, LFS pointer and executable rejection, file disposition classification and sample original editor action regex.
- Full legacy manifest reconciliation: **59,351 rows generated**, including server-only/retired assets, zero missing/duplicate paths.
- Full original editor candidate scan: **3,709 resource candidates**, 20 scan modules found and no missing module paths.
- Uploaded generated `mobile_dispositions.csv` / `editor_actions.csv` and JSON summaries as temporary workflow artifacts (retention 7 days). Re-running generates fresh reports without changing original data.
- **Not tested:** Android Studio / CMake compilation, SDL3 AAR and bgfx native libraries, Vulkan/GLES/Metal GPU output, original legacy binary decoding/writeback, original server-login/field sessions, mobile UI action parity, Studio real binary import, R2 signed downloads, device and store releases.

## Remaining work before 100% defensible completion
1. Hydrate all required LFS binaries and split 55,216 proposed converted client paths into actually required/optional/server-only/unknown based on reader/dependency evidence; **parse every format version** and record E3 proof.
2. Link 3,709 editor candidates to actual original message handlers, distinguish labels/dialogs from actions, audit effect/CharEffect **without** .rc records and record functional/roundtrip tests. Make every new Studio module (including Android/iOS access) import/edit/export original data or explicitly mark blocked.
3. Map original 6,891 UI control occurrences to distinct handlers and touch/IME/controller equivalents; test on physical phone/tablet.
4. Audit all packet opcodes, protocol ABI, server-authoritative mutations and four original server transitions; prove packet-byte and state parity.
5. Compile and test signed Android/iOS builds, shader variants/world/effects/animation/audio, R2 signed pack downloader/recovery and real-device performance/safety.

See [explicit blocker queue](10_GAPS_AND_PROOF_QUEUE.md) and [release gates](08_QUALITY_RELEASE_GATES.md). Never collapse E1/E2 baseline coverage into a claim that mobile conversion and editor functional equivalence are 100% done.
