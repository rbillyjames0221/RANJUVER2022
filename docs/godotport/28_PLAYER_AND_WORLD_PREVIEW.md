# Human players and six offline fields

**December 15, 2026 · Godot 4.7.2 · debug preview 0.2.0**

The [build job](https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/49491185437)
uses [6d26dacc](https://github.com/rbillyjames0221/RANJUVER2022/commit/6d26dacc06c0893999c3ec4b90522e4829baaf89).
The preview runs locally without accounts. Keep the [full corpus audit](27_CORPUS_AND_OFFLINE_PREVIEW.md)
as a separate baseline. The audit covered 55,950 paths. Only the dependencies
listed in [preview_sources.txt](../../RanPort/Converters/preview_sources.txt)
are staged for this build recipe.

## Controls

| Input | Result |
|---|---|
| WASD, arrows, touch arrows | Move. R toggles walk and run. |
| Click the floor or projected navigation map | Follow a reachable route. The gold dot marks the local actor. |
| Right-drag, wheel, + or − buttons | Orbit, pitch or zoom. Touch-drag rotates the camera. |
| C or I | Select a player profile, rotate its animated preview, try on a top, bottom, shoes or a complete outfit. The field shows the same pieces. |
| M | Choose one of six fields or click a destination. Switching fields resets the offline spawn. |
| K | Preview an animation, then choose Assign slot and select a tray position. |
| 1 through 0 | Play the assigned animation. Right-click a slot to clear it, or use Clear a slot in K. Escape cancels assignment. Movement interrupts a pose. |
| Menu → Environment | Adjust time of day and fog locally. |
| O, F8, F9 | Settings, original layout inspector, optional source rig markers. |

## What runs

- The 17 selectable definitions comprise eight male and nine female profiles. Four
  distinct six-piece body assemblies share inputs. Each profile uses its CHF
  scale. The only missing numbered definition, `o_m8.chf`, requests a slot 10
  attachment named `boneMesh_man.cps`. No matching file was found in the repository.
- Every base body uses a face, hair, torso, legs, hands and feet. Each of the two
  school outfits replaces three slots. The wardrobe validates slots and skeletons
  before exposing any changes. Appearance changes exist only in the current session.
- Each selected native X container keeps its own inverse bind data. The numeric
  test checks skinned vertices against the head, ground and adjoining pieces.
  If Assimp drops excess weights, the converter can retry the original mesh
  with four influences and still requires the full skin audit.
- The player uses 14 different `_00_` clips across 118 profile and clip combinations.
  Male profiles have eight each and female profiles have six. The loader merges
  disjoint upper and whole-body tracks for full poses. It records missing terminal
  biped markers separately and rejects unknown joints. Nine WAV files play on CFG cues.
- A separate check recovered 366 matrix keys in 22 formerly rejected BIN files.
  Their source track names are empty. These channels stay unbound. The nonfinite
  key in `a_mob_par_acc.bin` still fails validation. This targeted result does
  not revise the archived full-corpus counts.

## Map verification

Each test loads the original textured WLD0 scene, lands on its collision body,
follows a short route, and returns to idle. The navigation mesh is derived from
triangle geometry with ledge filtering. Spawn points are chosen near the origin.

| Source | Textured surfaces | Collision triangles | Navigation polygons |
|---|---:|---:|---:|
| Lead01_waitingroom.wld0 | 11 | 10,264 | 311 |
| MarketPlace.wld0 | 74 | 20,406 | 2,868 |
| wedding_zone.wld0 | 19 | 5,465 | 236 |
| event_trick.wld0 | 11 | 2,424 | 432 |
| base_zone.wld0 | 36 | 12,022 | 2,641 |
| clubwar_inzone.wld0 | 29 | 14,926 | 777 |
| **Total** | **180** | **65,507** | **7,265** |

These routes do not establish full map connectivity. Original field entry,
terrain, portals, dynamic objects, NPCs, weather scheduling, water, map streaming
and server collision decisions still need independent tests. Lighting and fog are
adjustable preview settings.

## Interface coverage

The 36 XML sources contain 6,891 control records, including repeated IDs.
There are 2,770 records with texture references. Build 0.2.0 resolves 2,708
using 82 original sheets. The follow-up on main resolves one more record
using `textures/gui/cpk02.dds`. All four copies share the same SHA-256.
The other 4,121 records have no texture reference.

| Unresolved on main | Count | Evidence |
|---|---:|---|
| outgui_char.dds | 40 | No matching source sheet |
| chatlib.dds | 7 | No matching source sheet |
| vietnam_ui.dds | 4 | No matching source sheet |
| charinven05.dds | 3 | No matching source sheet |
| PARTYDISPLAY_SLOT_HP | 1 | Zero-size rectangle |
| PTOPMENU_WINDOW_BODY_RIGHT | 1 | Crop extends past the right edge |
| PETSTYLECARD_H_00 through H_04 | 5 | Crops extend two pixels below the declared sheet |

The profile gauges, menu icons, ten quick slots and inspector use original
atlas crops. The HUD layout, map projection, equipment viewer and shortcuts are
local Godot implementations. HUD values are sample data. The inventory view is
a cosmetic try-on tool. It cannot grant items. C++ handler coverage, complete
window behavior, accessibility, localization, touch and side-by-side visual
comparisons remain open. Artwork counts cannot measure UI feature parity.

## Protocol boundary

The [receive-only decoder](../../RanGodot/scripts/legacy_messages.gd) requires
an explicit regional profile, character capacity and character width. Fixtures
cover login feedback, character IDs, movement broadcasts, experience, money,
SP, LP, weather and field reset. Mixed batches reject malformed or unknown
messages as a unit. Account strings are skipped. Synthetic fixtures cannot
authorize gameplay or verify encryption, authentication, live session handoff,
or authoritative movement. Those require matched server/client configuration,
a disposable test account and approved integration fixtures. No production
credentials or database changes are needed for the offline tests.

## Reproduce

Start in a clean pointer checkout with Git LFS, Python 3.12, Pillow, Assimp
including its shared library, and the standard Godot 4.7.2 executable on PATH.
Use a fresh temporary work directory. The build copies inputs outside RanClient
and installs generated resources under the ignored RanGodot/generated directory.

```bash
python -m unittest discover -s RanPort/tests
python -m RanPort.cli convert --client-root RanClient --out RanGodot/generated --max-conversions 10
python -m RanPort.Converters.player_preview --fetch --work "$(mktemp -d)/players"
godot --headless --editor --path RanGodot --import --quit
for test in player_rig player_ui roster_coverage ui_smoke legacy_layouts compression legacy_messages; do
    godot --headless --path RanGodot --script "res://scripts/test_${test}.gd" || exit 1
done
for map in 0 1 2 3 4 5; do
    godot --headless --path RanGodot --script res://scripts/test_world.gd -- --require-avatar --map "$map" || exit 1
done
godot --path RanGodot
```

The [export workflow](../../.github/workflows/ran-godot-preview.yml) captures
frames using Mesa, starts the Linux binary, inspects the Windows executable
and verifies the Android debug package. Physical devices, Windows gameplay,
iOS, performance budgets and production signing remain unverified.
