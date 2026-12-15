# RanPort — executable RanClient migration code

This folder implements conservative offline import and measured discovery for the
original client, guided by docs/godotport. The original RanClient and RanSource
remain immutable. **This is not a complete MMO port or verified server client.**

## Current full-client audit

Start with the [measured conversion results and runbook](../docs/godotport/27_CORPUS_AND_OFFLINE_PREVIEW.md).
Use `python -m RanPort.Converters.corpus` for all supported families against a pointer
checkout with a verified LFS cache. The smaller `RanPort.cli convert` command below
is for staging the Godot pilot and UI registries.

## Requirements

- Python 3.12+, a full Git checkout and Git LFS if source assets are needed.
- A pinned Godot 4.7.2 standard build for the preview.
- For explicitly experimental conversions only: ImageMagick magick (DDS to
  PNG) or Assimp CLI (DirectX .x to GLB). These exporters need bone, animation,
  skinning, UV and material parity evaluation. They cannot be mass-certified
  just because their subprocess exits successfully.

## Run from repository root

    python -m unittest discover -s RanPort/tests -v
    python -m RanPort.cli scan --client-root RanClient --expected-files 55950 --out RanPort/output/scan.json
    python -m RanPort.cli ui --source "RanClient/RAN EP7/data/gui" --out RanGodot/generated/ui_registry.json --expected-controls 6891
    python -m RanPort.cli text --source "RanClient/RAN EP7/data/gui" --out RanGodot/generated/text_registry.json --expected-records 2353
    python -m RanPort.cli convert --client-root RanClient --out RanGodot/generated
    python -m RanPort.cli verify --out RanGodot/generated

For native X skeleton rest Frame hierarchy JSON, append --allow-rig-ir to convert.
This adds generated/rigs/*.rig.json and a separate rig record catalog with
source SHA256, without implying mesh/skin/animation conversion. Use the
independent x_skeleton --source-dir command to account for each original .x
and each unknown sidecar format.

To *experiment* on selected hydrated DDS and DirectX .x files, append
--allow-dds and/or --allow-x to the convert command. The safe default does not
use these converters. For a bounded iteration, add --max-conversions 25; the
remaining original paths still receive DEFERRED_BATCH records. No asset is
silently skipped; originals are not overwritten.

## Artifacts and evidence

- scan.json: one row per original worktree file (all 55,950 baseline RanClient).
- generated/ui_registry.json: original XML control layout, original IDs, 0.25
  texel atlas offset, NOR/ENC byte-decoded metadata and parse blockers.
- generated/text_registry.json: all five TEXT XML files; ordered SENTENSE and
  WORD values, language and original Index values, including any corrupt
  records and duplicate IDs.
- generated/assets: original byte copies of allowed hydrated PNG/JPEG/BMP/
  TGA/OGG/WAV files (and opt-in experimental DDS / .x transcodes).
- generated/asset_catalog.json: allowlisted scene resource paths and digests.
- generated/conversion_report.json: one row per encountered file including
  server-only/retired/unknown/LFS states. A state of STAGED_UNVERIFIED does NOT
  mean the file passed Godot import, visual equality or original game parity.
- RanPort/Protocol: bounded header-only implementation of actual 8-byte
  NET_MSG_GENERIC framing and synthetic tests. No authentication/key exchange,
  LZO or gameplay decoding.

## Blocking work

49,126 original tracked source/client files are recorded as Git LFS pointers
(~6.76 GB declared content) at the planning baseline; actual bytes may or may
not be available to the checkout. Decode/verify real asset bytes first.
Proprietary character, skin, equipment, animations, world, effects, quests,
skills and all item/economy rules need source-aligned readers, IR contracts,
fixture comparisons and Godot imports. ServerLogin/Agent/Field/Session and
authoritative SQL remain on the original server; do NOT expose them to a
browser or put backups/passwords in client packages.

See docs/godotport/20_IMPLEMENTATION_STATUS.md for checkpoint and blockers.

## Full original animation asset conversion (metadata and curves)

Use: python -m RanPort.cli convert --client-root RanClient --out RanGodot/generated --allow-animation-cfg --allow-animation-bin --allow-rig-ir

Then: python -m RanPort.cli verify --out RanGodot/generated

Every hydrated CFG/BIN gets versioned source-aligned typed JSON under generated/animation/cfg and generated/animation/bin, with hashes, original source paths and explicit parity_verified=false. Unsupported effects remain PARTIAL; unhydrated Git LFS objects remain POINTER_BLOCKED. No original source bytes are altered. This is NOT complete Godot AnimationPlayer or skinned runtime conversion.

## Original world and minimap metadata (not world geometry)

Run python -m RanPort.cli convert --client-root RanClient --out RanGodot/generated --allow-world-metadata --allow-animation-cfg --allow-animation-bin --allow-rig-ir

The world_metadata catalog contains exact source-derived WLD LAND.MAN header and MMP minimap coordinate records, preserving filename, source hash and explicit geometry blockers. WLD octree/object/terrain decode and MMP texture image parity remain pending. Generated JSON is verified through python -m RanPort.cli verify.
