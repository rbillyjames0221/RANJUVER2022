# References: source-of-truth and external specification

## Repository-specific source and documentation (commit-pinned baseline)

Snapshot [e1ba48e](https://github.com/rbillyjames0221/RANJUVER2022/commit/e1ba48e55d97cf692338888fc7eaf463ac257d2e); subsequent documentation uses the same fixed RanSource/RanClient subtree SHA. Treat any later code edits as a new baseline until hashes verified.

| Reference | Coverage and limits |
|---|---|
| [docs/codebase/README](../codebase/README.md) | entry and evidence levels |
| [DIRECTORY_INDEX](../codebase/DIRECTORY_INDEX.md) | 59,351 tracked original files and 158 directory records |
| [inventory/RanSource](../codebase/inventory/RanSource/README.md) | all 33 original source roots / nested per-file inventory |
| [inventory/RanClient](../codebase/inventory/RanClient/README.md) | all client paths, LFS files and nested directories |
| [ARCHITECTURE](../codebase/ARCHITECTURE.md) | verified client/server stage frame and entry points |
| [RENDERING](../codebase/RENDERING.md) | legacy D3D9 pass order, managers, character, effects |
| [CONTENT_ASSETS](../codebase/CONTENT_ASSETS.md) | client directory file formats and path constants |
| [DATA_FORMATS](../codebase/DATA_FORMATS.md) | exact legacy level/skill/XML serialization evidence |
| [GAMEPLAY_SYSTEMS](../codebase/GAMEPLAY_SYSTEMS.md) | gameplay authority and client/UI/DB feature map |
| [GAMEPLAY_CALCULATIONS](../codebase/GAMEPLAY_CALCULATIONS.md) | exact formula branches and code anchors |
| [ENGINE_UI_MATH](../codebase/ENGINE_UI_MATH.md) | camera, animation, UV, fades, minimap, inventory |
| [USER_INTERFACE](../codebase/USER_INTERFACE.md) | client interface stack and panel families |
| [NETWORK_DATABASE](../codebase/NETWORK_DATABASE.md) | legacy protocol and SQL architecture |
| [BUILD_EDITORS](../codebase/BUILD_EDITORS.md) | Visual Studio tools and original editors |
| [COVERAGE](../codebase/COVERAGE.md) | what static indexing does not prove |
| [SOURCE_INDEX](../codebase/generated/SOURCE_INDEX.md) | per-C++-file source implementation and calculations |
| [BUILD_INDEX](../codebase/generated/BUILD_INDEX.md) | 33 project files, actual VS solution |
| [MODULE_EDGES](../codebase/generated/MODULE_EDGES.md) | static candidate dependencies, not resolved links |
| [ASSET_REFERENCES](../codebase/generated/ASSET_REFERENCES.md) | asset name/literal candidates |
| [LFS_INDEX](../codebase/generated/LFS_INDEX.md) | 49,126 pointers / 6.76 GB declared, **not hydrated** |
| [COVERAGE generated](../codebase/generated/COVERAGE.md) | parser/lookup statistics and limits |
| [UI reference](../codebase/content-reference/README.md) | 41 XML layouts, control and text mappings |
| [UI ID index](../codebase/content-reference/UI_CONTROL_INDEX.md) | source candidate join by ID |
| [SQL declarations](../codebase/content-reference/SQL_OBJECTS.md) | lexer-extracted SQL metadata, no database restore |

## Primary original implementation samples

- [GameClientWndD3d.cpp render](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L928-L1020)
- [DxGameStage.cpp draw order](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L402-L489)
- [DxViewPort.cpp projection convention](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxViewPort.cpp#L140-L164)
- [GLLevelFileSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLevelFileSaveLoad.cpp)
- [GLSkill.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkill.cpp)
- [GLInventory.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLInventory.cpp)
- [GLogixExPC.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp)
- [s_CFieldServerThread.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerThread.cpp)

## Upstream documentation (verify against pinned Godot version)

- [Godot stable: 3D import, GLB](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/available_formats.html) — glTF 2.0 recommended; doesn't automatically decode RAN formats.
- [Godot 4.5: GDExtension](https://docs.godotengine.org/en/4.5/tutorials/scripting/gdextension/what_is_gdextension.html) — native library load and binding.
- [Godot 4.5: Android plugins](https://docs.godotengine.org/en/4.5/tutorials/platform/android/android_plugin.html) — ABI/plugin export.
- [Godot 4.5: Web export](https://docs.godotengine.org/en/4.5/tutorials/export/exporting_for_web.html) — WASM, WebGL2, explicit extension compilation/support.
- [Godot stable: Web editor limitations](https://docs.godotengine.org/en/stable/tutorials/editor/using_the_web_editor.html) — distinct from Web export; do not rely on it as native full editor.
- [Godot stable: EditorInspectorPlugin](https://docs.godotengine.org/en/stable/classes/class_editorinspectorplugin.html) — custom resource property UIs.
- [Godot 4.5: command line/headless](https://docs.godotengine.org/en/4.5/tutorials/editor/command_line_tutorial.html) — headless import/export CI.
- [Godot stable: introduction to 3D](https://docs.godotengine.org/en/stable/tutorials/3d/introduction_to_3d.html) — right-handed coordinates, Y up.
- [Khronos glTF 2.0 specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) — mesh/skin/animation export semantics.
- [Assimp](https://github.com/assimp/assimp) — exploratory legacy mesh conversion only.
- [Blender](https://www.blender.org/) — visual source importer/exporter candidate.
- [FFmpeg](https://ffmpeg.org/documentation.html) — audio transcode candidate, verify licenses and format.
- [Git LFS](https://git-lfs.com/) — hydrated content handling.

**All external tool recommendations are candidates subject to version, licensing, actual source-format support and fixture verification.**
