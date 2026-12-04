# Doubt-first audit backlog: everything **not yet proven**

**These are blocking questions, not assumed resolved by docs/codebase.** Resolve by original C++ source, hydrated format fixtures, Windows executable/original server tests and device validation. Attach issue/owner/evidence before upgrading confidence.

| Priority | Unknown or risk | Current evidence | Required proof |
|---|---|---|---|
| P0 | Is source/client Git tree still the intended baseline? | hashes in docs/codebase | rerun complete tree/file counts and diff after every change |
| P0 | Were all 49,126 LFS objects actually stored/retrievable? | pointer manifest only | fetch scoped fixtures, check OID/size/checksum and accessibility |
| P0 | Does every filename, extension, nested directory and unknown type have a disposition? | 59,351-entry inventory but not full semantic review | generate per-file registry, explicit unknown list, no dropped path |
| P0 | Are editor and runtime source builds currently functional? | VS project metadata | isolated full build, binary inputs, flags, logs |
| P0 | Which .x variants do the loaders and importers truly support? | mesh families and source paths | file signature samples, skin/animation/material/bone fixtures |
| P0 | What exactly are .wld/.wld0/.mmp and their cross-file links? | path+format names only | reader/writer byte schemas; map prototype |
| P0 | How do .pis/.pie/.pie15, .cps/.chf/.abl/.aps/.abf/.vps/.vcf work? | loader candidates | each subtype/version and legacy authoring roundtrip |
| P0 | How do .cfg/.bin/.rcc animation and game-data variants differ? | source managers | version/schema/crypt/pack tests, key-time units |
| P0 | What is .mtf and what other undocumented extensions exist? | filename inventory | classify by signature/loaders; explicit unknown queue |
| P0 | Is the source UI parser truly equivalent across all 41 layouts? | 6,891 controls indexed; handler matches partly static | original-runtime layout/input behavior per ID |
| P0 | What exactly is the network on-wire header, packing, codec, auth and stage routing? | known classes, no validated packet spec | redacted original-client capture, packet definitions and byte fixtures |
| P0 | Which compiler flags/region branches are active? | multiple CALCDAMAGE paths | original executable build symbols, ini/global data; test all supported variants |
| P0 | Which calculations are server-authoritative and which predicted in client? | GLChar vs GLCharacter map | source call graph, test write/response paths |
| P0 | Does server session/reconnect survive Android suspend and IPv6 networks? | legacy Win32 transport | device tests; optional gateway feasibility |
| P0 | Are original asset/server/editor distributions legally reusable? | bundles in Git repo | license/provenance/redistribution review, third-party dependencies |
| P1 | Do coordinate systems/unit scale match every stage and format? | D3DX LH camera | golden map+char+camera/physics and tangent tests |
| P1 | Does skin animation preserve blended layers/keys and per-class actions? | DxSkinAniControl source | multi-frame original vs Godot animation tests |
| P1 | Are weather/VFX water/fog/alpha/sort and audio behavior equivalent? | draw order known | original+Godot frames and timeline tests |
| P1 | Do mobile quality profiles meet memory/fps/network data usage? | no benchmarks | actual Android/iOS devices/profilers |
| P1 | Do all original editor dialogs/menus/handlers have Studio feature records? | editor projects described, not menu completeness | parse RC/menu/control commands and source handlers; feature-ledger signoff |
| P1 | Can a Studio edit be written back to each legacy format? | format serializers exist | read-edit-write original editor tests; otherwise mark one-way-only |
| P1 | Can GM actions be exposed safely without direct DB/raw packets? | GMTool exists | command-by-command authority/RBAC/audit test |
| P1 | Does the unified web preview match actual Godot? | architecture proposal only | compare Three.js approximation/native rendered preview; label differences |
| P1 | Does compiled GDExtension load on each target ABI/engine revision? | upstream feature support | test binaries on target exports and compatible Godot version |
| P1 | Are there file casefold collisions, duplicate native IDs and missing referenced files? | static ref candidate index | graph resolver, collision reports and fixture |
| P2 | Can Linux/macOS/iOS clients ship with original protocol and verified content? | engine supports platforms | signing/toolchain, transport, package/UX test |
| P2 | Can optional bridge/gateway enable TLS/modern auth without desync? | idea only | explicit wire/security design, integration tests |

## Required additional audits *beyond* existing generated docs

1. Compiler-assisted C++ compilation database / preprocessor matrix for source references and true symbol binding, avoiding false candidate include edges.
2. Byte-level binary-format parser/writer schema extraction: bytes, types, endian, padding, pointers/version switches, checksums, encryption/compression and link IDs.
3. Per-file LFS hydration and original SHA-256; split original game content from distribution-only binaries and server configs.
4. Real old-vs-Godot map/animation/render/collision/GUI visual and behavioral golden runs.
5. Protocol call and opcode map from actual packet structures, handler switch cases, byte captures and original authority/DB invariants.
6. All tool menus, dialogs, resource IDs, commands, UI state and plugin dependencies; administration risk audit.
7. Cross-platform native export/ABI tests and device benchmarks; settings/driver alternatives.
8. Licensing, sensitive credentials, binaries, and shipping/anti-cheat replacement.

## Coverage ledger status values

UNREAD → SOURCE_LOCATED → STRUCTURE_PROPOSED → FORMAT_PROVEN → CONVERTED → SEMANTIC_TESTED → RUNTIME_TESTED → RELEASE_APPROVED; or BLOCKED with explicit cause. No promotion from docs alone. A 'map every location' index guarantees **coverage of filenames**, not completeness of semantics or test results.

Cross-check source documents: [COVERAGE](../codebase/COVERAGE.md), [generated coverage](../codebase/generated/COVERAGE.md), [parser issues](../codebase/generated/PARSER_ISSUES.md), [unresolved includes](../codebase/generated/INCLUDE_UNRESOLVED.md), [UI recovery](../codebase/content-reference/RECOVERY_ISSUES.md).
