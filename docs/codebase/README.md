# RAN EP7 VS2022 — codebase reference

This is the repository-specific engineering reference for the Juver EP7 snapshot imported in commit [e1ba48e](https://github.com/rbillyjames0221/RANJUVER2022/commit/e1ba48e55d97cf692338888fc7eaf463ac257d2e). The source tree hash is 0038b0e7b9381a767991bdd5c8160e18401e13df and client tree hash is 4256cd35ca57e7b2ede789fca43659d1d3847b14. This is not a description of another RAN fork.

## Read in this order

| Document | Scope |
|---|---|
| [Directory index](DIRECTORY_INDEX.md) | All 59,351 tracked source/client files in 158 directories, with purpose and child inventories |
| [Architecture and execution](ARCHITECTURE.md) | Executables, shared libraries, client and server frame paths |
| [Rendering and engine](RENDERING.md) | Device lifecycle, render order, asset and engine responsibilities |
| [Gameplay calculations](GAMEPLAY_CALCULATIONS.md) | Actual hit, damage, stats, XP, upgrading, timers and weather code |
| [Gameplay feature map](GAMEPLAY_SYSTEMS.md) | Character, inventory, NPC, quest, PvP, party, guild, pets, vehicles and related UI/data |
| [User interface](USER_INTERFACE.md) | UI layers, data flow, layout and gameplay panels |
| [Network and database](NETWORK_DATABASE.md) | Client/login/agent/field/session, message dispatch, persistence and deployment |
| [Content and formats](CONTENT_ASSETS.md) | Client paths, assets, format families and runtime loaders |
| [Build, editors, dependencies](BUILD_EDITORS.md) | Solution/projects, editors, resources and platform boundary |
| [Engine and UI mathematics](ENGINE_UI_MATH.md) | Camera, projection, frustum, animation, UI, inventory placement |
| [Versioned formats and loaders](DATA_FORMATS.md) | Level, skill, UI and gameplay serialization |
| [UI and SQL content reference](content-reference/README.md) | Actual layout records, coordinates, texture links, ID reverse index, localization and SQL declarations |
| [Coverage and verification](COVERAGE.md) | What is evidenced, automatically indexed, not yet resolved, and how to regenerate |

## Generated implementation reference

The generator in [tools/build_reference.py](tools/build_reference.py) reads the actual tracked files and produces a navigable static reference under `generated/`. It records source paths and line anchors, functions, types, declarations, include edges, symbol-reference candidates, exact arithmetic and conditional expressions (strings redacted), project membership, LFS metadata and named asset-reference candidates. The [GitHub Actions workflow](../../.github/workflows/codebase-reference.yml) generates and commits those pages on changes to its implementation. Consult the workflow status and generated coverage report rather than assuming it ran successfully.

## Evidence levels

- **Verified:** path/tree inventory or explicit source lines examined.
- **Static candidate:** inferred from syntax, symbol names, includes, project references or asset names. Not a resolved C++ call graph.
- **Unverified:** runtime, preprocessor configuration, database state, binary format decoding or semantic interpretation not established by inspection.

Keep the original source as the authority. No build, server, editor, asset, or gameplay code is changed by this documentation work.
