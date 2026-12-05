# RANJUVER2022 — Full RanClient asset conversion (asset-only execution)

**Branch:** godot/full-client-assets  
**Boundary:** asset conversion + import tools + tests only. No login, gameplay, networking, UI runtime, editor/GM tool or server code changes.  
**Status:** IMPLEMENTATION IN PROGRESS. The complete file-disposition ledger is verified; real full asset/visual parity is NOT complete or releasable.

## Measured full-corpus evidence (December 5, 2026)

Actual GitHub Actions: https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/47470753810

- **55,950** original RanClient tracked paths audited; zero casefold collisions and zero silently missing inventory rows. The additional 3,401 RanSource files are a separate source-code universe, not game client art.
- 48,417 client paths are Git LFS pointers in an unhydrated checkout; 48,414 selected for **352** bounded hydration batches (64 MiB and 150 files per batch, **6,359,787,997 bytes** planned). The remaining 3 objects individually exceed 64 MiB and remain BLOCKED_SINGLE_OBJECT_EXCEEDS_BATCH_LIMIT; raise the limit with capacity checks.
- 6,805 client files contain working-tree bytes, and 728 are provisionally excluded non-player data/runtime. Presence is not asset conversion.
- All **6,734** original animation CFG files emitted hash-linked structured JSON: **3,490** completely structurally decoded known metadata, **912** partial due to unknown variable effects, **2,332** partial due to trailing native version-specific bytes. No skeleton playback parity is claimed.
- The pipeline produced a complete conversion_report.json and asset_catalog.json, verified generated artifact SHA256 and source provenance, and passed automated Python tests. Original client files were not altered.

## Real original asset byte-level proof

| Original content | Verified original byte count | Source-derived output | Still unverified |
|---|---:|---|---|
| 101_5f_enemy_boss_attack.bin | 78,491 | 80 bone tracks; 2,080 keys | Godot animation playback/skin binding |
| 101_5f_enemy_boss_wait.bin | 1,072,091 | 80 tracks; 29,680 keys | Godot animation playback/skin binding |
| 101_5f_enemy_boss_attack3.bin | 354,971 | 80 tracks; 9,760 keys | Godot animation playback/skin binding |
| 2010_228.mmp | 126 | original minimap texture, axes, rect and UV metadata | texture resolution in world |
| MarketPlace.mmp | 125 | original minimap texture, axes, rect and UV metadata | texture resolution in world |
| Lead01_waitingroom.wld | 65,476 | LAND.MAN v0x0114 map ID/name and section marks | octree, terrain, nav/collision, objects |

All six files were downloaded via scoped Git LFS and checked against their original SHA256 OIDs. Animation decoding: https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/47470137711 . Map decoding: https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/47470795640 .

The original animation timebase is **4,800 key units per second** from RanSource/Lib_Engine/Meshs/DxAniKeys.h. The existing earlier skeleton test also imported 29 original Frame rest transforms into Godot; it does not prove skinned mesh, inverse-bind or clip behavior.

## Implemented asset-only source files

| File | Responsibility |
|---|---|
| RanPort/Converters/bytecrypt.py | All 43 original C++ BYTECRYPT asset substitution modes, independently invertible |
| RanPort/Converters/animation_cfg.py | Versioned RAN SANIMCONINFO metadata, sound, strikes and explicit blocked VFX/opaque fields |
| RanPort/Converters/animation_bin.py | Original AnimContainer bone tracks/keys, source timing, packed quaternion and transforms to typed IR |
| RanPort/Converters/world_metadata.py | Original text MMP coordinate/atlas data; WLD v0x0108–0x0119/0x0200 header/section provenance |
| RanPort/Converters/full_asset_batches.py | 55,950-file deterministic Git LFS plan, bounded download, byte/size/OID validation |
| RanPort/Converters/pipeline.py | Integrated source→JSON IR/staging with exhaustive input statuses, batch isolation and SHA256 checks |
| RanPort/cli.py | --allow-animation-cfg, --allow-animation-bin, --allow-world-metadata, LFS batch selection |
| .github/workflows/ran-full-assets.yml | Full-corpus audit, real hashed BIN examples, all CFG metadata exports, artifact publishing |
| .github/workflows/ran-map-samples.yml | Real hashed MMP/WLD fixture import |
| RanPort/tests/* | Source-aligned regressions and corrupt-pointer/URI/path safety tests |

This work does not change RanClient, RanSource or any authoritative server. No database backups, Hackshield binaries or server configuration files are packaged into Godot client assets.

## Reproduce conversion from a complete source checkout

Python 3.12+, Git LFS and an original full checkout are required.

1. Test source-aware decoders:

    python -m unittest discover -s RanPort/tests -v

2. Create deterministic batches for all original player LFS assets:

    python -m RanPort.Converters.full_asset_batches --client-root RanClient --out RanPort/output/lfs-batches.json --max-batch-bytes 67108864 --max-batch-files 150

3. Hydrate and SHA256-verify a bounded batch, never the complete 6+ GiB data set blindly:

    python -m RanPort.Converters.full_asset_batches --client-root RanClient --from-plan RanPort/output/lfs-batches.json --batch-index 0 --hydrate-batch

4. Convert selected hydrated assets; all other original file paths remain explicitly DEFERRED rather than disappearing:

    python -m RanPort.cli convert --client-root RanClient --out RanGodot/generated --lfs-batch-plan RanPort/output/lfs-batches.json --lfs-batch-index 0 --allow-animation-cfg --allow-animation-bin --allow-world-metadata --allow-rig-ir --allow-dds --allow-x

    python -m RanPort.cli verify --out RanGodot/generated

ImageMagick DDS and Assimp X export are experimental; they require their executables and original-runtime parity checks. For a full original metadata-only pass without batch selection, run the same convert command without the two --lfs-batch arguments. Use separate output directories per concurrent batch; never overwrite or silently merge unrelated catalogs.

## Blocking requirements before FULL RAN client art parity

- Hydrate and validate all 48k+ original client LFS objects in bounded, auditable sets; increase limits for the three oversized originals.
- Decode proprietary skinobject (.cps, .chf, .abl, .aps, .abf, .vps, .vcf), equipment/piece, .mtf/material maps and all .x skin/mesh/weights/inverse binds. Validate original IDs and bone attachments, not mere GLB container validity.
- Turn 6,228+ binary animation assets into fully bound Godot Skeleton3D, AnimationPlayer/AnimationTree clips with original timing and blend/events; 3 sample BINs decode keys but have NO verified playback/skin binding.
- Decode 74 WLD worlds, WLD0 sidecars, LEV levels, 150 MMPs, actual terrain, octrees, nav/collision and linked world objects; current WLD importer stops at header/section marks.
- Decode all 3,247 EGP VFX and character effects, textures (15,481 DDS), shaders/material and all sound links; compare original rendering and dependency graphs.
- Address the 912 partial CFG variable effect records and 2,332 partial CFG trailing/version records. Current parser intentionally preserves blockers.
- Record E3 binary semantic roundtrip; E4 original-vs-Godot visual, bone, collision, VFX and timing fixtures; E5 platform memory/performance, build and import results. Only then approve a Godot content release.

**Safety:** This status is an evidence-based, not an estimated, completion claim. A 55,950-row ledger or successful one-family metadata export is NOT 100% successfully converted Godot assets. Unverified assets remain BLOCKED.

## Phase 2 continuation

See [Phase 2 original skin and animation validation](25_ORIGINAL_SKIN_ANIMATION_VALIDATION.md) for later verified original-asset and native Godot playback evidence. The earlier counts and release limitations above remain the initial baseline, not a claim of complete conversion.
