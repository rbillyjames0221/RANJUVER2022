# Material-aware handling of native world UV data

The original `innerzone_01.wld0` has 35 nonfinite UV pairs on referenced
vertices: seven on an untextured material and 28 on `black.jpg`. Position and
color data are finite, and the native `FVF=0x142` vertex layout is confirmed by
`DxStaticMesh.cpp` and `NsOCTreeSaveLoad.cpp`. The decoder preserves these source
UV bits rather than changing the stride, omitting triangles or silently
accepting invalid glTF coordinates.

## Export rule

Canonical `(0, 0)` UV coordinates are allowed only when a coordinate change
cannot change sampling of the exported material:

- The material has no texture reference; or
- The hydrated original texture and its staged PNG decode to exactly the same
  RGBA pixels, and every pixel has the same RGBA value.

The second rule tests actual image content. No filename, color label, asserted
boolean or unrelated solid replacement PNG authorizes the repair. A difference
in alpha alone counts as a nonuniform image. Source and PNG SHA-256 must match
the recorded staging provenance before decoding. The proof handles the same
MTF payload and DDS premultiplication conventions as texture staging.

The UV change applies only to the exported arrays. Original decoded UV values
and the original input file remain unchanged. The report retains each invalid
pair's exact eight source bytes, uint32 bit patterns, mesh/material index,
vertex index, UV channel, whether an index references it, texture reference,
canonical value and reason. A per-material evidence record includes original
texture hash, staged PNG hash, decoded RGBA hash, dimensions and uniform color.

This proves neutrality for the exported base image. It does not establish
original shader/texture-effect behavior or native DDS mip-chain parity; the
existing PNG staging path uses the decoded base level. Positions, normals,
bounds, indices and collision data retain their existing strict validation.
Nonfinite UVs on any other textured material still fail export.

## API and build order

```python
from RanPort.Converters.world_geometry import inspect_wld0_materials

# Read source references before hydration; this does not permit export.
report = inspect_wld0_materials(raw_wld0)
```

`decode_wld0(raw)` remains strict for nonfinite textured UV data. An explicit
`decode_wld0(raw, defer_uv_validation=True)` can retain pending values while
dependencies are resolved. `to_glb(meshes, report, texture_records=records)`
enforces the evidence boundary on every export. `records` maps material indices
to `stage_texture` records containing the original source and staged PNG paths
and hashes.

`world_build.build` now hydrates/stages textures before calling `to_glb`.
It accepts an optional task-scoped `TextureResolver` and otherwise creates one
for its immutable staged source set, avoiding repeated full-directory scans.
It writes a `geometry_export_blocker` report and fails if a required proof is
missing or invalid.

## Navigation source and bounds

The native scene importer uses the original WLD navigation cells and saved
neighbor graph when available. It reflects Z, scales by 0.1, reverses each
triangle, welds identical vertices and verifies every converted edge against
the saved links. Successful imports report `state=IMPORTED_NATIVE`. The
separate WLD0 source collider is preserved exactly. A separately named
`NativeWalkSurface/CellFaces` collider uses precisely the validated native cell
triangles, with no expanded footprint or removed cells. This follows the
original movement-height contract: `GLCharacter.cpp` and `GLCrowClient.cpp`
take their positions from `Actor::Update`; `ResolveMotionOnMesh` projects the
position onto `NavigationCell::MapVectorHeightToCell`, which solves the saved
cell plane for Y. Static WLD0 triangles need not cover every native walk cell.
These cells do not establish parity with the original pathfinding algorithm,
server movement rules or actor controller.

When original navigation is absent, the importer can derive preview navigation
from collision. It keeps the 250,000 square-unit single-bake budget, then uses
bounded sparse tiles for larger worlds. Tiles share a quantized voxel grid,
include a source halo, retain local height detail, and merge through exact
shared polygon edges. Tests check real NavigationServer paths, source floor
hits, obstacles, head clearance, stacked floors and disconnected gaps. Invalid
or nonmanifold output stays blocked; an installer must reject it. A supplied
malformed native section never silently falls back to a derived bake.

## Verification

```sh
python3 -m unittest RanPort.tests.test_world_uv_evidence
```

Tests cover exact NaN/Infinity source bits, untextured repair, dependency-only
inspection, rejection without proof, a uniformly colored texture with an
arbitrary name, nonuniform textures named black, alpha-only differences,
forged/mismatched provenance, replacement PNGs, nonfinite positions, both UV
channels and the complete staging-before-export path. When Godot is installed,
an actual large-collision import verifies bounded tile processing, shared seam
connections and preservation of collision in the serialized scene. Original
navigation import and real path tests run in
`RanPort.tests.test_native_navigation` and `RanPort.tests.test_world_navigation`.
`validate_world_navigation.gd` also checks actual packed scenes using real
NavigationServer paths and a moving capsule. Its evidence distinguishes native
walk-surface support from WLD0 static floor coverage. Missing static coverage
is recorded rather than concealed by the native collider. Rays that fail
exactly on a saved float32 edge can use a reported 0.0001-unit inward retry,
only after verifying their distance to that saved edge; vertical tolerances
are unchanged. The tests never license expanding an unrecorded floor or
altering original collision.
