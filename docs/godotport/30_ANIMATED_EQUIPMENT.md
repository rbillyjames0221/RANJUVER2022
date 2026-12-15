# Animated original equipment and body masks

Verified on 16 December 2026. This is an offline rendering increment. It does
not establish original-client visual parity, complete equipment coverage, or
server-authoritative item use.

## Delivered sample scope

The default accessory build follows six original ABL links through their ABF
rigs, APS meshes/materials and CFG/BIN animation clips. All six are displayed on
the original male/female characters with embedded source textures.

| Source links | Native slot and bone | Visible behavior |
| --- | --- | --- |
| `GS8y_red_m.abl`, `GS8y_red_w.abl` | Upper body, `Bip01_Spine2` | Animated black/red cloaks and the original red-shirt CPS replacement masks |
| `m_item_sweet_choco_wing.abl`, `w_item_sweet_choco_wing.abl` | Headgear, `Bip01_Spine2` | Animated chocolate wings with source translation, rotation and scale |
| `SGL0001_m.abl`, `SGL0001_w.abl` | Right hand, `gum`; peace bone `slot_rhand` | Textured animated weapons, hand/back placement, native attack and stay clips |

The dependency closure contains **44 files / 1,540,794 bytes**. It produces four
independent animated rigs, five unique CFG/BIN clips and two original CPS masks.
The six-profile runtime test visits 3,668 exported vertices, counting the shared
wing/weapon meshes once for each host. These are sample counts, not full-corpus
conversion totals.

[`accessory_preview.py`](../../RanPort/Converters/accessory_preview.py) fetches
only the selected closure into the Git LFS cache, verifies object hashes and
lengths, and stages copies into a new work directory. Original client pointers
and source bytes remain unchanged. The work directory records `sources.json`
with every dependency path/hash, and `accessory-build-report.json` with the
decoder, material and animation evidence. Runtime output is
`RanGodot/generated/accessories.json` and self-contained scenes under
`RanGodot/generated/accessories/`.

## Source-backed rendering changes

The cloak X meshes exposed a vertex-declaration gap. Their `DeclData` stores
FLOAT3 normals, FLOAT4 colors and FLOAT2 texture coordinates; the previous
two-element expansion omitted this layout. The new
[`vertex_declarations.py`](../../RanPort/Converters/vertex_declarations.py)
copies the original float data and polygon indices into standard X mesh blocks
before Assimp import. It checks counts, duplicate semantics and finite values.
Unsupported declarations remain unconverted. No UVs or geometry are invented.

The red-shirt masks also exposed a binding error. Their X files omit skeleton
frames, so intermediary import frames are synthesized from inverse SkinWeights
matrices. Retargeting those artificial frames to the human rig erased the
original mesh-to-bone offset and displaced the torso. The mask builder now reads
the original per-mesh SkinWeights matrices using
[`native_skin_offsets.py`](../../RanPort/Converters/native_skin_offsets.py),
checks that the GLTF importer preserved each matrix, and retains those exact
offsets when binding named joints to the host. Actual front/back captures were
used to find and verify this correction.

[`accessory_rig.gd`](../../RanGodot/scripts/accessory_rig.gd) follows the host's
animated bone, applies the reflected D3DX scale/yaw-pitch-roll/translation and
ABF scale, advances the accessory's independent native animation, replaces the
declared body slot with its CPS mask, and restores the selected underlying
clothes on removal. Right-hand replacement also removes the left-hand accessory
as the native implementation does. Original effect/event records never apply
gameplay damage or grant items.

## Explicit 0102 cloak compatibility

The supplied
[`DxAttBoneLinkSaveLoad.cpp`](../../RanSource/Lib_Engine/Meshs/DxAttBoneLinkSaveLoad.cpp)
`LOAD_Ver_0102` reads and discards an old matrix trailer. The masked cloak assets
have an identity local affine and marker `1`; their trailer contains an
inverse-host bind reference. Using only the current C++ affine places these
authored model-space cloaks sideways across the character.

The port has a **compatibility path**, clearly reported as
`LEGACY_BIND_REFERENCE_COMPATIBILITY_UNVERIFIED`. It uses the unchanged source
matrix only for a `0102` link with marker `1`, after checking the named original
host bone. Matrix-product rotation/scale error must be at most `0.0001` per
element; translation error must be at most `0.25` native units, or 2.5 cm at the
current preview scale. Larger mismatches are rejected. The runtime repeats the
host-rest guard before equipping.

Measured male error is approximately `1.20e-6` for rotation/scale and `0.01058`
native units for translation. Female error is approximately `2.22e-6` and
`0.21039` native units. The female assets and supplied host skeleton therefore
have a small bind-reference discrepancy. The catalog preserves the source
matrix, measured errors and tolerance; it does not synthesize an alignment
offset or claim parity with the supplied C++ loader. A matching original
runtime/editor capture is still needed to settle that version difference.

## Runtime integration

The controller API is `setup(host, original_skeleton_name)`, `equip(entry)`,
`unequip(slot)`, `entries()`, `clear()`, `advance(delta)`,
`set_attack_mode(bool)` and `select_animation(main_type, sub_type)`. ABF animation
IDs are `0` stay, `1` attack and `2` free. Advance the host clip before advancing
the controller. `last_error` explains a rejected fit without removing the
currently displayed equipment.

`refresh_base_visibility(changed_slots)` records clothing changes beneath an
active mask. `base_style(slot)` returns that underlying selection independently
of rendering visibility. The field and wardrobe use matching source host rigs;
the wardrobe owns an independent controller and advances it after its own host
AnimationPlayer. Character switching replaces the old avatar/controller.

## Verification and reproduction

With the normal Python dependencies, Assimp and Godot 4.7.2 available:

```sh
python -m RanPort.Converters.player_preview --work /tmp/players --fetch
python -m RanPort.Converters.accessory_preview --work /tmp/accessories --fetch
godot --headless --editor --path RanGodot --import --quit
godot --headless --path RanGodot --script res://scripts/test_accessory_rig.gd
godot --headless --path RanGodot --script res://scripts/test_accessory_integration.gd
mkdir -p /tmp/equipment-frames
LIBGL_ALWAYS_SOFTWARE=1 xvfb-run -a godot --path RanGodot --audio-driver Dummy \
  --script res://scripts/test_accessory_render.gd -- /tmp/equipment-frames
```

Use new work/output directories for a rebuild. The default output directory
must not already exist. The preview workflow also builds the UI/game catalogs
needed for full field/UI checks.

Verified markers:

- `ACCESSORY_RIG_PASS entries=6 vertices=3668 animated=6 masks=2 weapons=2`:
  independent affine evaluation, actual textured/skinned geometry, bone
  following, body-mask posed bounds, cape world bounds and root anchoring,
  incompatible-host/reference rejection, clothing restoration and attack/stay.
- `ACCESSORY_INTEGRATION_PASS profiles=2 links=6 checks=36`: both host types,
  all three accessories together, field/wardrobe clothing synchronization,
  host action to native accessory attack, repeated clone replacement, unequip
  and character switching. Weak references
  confirm old and closed models/controllers are freed.
- `ACCESSORY_RENDER_PASS captures=7`: actual Mesa-rendered male/female front
  and back images for cloaks, wings and weapons, plus sheathed weapons. The
  corrected red-shirt torsos, back-mounted cloaks, wings and weapon placement
  were visually inspected.

Eleven focused Python tests cover the declaration decoder, original mask
offsets, versioned slots and legacy-reference rejection. A local Linux resource
pack exported successfully without executable templates. Running the complete
accessory numeric test against that PCK from an empty working directory passed;
`accessories.json`, `items.json`, `skills.json`, `roster.json` and
`world_catalog.json` were present. Test scripts were excluded from the pack.
This validates resource packaging, not Linux/Windows/Android release readiness.

## Remaining limits

Only these six profiles have this rendering evidence. Unverified short ABL
layouts, APS 0117, ABF per-bone scale records, unsupported vertex declarations
and mismatched references fail closed. The SGL0001 APS still has two opaque
effect records and two traces; its weapon geometry/animation renders, while
those effects are reported as unimplemented. Source shader behavior, native
blending and event parity, all equipment combinations, original-runtime visual
comparison and target-device performance remain separate work. Item ownership,
requirements and server-authoritative equip/combat remain outside this offline
controller.
