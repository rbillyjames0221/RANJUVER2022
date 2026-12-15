# Original world navigation and school walk surfaces

**December 16, 2026.** The integrated offline preview imports original school
navigation cells and their saved neighbor links. It preserves the original static
collision independently. These results establish asset and offline movement
coverage, not full original movement-controller or live-server parity.

## Original serializer and coordinate evidence

The decoder follows these repository sources:

- [NavigationSaveLoad.cpp](../../RanSource/Lib_Engine/NaviMesh/NavigationSaveLoad.cpp): vertex array, serialized cells, then three optional neighbor IDs per cell.
- [SerialFile.cpp](../../RanSource/Lib_Engine/Common/SerialFile.cpp): `GetfTell` subtracts the file header offset; `SetOffSet` adds it back.
- [line2d.h](../../RanSource/Lib_Engine/NaviMesh/line2d.h), [plane.h](../../RanSource/Lib_Engine/NaviMesh/plane.h), and [navigationcell.h](../../RanSource/Lib_Engine/NaviMesh/navigationcell.h): exact stored cell geometry and ABI field widths.
- [DxLandManSaveLoad.cpp](../../RanSource/Lib_Engine/DxOctree/DxLandManSaveLoad.cpp): navigation section presence and WLD version-dependent BYTECRYPT.

`SLAND_FILEMARK` offsets are relative to the body **after the 132-byte file
header**. A navigation cell serializes 188 bytes: native ID, three vertex indices,
three 28-byte `Line2D` records, a 28-byte plane, center, wall midpoints, and wall
distances. Link presence uses a four-byte Windows `BOOL`; the cached line-normal
flag uses one byte plus native padding. Uninitialized padding is not interpreted
as a field.

The Python reader bounds offsets, counts, section sizes, and every reference.
It validates finite geometry, source side endpoints, native IDs, original
centers, and the complete neighbor graph. The Godot importer independently
checks the bounded JSON and every converted geometric edge against the saved
links. Coordinate conversion is `(x, y, z) → (0.1x, 0.1y, −0.1z)` with reversed
triangle winding. Only identical vertices are welded. Proximity edge connections
are disabled; no missing neighbor is guessed or created.

## Six school scenes

| Native layout | Original WLD | Original navigation cells | Original static collision triangles |
|---|---|---:|---:|
| Sacred Gate, first floor | `innerzone_01.wld` | 4,205 | 50,243 |
| Mystic Peak, first floor | `innerzone_21.wld` | 4,155 | 53,493 |
| Phoenix, first floor | `innerzone_31.wld` | 4,009 | 52,403 |
| Sacred Gate exterior | `w_school_01.wld` | 4,272 | 634,055 |
| Mystic Peak exterior | `w_school_02.wld` | 9,350 | 347,481 |
| Phoenix exterior | `w_school_03.wld` | 12,452 | 543,799 |
| **Total** | **Six original worlds** | **38,443** | **1,681,474** |

Each graph has one connected component. The runtime keeps one navigation region
per loaded world and uses the original links. The six schools join the six
earlier offline field previews; they do not imply all 120 native map entries
have complete playable scenes.

## Why a separate native walk surface is required

The original client obtains movement height from navigation:

1. `GLCharacter` and `GLCrowClient` adopt `Actor::Position()` after its update.
2. [actor.cpp](../../RanSource/Lib_Engine/NaviMesh/actor.cpp) calls `ResolveMotionOnMesh`.
3. [navigationmesh.cpp](../../RanSource/Lib_Engine/NaviMesh/navigationmesh.cpp) resolves the cell and projects the resulting position.
4. `NavigationCell::MapVectorHeightToCell` solves Y from the saved cell plane.

Mystic Peak's supplied WLD0 has a small area near X −3.1..−3.9 m, Z
186.1..186.8 m with no static/render floor triangles, even though its original
navigation links cross that area. Expanding a ray tolerance or omitting the
cells would hide the difference. The importer instead creates a separately
labeled `NativeWalkSurface` from the exact saved navigation triangles. The
existing `SourceCollision` faces remain unchanged. The surface neither expands
the native walkable region nor removes any original cells.

The validation report distinguishes support by original static collision from
support by native walk cells. Mystic Peak's sampled test covers 274 native-floor
points, of which 270 have nearby static floor geometry. A 1.8 m test capsule also
crosses the specific missing-static-floor edge between original cells 4791 and
4864 while grounded. The remaining four static-floor misses stay in the report.
This is a source-backed adaptation for the Godot preview controller; it does not
claim the original controller's steering, wall handling, radius, timing, or
server movement checks have been ported.

## Complete supplied WLD audit

The selected-input audit reads all **74 original WLD files / 410,523,079 bytes**
from SHA-256/length-verified LFS objects, preserving the pointer checkout.
All 74 navigation sections are structurally decoded in audit mode, preserving
**365,917 native cells**, source bytes, and exact saved links. Sixty-eight
nonempty graphs pass strict runtime geometry and topology checks, containing
**331,400 native cells**. Two additional files, `log_in.wld` and `login.wld`,
explicitly have no navigation mesh; they are valid source results rather than
invented playable graphs. Four supplied worlds contain
vertical or reversed cells and require a separate source-content decision:

| Original world | Observed source condition |
|---|---|
| `Sea_Death.wld` | One reversed cell |
| `dg_02.wld` | Seven reversed cells |
| `ctf2018.wld` | 2,343 vertical cells and 14 reversed cells |
| `rwt2018.wld` | 40 vertical cells and seven reversed cells |

The original loader retains these records, while editor integrity checks flag
low or reversed normals. They must not be silently dropped or called degenerate
triangles: the inspected records have nonzero three-dimensional area. Strict
runtime import remains blocked for these worlds. Navigation extraction alone
does not establish world geometry, gates, dynamic objects, weather, or complete
map behavior.

`audit_navigation` and `--audit` retain even these orientation-blocked records
with exact per-cell diagnostics and a compressed copy of the consumed source
payload. Audit output always has `runtime_navigation_eligible = false` and a
distinct `NATIVE_WORLD_NAVIGATION_AUDIT_ONLY` status. The importer rejects it,
including otherwise-valid audit graphs. The summary distinguishes structural
decoding, explicit absence, strict source validation, and runtime orientation
blockers; it excludes the large raw payloads and detailed arrays.

## Reproduce and inspect

```sh
python -m unittest RanPort.tests.test_native_navigation RanPort.tests.test_world_navigation
python -m RanPort.Converters.world_navigation \
  --client-root 'RanClient/RAN EP7' --out /tmp/ran-native-navigation --fetch
python -m RanPort.Converters.world_navigation \
  --client-root 'RanClient/RAN EP7' --out /tmp/ran-navigation-audit --audit
python -m RanPort.Converters.campus_preview \
  --work /tmp/ran-school-worlds --fetch --exteriors
```

The strict complete-catalog command exits with a nonzero status if any source
graph is blocked and retains `navigation_catalog.json` with per-world reasons.
Single-file extraction is also available with `--source FILE --out FILE.json`.

`campus_preview` stages exact original WLD/WLD0 pairs and texture dependencies.
`world_build` accepts a decoded native navigation dictionary or a JSON path;
otherwise it checks for the original sibling WLD. Invalid supplied native
navigation blocks the build. A bounded collision-derived bake is available
only when native navigation is absent, and is labeled separately.

The real-source regression fixture contains the complete unmodified Sacred Gate
first-floor WLD with its original SHA-256. Tests exercise body-relative seeks,
both plaintext and 0x0200 BYTECRYPT framing, source graph identity, native ID
zero, invalid links, nonfinite geometry, truncation, and bounded counts. Godot
tests check saved-link paths, long routes, exact walk-surface coordinates,
unchanged static collision, and malformed topology rejection.

The integrated preview workflow validates all six actual packed campus scenes,
retains each navigation report, and separately tests movement with the rendered
player. See [integrated checkpoint](33_INTEGRATED_PORT_CHECKPOINT.md).

The completed local six-scene qualification covers 384 sampled saved-link paths
and 1,609 supported native-floor samples, plus grounded capsule movement in every
scene. It explicitly records Mystic Peak's four static-floor misses and two
Phoenix-interior samples that fall exactly on a saved float32 edge. For those
two edge samples, the validator first proves proximity to the original edge,
then records a 0.0001 m inward ray retry into that same cell. No geometry or
vertical tolerance changes. The original static collision face hashes match
before and after scene repacking, and no navigation synchronization warnings
occurred.
