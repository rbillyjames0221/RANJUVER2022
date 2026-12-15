# Accessory conversion and dependency audit

**December 15, 2026**

The [offline player build](28_PLAYER_AND_WORLD_PREVIEW.md) predates these
conversion tools. Its wardrobe offers two mixable outfits. The new readers
run during conversion and in RanStudio. They do not install extra gear in the
preview or grant items to a character.

## Client inventory

The retry checked source identities against the [previous report](27_CORPUS_AND_OFFLINE_PREVIEW.md)
and reprocessed 2,026 files. The other 53,924 records retain their previous
results and carry `prior_observation`. Source counts include paths with identical
content. The earlier full fetch verified 48,417 LFS paths and 46,301 distinct
objects. Hydrated bytes and generated assets stay outside the tracked source.

| Outcome | Previous | Updated |
|---|---:|---:|
| At least one output, including partial records | 49,889 | 51,898 |
| No registered decoder | 4,745 | 2,778 |
| Decoder or export failed | 588 | 546 |
| Excluded from the client conversion | 728 | 728 |
| All source paths | 55,950 | 55,950 |

The readers added 1,967 new outputs. Another 42 came from previously failed
files. These include 14 CPS files with padded names, six CPS files using the
observed 0117 layout and 22 animation files with unnamed matrix tracks.
Rendering those tracks still requires a verified binding. The remaining
failures comprise 514 X, 16 CPS, five EGP, five WLD0, two CHF, two DDS, one
MXF and one animation BIN. The largest unsupported groups include 882 QST,
339 PIS, 318 NTK, 212 LEV and 209 PIE paths.

## Accessory records

| Format | Files | What was recovered |
|---|---:|---|
| ABL | 1,005 | Host skeleton, mount bone, optional mask and ABF name. 983 have native transform layouts. The other 22 keep their shorter vector records unbound. |
| ABF | 476 | Accessory skeleton, active and empty slots, animation pairs and available dimensions. Ten files retain unread extensions. |
| APS | 486 | Mesh, material references and available slot, trace and effect metadata. 170 have a complete metadata layout, 304 retain opaque blocks, seven lack the 0116 trailer, three use the observed 0117 layout and two have a trailing extension. |

The source readers are in `RanSource/Lib_Engine/Meshs` and
`RanSource/Lib_Engine/DxEffect/Char`. The converter preserves signed scale
while also recording the absolute values the original loader applies. It
handles the original trace writer counting the weight arrays twice in its
declared length. The APS files contain 746 trace entries and 869 effect
records. Preserved effect property bytes still need class-specific readers
and visual checks. The 0117 layout remains unavailable to live character assembly.

## What RanStudio verifies

Of 1,005 links, 1,004 reference an exact, unique bone in their host skeleton.
The exception is `m_snowman.abl`, which requests `Bip01_HeadNub`.
The wider check found 985 chains with all requested paths and 20 with gaps.
Of the 1,005 chains, 771 include partially understood records. These categories
overlap. A found path does not verify the mesh container, skin deformation,
material appearance, animation compatibility or the in-game placement.

| Gap | Affected links |
|---|---:|
| Missing a_alphacar_stay.bin | 10 |
| Missing accessory definitions | 3 |
| Missing wing mesh | 2 |
| Missing snowman skeleton and mesh | 2 |
| Accessory has no active pieces | 2 |
| Piece and accessory use different skeletons | 1 |

Open `accessories.json` in [RanStudio](../../RanStudio/README.md) and choose
**Reference gaps** to see each path. **Needs review** also includes partial
links. Searches match both resolved and unresolved references.

## Reproduction

Use the `corpus.json` from [the prior retry](https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/49484233089).
Its SHA-256 is `f95713b0d4dd6427d2f6d86fbbd811056e5acf6746808633478e0291e240ccbc`.
Run in a pointer checkout with Git LFS, Python 3.12 and Pillow. The retry
fetches only source files matching the specified gaps. A second fetch adds
the four host skeletons and the five CPS files used by accessory slots.
Use a fresh output directory.

```sh
python -m unittest discover -s RanPort/tests
python -m RanPort.Converters.recheck --baseline ../previous/corpus.json \
  --out ../retry --fetch --retry-extension .abl --retry-extension .abf \
  --retry-extension .aps --retry-extension .bin --retry-extension .cps
base='RanClient/RAN EP7/data'
git lfs fetch --include="$base/skeleton/b_m.x,$base/skeleton/b_w.x,$base/skeleton/b_npc_mobiletruck.x,$base/skeleton/b_vehicle_dream50.x,$base/skinobject/w_captainmarvel_eg_mat.cps,$base/skinobject/m_demon_Face3.cps,$base/skinobject/w_demon_mouth.cps,$base/skinobject/w_demon_face1.cps,$base/skinobject/m_demon_face.cps" --exclude='' origin HEAD
python -m RanStudio.accessories --objects .git/lfs/objects --out ../retry/accessories.json
```

A retry only writes the newly tested output tree. References to prior outputs
in the merged inventory still belong to the historical build directory.
