# Baseline, exhaustive mapping and evidence gates
## Immutable original snapshot (verified by existing repo inventory)
- `RanSource/**`: **3,401** tracked paths; source tree `0038b0e7b9381a767991bdd5c8160e18401e13df`.
- `RanClient/**`: **55,950** tracked paths; client tree `4256cd35ca57e7b2ede789fca43659d1d3847b14`.
- Combined original game universe: **59,351** paths (not counting `docs`/`.github`). Manifest contains all paths in 71 CSV shards, 0 preliminarily unclassified and 0 filename casefold collisions **as of that snapshot**. This is only E1 coverage.
- Source syntax extraction indexed 3,181 C++ source files / 31,536 syntactic functions; 899 parse-issue files, 1,579 unresolved and 1,086 ambiguous includes, **not verified compilation**. UI reference extraction indexed 6,891 controls / 6,516 distinct IDs, without validated handler parity.
- Original LFS pointer inventory is [../codebase/generated/LFS_INDEX.md](../codebase/generated/LFS_INDEX.md); pointer bytes MUST NOT be decoded as an asset. Original game data may exceed repository Git object size substantially.

## Completeness procedure
1. Freeze main SHA and `RanSource`/`RanClient` tree SHAs; run `python docs/godotport/tools/build_manifest.py` after cloning and `git lfs pull` on authorized fixtures; compare generated records to checked-in [manifest/README](../godotport/generated/manifest/README.md).
2. Maintain **one row per every original file**, even .exe, .dll, .bak, SQL, odd suffix, orphan texture and editor-only input. Link the existing 71 CSVs by `path`; do not copy the entire 59,351 rows into prose. Add platform fields to derivative ledgers, keeping old data immutable.
3. Per path record: exact_case_path, blob_sha, LFS_oid/size, true SHA256 hydrated bytes, format magic/version/endian/packing, source reader/writer file:line, dependency native IDs, usage/reference, platform disposition, converter version, output paths/hashes, test fixtures, license, blocker, reviewer, date.
4. Required disposition enums: `MOBILE_RUNTIME`, `MOBILE_OPTIONAL_STREAM`, `STUDIO_ONLY`, `SERVER_ONLY`, `LEGACY_RETIRED`, `UNKNOWN_BLOCKED`. Only `MOBILE_RUNTIME` and `MOBILE_OPTIONAL_STREAM` are delivered to devices. An empty/unreadable file is a blocker; do not auto-retire.
5. Measure: row count equals tracked original paths; no duplicate path; all required assets have hydrated bytes and no unresolved dependencies; all original UI IDs and tool commands have action ledgers; casefold and in-file reference collisions checked.
6. Re-run on every source/client change. Never present the 59,351 baseline as a current file count after asset additions without checking the new trees. Record before/after deltas.

## Mandatory delivery filters
**Ship to device only after classification**: converted world geometry, character meshes/equipment, animations, textures, effects, runtime client subset of GL data, UI schemas and atlases, sound and publicly readable gameplay constants, minimal launcher/runtime config. Stream high-resolution costumes/remote maps as optional packs.

**Do not ship**: `RanClient/CFG/[1..4].Server*.cfg`, `RanClient/Database` backups/SQL, DB credentials, server internal game data not needed for rendering, `Hackshield`, old Windows DLLs/EXEs, raw GM/ODBC implementations, unpacked encryption keys, authoring source-only previews, original source files. Keep evidence of exclusion.

## Hard proof gates
| Gate | Artifact | Pass |
|---|---|---|
| G0 tree | Git SHA, 71-shard CSV, LFS ledger | 59,351 baseline rows; no omission/duplicate; changes explained |
| G1 bytes | actual hydrated source fixture, checksum and parser schema | reject malformed/unknown version safely |
| G2 dependency | typed IR graph, transitive closure and casefold resolver | no dangling required IDs or missing textures/audio |
| G3 semantics | legacy → IR → new mobile output; optionally reverse writer | IDs, units, pointers, states, topology and animation preserved |
| G4 protocol | packet fixtures + original server trace | login, lobby, map, inventory, combat, reconnect agree |
| G5 editor | each original menu/resource ID/action → new editor/API | identical result or documented approved deviation |
| G6 device | Android/iOS golden frames, touch, frame time, memory, suspended reconnect | released profiles pass |
| G7 security | permission, dependency license, R2 manifest, penetration and rollback | no unreviewed native code/content/security exposure |

## Reader/writer evidence references
[Source directory inventories](../codebase/inventory/RanSource/README.md), [client directories](../codebase/inventory/RanClient/README.md), [CSV registry](../godotport/generated/manifest/README.md), [data format readers](../codebase/DATA_FORMATS.md), [source call candidates](../codebase/generated/SOURCE_INDEX.md), [asset references](../codebase/generated/ASSET_REFERENCES.md), [prior unknown queue](../godotport/17_GAPS_AND_PROOF_QUEUE.md).

Do not silently assume every .bin shares an encoding, every .x is a static mesh, or all files under `glogicserver` can safely be exposed. Original native format is authoritative.
