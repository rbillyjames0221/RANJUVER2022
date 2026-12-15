# Original NPC and monster catalog and rendered samples

Verified on 16 December 2026. The complete supplied `crow.mnsf` database now
decodes into an offline catalog. Two characters referenced by the original
school levels also compile and render with their actual source meshes,
textures, skeletons and native animation. AI, combat, dialogue, vendor
transactions, regeneration and server authority remain separate unfinished
runtime work.

## Complete database coverage

The source is `RanClient/RAN EP7/data/glogic/crow.mnsf`, 1,636,847 bytes,
SHA-256 `3a33ff8014ccebab518c8e6f26cee4bcc97e942ae34fb89f314f25b80a52c03e`.
The original `CrowStrTable.txt` is 25,460 bytes,
SHA-256 `4113a7c4967a91006e43dcba98fd87b7e4fb9cb28e4c0b62cd6fb018080922f8`.
Git LFS cache objects are checked against the original pointer size and digest;
the original client working-tree pointers are not replaced.

| Decoded content | Measured count |
| --- | ---: |
| Crow records, consumed through exact database EOF | 1,050 |
| Monsters | 624 |
| NPCs | 402 |
| Pets | 14 |
| Summons | 10 |
| Names resolved from the original string table | 998 |
| Names absent from that table | 52 |
| Unique referenced CHF files | 465 |
| Enabled native attack records | 1,132 |
| Records with dialogue references | 277 |
| Records with legacy vendor sale lists | 86 |
| Records with newer shop references | 9 |
| Records with item-exchange references | 21 |

[`crow_data.py`](../../RanPort/Converters/crow_data.py) follows
[`GLCrowData.cpp`](../../RanSource/Lib_Client/G-Logic/GLCrowData.cpp) and the
`GLCrowDataBasic`, `GLCrowDataAction`, `GLCrowDataGen` and `GLCrowDataAttack`
serializers. It reads the GLCROW header, original CROW byte substitution, manager
version/count, each `SCROWDATA` record and its four typed chunks. The actual
corpus uses basic `0205`, action `0201`, generation `0200` and attack `0200`
throughout. Unsupported layouts, duplicate IDs/chunks, invalid counts, native
booleans, nonfinite floats, truncated fields and trailing bytes are rejected.

The Win32 basic struct is 148 bytes with `CHAR_SZNAME=33`; its padding and
reserved data are kept separate from interpreted fields. Each record has ten
source attack entries, including their enable flags, skill IDs and animation
metadata. Unused animation-frame array elements are retained as source data,
not treated as active attack events.

One important format detail is preserved: the generation chunk writes the C++
`sizeof(SCROWGEN)` value **76**, even though its serialized strings produce a
different payload length. The reader consumes the explicit SAVE fields and
reports both declared and actual sizes. The source merchant's generation
payload is 28 bytes; skipping 76 would desynchronize the remaining database.

[`crow_catalog.py`](../../RanPort/Converters/crow_catalog.py) emits
`RanGodot/generated/crow_catalog.json`. Entries retain native IDs, type, names,
stats, CHF reference, movement/action parameters, dialogue/vendor references,
drop references, all ten attack definitions and per-chunk/record hashes. Native
ID **0 is valid**. The corpus dispatcher registers `.mnsf` as game data.

## Cross-file evidence and content gaps

Reference lookup uses the roots configured by the supplied native loaders:
CHF files in `data/skinobject`, dialogue in `data/glogic/npctalk`, vendor tables
in `data/glogic`, and server drop tables in `data/glogicserver`. It finds 989
distinct kind/name references; **38 referenced item-drop files are absent**.
Reference existence is recorded separately from content decoding. All 465 CHF
references and the catalog's dialogue/vendor references resolve to supplied
paths, but they have not all been converted or implemented.

Joining the catalog to all 120 decoded original LEV files resolves **18,775 of
21,048 spawn schedules**. The remaining **2,273 schedules refer to 29 native
IDs absent from this crow database**. Those IDs and counts are reported in
`level_links.missing_native_ids`. No substitute NPCs or monsters are invented.
This is evidence of incomplete or mismatched supplied content, independent of
the decoder reaching exact EOF.

## Original rendered characters

[`crow_preview.py`](../../RanPort/Converters/crow_preview.py) selects entries
that have decoded level references and stages only their dependency closure.
It reuses `character_build.build` without changing its rendering path. The two
samples require **29 files / 1,882,572 bytes** and produce two self-contained
Godot scenes under `RanGodot/generated/crows/`.

| Catalog entry | Original composition and skeleton | Verified rendering |
| --- | --- | --- |
| Grocery Merchant, native ID 196616 (8/3) | `npc_mg.chf`, `npc_helper.cps`, `b_npc_helper.X` | 2,144 exported vertices, five textured surfaces, one native stay clip |
| Little Hooligan, native ID 0 (0/0) | `mob_ch_01.chf`, `mob_ch_01.cps`, `b_mob_chain.X` | 1,311 exported vertices, two textured surfaces, six native clips: attack, death, reaction, run, stay and walk |

The merchant hand texture appears at two shipped paths. Both original LFS
pointers identify SHA-256
`3a8340fdbf0c009a3c0af971b6264cf3153ac2ba8e89ccfbf70320e04bad301f`,
43,832 bytes. The existing texture resolver's identical-content mode selects
one after checking this equivalence and records both source paths. Different
contents with the same basename still fail as ambiguous.

`crow_previews.json` has `entries` containing `native_id`, `name`, `kind`,
`scene`, `skeleton`, `chf_scale`, `preview_unit_scale`, `stay_clip`,
`stay_loop_flag`, original CFG metadata and level-use references. Both source
CHF scales are 1.0; native-to-preview unit conversion is 0.1. Stay keys are
`a_npc_helper/whole_body` and `a_mob_chain_stay/whole_body`. The merchant's
original stay flag loops; the monster's does not. That flag is preserved.

Actual Mesa llvmpipe captures from `test_crow_render.gd` show the original
merchant and monster from front and back, plus the monster's original attack
at 0.70 seconds. Inspection confirmed aligned body parts, resolved clothing
and face textures, the original chain mesh, and coherent animated skinning.
These captures prove an offline render, not original-client visual parity.

## Source schedule preview contract

`crow_placements.json` is a concise companion for the two renderable IDs. Its
`maps` array retains native map ID, original LEV path/hash and source-ordered
schedule records with native crow ID, position, rotation, scale, random-position
flag, days, action list, name and original schedule index. Each map exports at
most 64 schedule anchors and explicitly records available/exported/omitted
counts. The current samples yield **195 anchors in six school maps**, with
**173 further anchors omitted by this preview cap**. Maps 0/4/7 each have one
merchant; maps 2/5/8 each export 64 monster anchors.

These are static source-layout samples. Runtime placement uses the original
position reflected into Godot, the native yaw `-rotation[0]`, and CHF scale.
The supplied `GLCrow::CreateMob` establishes direction from that first rotation
component; normal crow creation does not apply the schedule's other rotation
components or affine scale. Those values remain metadata. Random spawning,
day/time gates, movement actions, regeneration and network scale changes are
not simulated by this preview.

## Reproduction and validation

Build the original world catalog first so source level references are available.
Use a new temporary work directory and the normal Python, Assimp and Godot
dependencies:

```sh
python -m RanPort.Converters.crow_catalog --fetch
python -m RanPort.Converters.crow_preview --work /tmp/crow-preview --fetch
python -m unittest RanPort.tests.test_crow_data -v
godot --headless --path RanGodot --script res://scripts/test_crow_previews.gd
mkdir -p /tmp/crow-captures
xvfb-run -a godot --path RanGodot --rendering-method gl_compatibility \
  --audio-driver Dummy --script res://scripts/test_crow_render.gd -- /tmp/crow-captures
```

The fixture stores two actual encrypted source record slices and their exact
file offsets/hashes. Tests verify their source bytes and known decoded fields,
the unusual generation framing, invalid/duplicate/truncated data rejection,
the valid zero ID, native reference roots, and placement ordering/caps.

Measured results:

```text
7 focused Python tests passed
CROW_PREVIEW_PASS entries=2 vertices=3455 clips=7
CROW_RENDER_PASS captures=3
```

The numeric gate checks every exported surface for embedded source texture and
UVs, every skin weight/posed vertex for finiteness and normalization, original
joint mapping, standing-body bounds, and actual vertex motion in all seven
clips. This remains two rendered catalog samples. The other 1,048 catalog
entries, complete NPC interaction, all combat semantics, server validation and
original-runtime parity still require implementation and evidence.
