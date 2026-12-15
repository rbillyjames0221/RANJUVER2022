# No-guess gaps / blockers / independent audit register
**Status at documentation time:** source directories and inventories verified (E1) and selected source behavior cross-referenced (E2). **Actual decoded assets, portable renderer, device apps, complete editor parity, server integration, R2 deployment are unverified (E3–E5).** Do not promise 100% implementation from an E1/E2 table.

## P0 blockers before calling any original data mobile-compatible
| ID | Missing proof / failure mode | Source to examine | Closure evidence |
|---|---|---|---|
| P00 | Current main and asset tree drift vs 59,351 baseline | Git trees, [Godot manifest](../godotport/generated/manifest/README.md) | full git-ls-files and SHA reconciliation |
| P01 | Git LFS objects (previous inventory reports tens of thousands) not hydrated | [LFS_INDEX](../codebase/generated/LFS_INDEX.md) | hashes/size of original binary fixtures vs LFS OID |
| P02 | Engine SDK/runtime licensing and redistribution of bundled client art | `Tik`, original DLLs and client files | signed legal/dependency ownership review |
| P03 | All format signatures/versions and unknown suffixes | `GLLevelFileSaveLoad`, `DxEffect*`, `DxSkin*`, `GLogicData*` | golden byte fixtures, complete format readers |
| P04 | `.mtf/.wld/.wld0/.mmp/.mxf/.cps/.chf/.abl/.aps/.abf/.vps/.vcf` semantics | original readers/writers/editor dialogs | per-version schema and roundtrip results |
| P05 | `.egp`, `.effskin*` and every char effect mode | `Lib_Engine/DxEffect/{Char,EffAni,EffKeep,EffProj,Single}` | per-subtype emulation screenshot/timeline |
| P06 | D3D9 → Vulkan/GLES shader/fixed state parity | original draw states and HLSL code | GPU capture and shader variant registry |
| P07 | Material alpha/water/weather/refraction/cloth/toon | DxEffect families | original/mobile golden render and FPS/VRAM |
| P08 | Map collision, nav, zone gate/portals and scale | `DxOctree`/`NsCollisionMap`/`GLLevelFile` | same pathing, portal position, collision queries |
| P09 | Original source compiler defines / data variants | VS project build + source | actual preprocessor/build matrix |
| P10 | Every UI control ID-to-handler and touch equivalent | UI XML, CInner/COuterInterface, 6,891 index | machine-readable action registry, tests |
| P11 | Original packet IDs, ABI, encryption and handshake | `Lib_Network`, GL*Msg, captures | full opcode + byte fixtures and fuzz pass |
| P12 | Which client gameplay checks require moving to Field | `GLCharacter` vs `GLChar/GLGaeaServer` | authority matrix and server-side protection tests |
| P13 | Correct 4-server socket and session routing | stage/NetClient/Server*Msg and configs | real traces + reconnect and duplicate login |
| P14 | Android Vulkan surface/renderer fallback and frame pacing | SDL 3.4.22 (`release-3.4.22`) + separately pinned bgfx revision | ARM64 APK with real GPU device captures |
| P15 | iOS UIKit→Metal drawable and distribution signing | SDL 3.4.22 + iOS bgfx project | Xcode device archive + physical iPhone/iPad smoke |
| P16 | Mobile shader, GPU texture cap, thermal and memory targets | mobile builds + converted asset packs | tier-specific sustained 15+ minute profiling |
| P17 | Full tool menu/dialog command discovery | all Editor*.rc, `GMTool.rc`, resource.h, view handlers | one-to-one recorded UI action ledger |
| P18 | Does standalone "Effect Tool/CharEffect Tool" exist in imported tree? | root `RanSource` has no named standalone EffectTool/CharEffectTool project; check code & external artifacts | evidence-based provenance; implement functions regardless |
| P19 | Safe old-format edit/write-back (not just view) | every legacy Save*/Load* | independent import→modify→write→reopen in old tool |
| P20 | GM/DB authority and audit | `GMTool/Logic/*` + original server | whitelisted RBAC API, MFA, no raw ODBC, rollback |
| P21 | SDL 3.4.22 Android Studio CMake integration and dependency enforcement | official `release-3.4.22` template/AAR, separately pinned bgfx build | verified SDL 3.4.22 artifacts/header/runtime + reproducible Gradle/native build without hand edit |
| P22 | Remote content signing and cache/integrity, rollback | R2 manifest/gateway code | real staged R2 test with malicious artifact cases |
| P23 | App Store/Play Store policies, age/privacy, content rights | mobile releases | current policy review + approval |
| P24 | iOS IPv6/NAT64 and dual-stack protocol payloads | original wire and edge | physical IPv6-only network acceptance |
| P25 | Audio loop sync, SFX/FX event timing and touch haptics | `DxSound`, animation keys | original/mobile time-coded trace |
| P26 | GPU/bgfx rendering of thousands of actors and invisible world | `GLGaeaClient` + renderer | 30/60 target sustained perf/memory/network simulation |

## Detailed closure metadata
`issue_id | severity | source_path | source_func:line | affected_original_paths | native_ids | format_signature | mobile_module | platform | relevant_test_fixture | expected_numeric_visual | observed | regression | owner | reviewer | status | evidence_link | approved_deviation`.

Statuses: `UNREAD → SOURCE_LOCATED → STRUCTURE_PROPOSED → FORMAT_PROVEN → CONVERTED → SEMANTIC_TESTED → DEVICE_TESTED → RELEASE_APPROVED`; `BLOCKED` with explanation. No percentage label on a row purely because a proposed target exists.

## Doubt checklist applied to every line of documentation
1. Is filename/extension based on Git tree or guessed usage? 2. Has actual original binary been hydrated from Git LFS? 3. Are reader *and* writer source identified for that version? 4. Have server-only and client projections been split? 5. Is math from precise original arithmetic and active defines? 6. Is runtime test in screenshot/packet fixture, not only a parser static scan? 7. Does device support match a specific GPU/OS/revision? 8. Has a license/secret check been completed?

The current project cannot truthfully report zero outstanding issues. Treat these as engineering work items that must be closed with verified artifacts.
