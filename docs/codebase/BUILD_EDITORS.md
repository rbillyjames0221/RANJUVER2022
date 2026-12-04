# Visual Studio build, tools and editors

The root solution is RanSource/RanOnline.sln, Visual Studio 17.10. It names 31 C++ projects (see generated exact project table; there are 33 tracked vcxproj files including variants outside the solution). Each project owns source inclusion, toolsets, definitions, include/library directories, link dependencies and output settings. Do not assume duplicate/leftover project files are active.

## Project roles and authoring connections

| Tool | Data / engine families to trace |
|---|---|
| EditorItem | GLItem, GLItemMan, item subtype serialization and text |
| EditGenItem | GLItemGenerate, generation/drop data, GLQuestGenItem |
| EditorItemMix | GLItemMix, GLItemMixMan, recipes and runtime mixing |
| EditorSkill | GLSkill, GLSkillBasic/Apply/Special, skill effects and animation |
| EditorMobNpc | GLCrowData*, GLCrowSkill, NPC shop/exchange and monster data |
| EditorNpcAction | NpcTalk, NPC dialogue/action structures |
| EditorQuest | GLQuest*, GLQuestStep, quest rewards and quest manager |
| EditorActivity | GLActivity*, activity runtime and records |
| EditorLevel | GLLevelFile*, world, navigation, terrain, lighting, weather, spawn |
| EditorMapsList | GLMapList/GLMapNode, map metadata and transitions |
| EditorSkinChar | DxSkinChar*, skeleton and skin object definitions |
| EditorSkinPiece | DxSkinPiece*, materials, attachment and equipment |
| EditorTaxi | GLTaxiData/Station, travel data |
| EditorText | GLStringTable, description and localized text |
| GameViewer | View/preview of graphics/character assets |
| GameEmulator | Emulated game stage/logic; verify live vs emulated mode |
| GMTool | Administrative logic under GMTool/Logic and UI/resources |
| CryptionRCC, FileCrypt | Packaging/crypt utility boundaries and engine/helper serialization |
| BugTrap | Crash handling |

Project subfolders res, root res and .rc/.rc2 files provide Windows resource inputs. Tik is a dependency bundle: DirectX SDK, libraries, Lua, TBB, Ogg/Vorbis headers and other integrations. Lib_ZLib is the compression source. Do not run bundled executables or installers in a documentation analysis; check compatibility, licenses, architecture and SDK availability before a build.

## Build contract

Review all vcxproj configurations and platforms, project references and solution dependencies; distinguish generated object outputs from tracked library artifacts. Case differences that resolve on Windows may fail on Linux. Generated build pages include project membership, configurations, toolset, includes, library dirs, dependencies and defined macros with string literals redacted. No Visual Studio build or editor run was performed.
