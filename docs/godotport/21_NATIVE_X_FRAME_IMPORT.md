# Implemented native DirectX .x rest-frame importer (P1-A, incomplete)

Code: RanPort/Converters/x_skeleton.py and RanGodot/scripts/legacy_x_skeleton.gd.
CI: .github/workflows/ran-godot-rig-pilot.yml.

This is a real source importer for **Frame** and **FrameTransformMatrix** from
uncompressed DirectX .x 0302/0303 **txt and bin**, in 32- or 64-bit precision.
Unlike a direct Assimp scene import, the output preserves ordered named
hierarchy, original D3DX rest matrices, parents and proposed Godot-local rest
transforms. Godot instantiates a Skeleton3D from the exported JSON. Binary
tokens are bounded and length checked; unsupported codecs/versions/fields
are explicitly blocked. Source bytes remain unchanged.

Usage from repo root (after hydrating exact source with Git LFS):

    python -m RanPort.Converters.x_skeleton --source "RanClient/RAN EP7/data/skeleton/b_3lvl_f.x" --out RanGodot/generated/rigs --expected-frames-min 2
    python -m RanPort.Converters.x_skeleton --source-dir "RanClient/RAN EP7/data/skeleton" --out RanGodot/generated/rigs

Batch produces rig_catalog.json for **every original directory file**, including
unknown sidecars and pointers. Non-.x sidecars are BLOCKED_NON_X_FORMAT, not
silently omitted. Individual hydrated .x files are FRAME_HIERARCHY_EXTRACTED_UNVERIFIED
or blocked with reason. This tool cannot certify 740 .x files from pointers.

Important: this is NOT skinned character conversion. Frame objects can be
non-bone transform nodes. Still required: mesh normals/tangents, SkinWeights,
inverse-bind binding across data/skin and data/skeleton, material/texture graph,
equipment attachments, actual data/animation cfg/bin version decoders, clip
timings, events, original unit scale/axis validation, and golden DX9 comparison.
Generated rigs are **preview-only** and cannot be approved as game content.

## Full pipeline integration

Use python -m RanPort.cli convert --client-root RanClient --out RanGodot/generated --allow-rig-ir --max-conversions 25. The conversion catalog has a separate rigs array (frame rest hierarchy only), with SHA256 integrity and per-file disposition. python -m RanPort.cli verify also checks the rig JSON records. Git LFS pointer rows are not converted.
