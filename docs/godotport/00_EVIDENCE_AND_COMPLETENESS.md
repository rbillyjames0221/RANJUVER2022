# Evidence policy, baseline, and no-missing-file controls

## What is established / what is not

**E0: original source** = exact file path and commit line inspected. **E1: inventory** = Git tree proves path, blob and directory. **E2: static link** = include/name/enum/reference candidate, not validated C++ dispatch. **E3: format** = hydrated binary, byte offsets/versions, loader and writer independently compared. **E4: runtime parity** = game/client/editor test and recorded outputs. **E5: release parity** = automated build and on-device server-integration evidence. Mark each claim and each format with the highest earned level, reviewer, date, hash and fixture; do not promote automatically.

Existing index evidence: 3,181 source code files parsed, 31,536 syntactic functions, 205,331 candidate call sites, 899 parsed files with syntax issues, 1,579 unresolved includes and 1,086 ambiguous includes; all figures are static-index metrics, NOT confirmed runtime equivalence. Existing content-reference decoder indexes 6,891 UI controls (6,516 unique IDs); these are structural matches not proof of UI behavior. No client LFS hydration, DB restore or compiler/run was completed by the reference generation.

## Mandatory scope and exhaustive discovery

| Universe | Authoritative path | Baseline file count | Discovery |
|---|---|---:|---|
| All source and tools | RanSource/** | 3,401 | Git tracked tree and [source inventory](../codebase/inventory/RanSource/README.md) |
| All client, assets, binaries, deployment | RanClient/** | 55,950 | Git tracked tree and [client inventory](../codebase/inventory/RanClient/README.md) |
| Repo infrastructure | .github/**, docs/**, .gitattributes | Additional | Track separately; do not confuse with original game file totals |
| Original runtime configuration | RanClient/CFG, RanClient/RAN EP7/*.ini | Included in client | Server-only or config review |
| Game backups and SQL | RanClient/Database | Included in client | Private SQL audit; never package |

**Completeness is a machine-check, not a promise.** Use [tools/build_manifest.py](tools/build_manifest.py) to enumerate every tracked file in RanClient and RanSource via git ls-files -z, assign at least a preliminary category, and emit every path to a CSV plus explicit unknowns. The 59,351 total is an immutable snapshot check, not a permanent count; on code changes compare old and new trees and explain any delta. Do NOT truncate to the GitHub Contents API 1,000-file listing cap. Use Git tree APIs or local Git for every large directory.

**Do not regard a file as convertible because its filename ends in a known extension.** A .bin may be animation, serialized gameplay, encryption or patch metadata. A .x may be mesh, skin or skeleton; location and in-file signatures determine treatment. LFS pointer text is not the real asset. Source/client casefold collisions, malformed pathnames, missing targets, cyclic references, false sharing and duplicate IDs must be reported.

## Definition of 'mapped' versus 'converted'

1. **Enumerated:** path, Git blob sha, LFS OID/original bytes if applicable, original extension, parent directory, case-preserved path.
2. **Classified:** exact usage, reader(s), writer(s), pack/encryption flags, runtime owner, original ID/reference consumers.
3. **Specified:** header, endian, alignment, version branches, nested records, checksums, special flags, semantic units, failure/error handling.
4. **Converted:** deterministic output + manifest, source and output SHA-256, no unresolved mandatory refs, exact native IDs, dependency DAG.
5. **Validated:** semantic roundtrip, golden original-vs-Godot visualization, behavior (timing/animation/collision) and platform export tests.
6. **Release-approved:** assets complete for required content; per-target memory/performance budget and security review passed.

Retirement/exclusion is a first-class disposition: records must prove why omitted from the Godot client, and which server or tool retains it.

## Stop-the-line gates

- **Gate 0 (source control):** tree hashes, 59,351 entries, directory counts, complete LFS pointer manifest, no secrets in generated docs.
- **Gate 1 (format):** no UNKNOWN reader/writer for a format family required by a selected vertical-slice fixture; decode/encode errors visible.
- **Gate 2 (assets):** zero dangling resource refs, zero unintended case collisions or duplicate IDs, every mandatory texture/material/clip resolved.
- **Gate 3 (parity):** original binary → typed intermediate representation → Godot assets → semantic roundtrip against golden test vectors.
- **Gate 4 (network):** deterministic packet captures/fixtures across auth, lobby, character, map, inventory, combat, reconnect.
- **Gate 5 (studio):** each former editor and GM function has feature-level acceptance evidence; permissions and rollback verified.
- **Gate 6 (shipping):** Windows/Android first; Linux/macOS/iOS per actual device/toolchain verification.

## Required evidence artifact fields

source_path; source_tree_sha; git_blob_sha; lfs_oid and original_size; content_sha256; file_size; basename_casefold; format_signature; family; format_version; decoder_impl_path; encoder_impl_path; source_reference; reader; writer; original_native_id; dependency_ids; exported_target; exported_sha256; editor_owner; client_ship_boolean; server_ship_boolean; retirement_reason; adapter_version; fixture_id; test_result; platform_matrix; confidence; reviewer; blocker.

Do not assert 'fully converted' until **all** release-target client assets have disposition and all must-convert records pass. Unknown or unrecoverable assets remain tracked with a blocking issue rather than being dropped.
