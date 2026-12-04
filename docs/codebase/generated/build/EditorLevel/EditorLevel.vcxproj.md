# RanSource/EditorLevel/EditorLevel.vcxproj

Source: [RanSource/EditorLevel/EditorLevel.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevel.vcxproj)


## Build settings by configuration


### PropertyGroup `(all)`
- `WindowsTargetPlatformVersion`: `10.0`

### PropertyGroup `"<string>"=="<string>"`
- `ConfigurationType`: `Application`
- `PlatformToolset`: `v143`
- `CharacterSet`: `MultiByte`
- `UseOfMfc`: `Dynamic`

### PropertyGroup `"<string>"=="<string>"`
- `ConfigurationType`: `Application`
- `PlatformToolset`: `v143`
- `WholeProgramOptimization`: `false`
- `CharacterSet`: `MultiByte`
- `UseOfMfc`: `Dynamic`

### PropertyGroup `"<string>"=="<string>"`
- `OutDir`: `..\_Bin\Data`
- `IntDir`: `$(SolutionDir)_Build\$(Configuration)\$(ProjectName)\`
- `TargetName`: `Editor_Level`

### PropertyGroup `"<string>"=="<string>"`
- `OutDir`: `..\_Bin\Data`
- `IntDir`: `$(SolutionDir)_Build\$(Configuration)\$(ProjectName)\`
- `TargetName`: `EditorLevelD`

### ItemDefinitionGroup `"<string>"=="<string>"`
- `PrecompiledHeader`: `Use`
- `PreprocessorDefinitions`: `WIN32;_WINDOWS;NDEBUG;%(PreprocessorDefinitions)`
- `PrecompiledHeaderFile`: `stdafx.h`
- `AdditionalIncludeDirectories`: `./;./res;../Lib_Engine;../Lib_Engine/Common;../Lib_Engine/DxCommon;../Lib_Engine/DxCommon9;../Lib_Engine/DxEffect;../Lib_Engine/DxEffect/Char;../Lib_Engine/DxEffect/EffAni;../Lib_Engine/DxEffect/EffKeep;../Lib_Engine/DxEffect/EffProj;../Lib_Engine/DxEffect/Single;../Lib_Engine/DxFrame;../Lib_Engine/DxOctree;../Lib_Engine/Meshs;../Lib_Engine/DxSound;../Lib_Engine/G-Logic;../Lib_Engine/GUInterface;../Lib_Engine/Utils;../Lib_Helper;../Lib_Network;../Lib_Client;../Lib_Client/G-Logic;../Lib_Client/NpcTalk;../Lib_ClientUI/Interface;../Tik/DXInclude;../Tik/DXLib;../Tik/Include;../Tik/Library;../Tik/TbbLib`
- `SubSystem`: `Windows`
- `AdditionalLibraryDirectories`: `../Tik/DXInclude;../Tik/DXLib;../Tik/Include;../Tik/Library;../Tik/TbbLib;%(AdditionalLibraryDirectories)`
- `AdditionalDependencies`: `dsound.lib;dinput8.lib;dxerr9.lib;d3dx9.lib;d3d9.lib;d3dxof.lib;dxguid.lib;imm32.lib;libogg.lib;libvorbis_static.lib;libvorbisfile_static.lib;legacy_stdio_definitions.lib;%(AdditionalDependencies)`
- `PreprocessorDefinitions`: `NDEBUG;%(PreprocessorDefinitions)`
- `PreprocessorDefinitions`: `NDEBUG;%(PreprocessorDefinitions)`
- `AdditionalIncludeDirectories`: `$(IntDir);%(AdditionalIncludeDirectories)`

### ItemDefinitionGroup `"<string>"=="<string>"`
- `PrecompiledHeader`: `Use`
- `PreprocessorDefinitions`: `WIN32;_WINDOWS;_DEBUG;%(PreprocessorDefinitions)`
- `PrecompiledHeaderFile`: `stdafx.h`
- `AdditionalIncludeDirectories`: `./;./Resources;./Sources;../[Lib]__Engine/Sources;../[Lib]__Engine/Sources/Common;../[Lib]__Engine/Sources/DxCommon;../[Lib]__Engine/Sources/DxCommon9;../[Lib]__Engine/Sources/DxEffect;../[Lib]__Engine/Sources/DxLand;../[Lib]__Engine/Sources/DxMeshs;../[Lib]__Engine/Sources/DxTools;../[Lib]__Engine/Sources/NaviMesh;../[Lib]__Engine/Sources/G-Logic;../[Lib]__EngineSound/Sources;../[Lib]__EngineSound/Sources/DxSound;../[Lib]__EngineSound/Sources/ogg;../[Lib]__EngineSound/Sources/vorbis;../[Lib]__EngineUI/Sources;../[Lib]__MfcEx/Sources;../[Lib]__MfcEx/Sources/ExLibs;../[Lib]__NetClient/Sources;../[Lib]__RanClient/Sources;../[Lib]__RanClient/Sources/DbAction;../[Lib]__RanClient/Sources/G-Logic;../[Lib]__RanClient/Sources/G-Logic/Client;../[Lib]__RanClient/Sources/G-Logic/Data;../[Lib]__RanClient/Sources/G-Logic/GLMsg;../[Lib]__RanClient/Sources/G-Logic/Npc;../[Lib]__RanClient/Sources/G-Logic/Quest;../[Lib]__RanClient/Sources/G-Logic/Server;../[Lib]__RanClientUI/Sources;../[Lib]__RanClientUI/Sources/ControlExUI;../[Lib]__RanClientUI/Sources/InnerUI;../[Lib]__RanClientUI/Sources/LoaderUI;../[Lib]__RanClientUI/Sources/OuterUI;../[Lib]__RanClientUI/Sources/TextUI;../Dependency/common;../Dependency/directx;../Dependency/lzo;../Dependency/NetGlobal;../Dependency/tbblib/Include`
- `SubSystem`: `Windows`
- `AdditionalLibraryDirectories`: `../Dependency/commonlib;../Dependency/directx/x86;../Dependency/lzo;../Dependency/tbblib/lib;%(AdditionalLibraryDirectories)`
- `AdditionalDependencies`: `dsound.lib;dinput8.lib;dxerr9.lib;d3dx9.lib;d3d9.lib;d3dxof.lib;dxguid.lib;imm32.lib;libogg.lib;libvorbis_static.lib;libvorbisfile_static.lib;legacy_stdio_definitions.lib;%(AdditionalDependencies)`
- `PreprocessorDefinitions`: `_DEBUG;%(PreprocessorDefinitions)`
- `PreprocessorDefinitions`: `_DEBUG;%(PreprocessorDefinitions)`
- `AdditionalIncludeDirectories`: `$(IntDir);%(AdditionalIncludeDirectories)`

### ItemGroup `(all)`
- `PrecompiledHeader`: `Create`
- `PrecompiledHeader`: `Create`


## Project membership and references


- `ProjectConfiguration` `Debug\|Win32`

- `ProjectConfiguration` `Release\|Win32`

- `ClInclude` `DlgCrowReplace.h` → [RanSource/EditorLevel/DlgCrowReplace.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h)

- `ClInclude` `DlgFindCrow.h` → [RanSource/EditorLevel/DlgFindCrow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindCrow.h)

- `ClInclude` `DlgFindItem.h` → [RanSource/EditorLevel/DlgFindItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindItem.h)

- `ClInclude` `DlgFindMap.h` → [RanSource/EditorLevel/DlgFindMap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.h)

- `ClInclude` `DlgFindQuest.h` → [RanSource/EditorLevel/DlgFindQuest.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindQuest.h)

- `ClInclude` `DlgFindSkill.h` → [RanSource/EditorLevel/DlgFindSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h)

- `ClInclude` `DlgInsertLeader.h` → [RanSource/EditorLevel/DlgInsertLeader.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.h)

- `ClInclude` `DlgInsertMember.h` → [RanSource/EditorLevel/DlgInsertMember.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.h)

- `ClInclude` `EditorBar.h` → [RanSource/EditorLevel/EditorBar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorBar.h)

- `ClInclude` `EditorLevel.h` → [RanSource/EditorLevel/EditorLevel.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevel.h)

- `ClInclude` `EditorLevelDoc.h` → [RanSource/EditorLevel/EditorLevelDoc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelDoc.h)

- `ClInclude` `EditorLevelView.h` → [RanSource/EditorLevel/EditorLevelView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.h)

- `ClInclude` `GenerateName.h` → [RanSource/EditorLevel/GenerateName.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/GenerateName.h)

- `ClInclude` `MainFrm.h` → [RanSource/EditorLevel/MainFrm.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.h)

- `ClInclude` `PageBasic.h` → [RanSource/EditorLevel/PageBasic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageBasic.h)

- `ClInclude` `PageCondition.h` → [RanSource/EditorLevel/PageCondition.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.h)

- `ClInclude` `PageCrow.h` → [RanSource/EditorLevel/PageCrow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCrow.h)

- `ClInclude` `PageEditCrow.h` → [RanSource/EditorLevel/PageEditCrow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.h)

- `ClInclude` `PageEditEffect.h` → [RanSource/EditorLevel/PageEditEffect.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.h)

- `ClInclude` `PageEditGate.h` → [RanSource/EditorLevel/PageEditGate.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditGate.h)

- `ClInclude` `PageEditLandMark.h` → [RanSource/EditorLevel/PageEditLandMark.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditLandMark.h)

- `ClInclude` `PageEffect.h` → [RanSource/EditorLevel/PageEffect.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEffect.h)

- `ClInclude` `PageEtc.h` → [RanSource/EditorLevel/PageEtc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEtc.h)

- `ClInclude` `PageGate.h` → [RanSource/EditorLevel/PageGate.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageGate.h)

- `ClInclude` `PageLandMark.h` → [RanSource/EditorLevel/PageLandMark.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.h)

- `ClInclude` `PageMain.h` → [RanSource/EditorLevel/PageMain.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageMain.h)

- `ClInclude` `resource.h` → [RanSource/EditorLevel/resource.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/resource.h)

- `ClInclude` `SheetWithTab.h` → [RanSource/EditorLevel/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/SheetWithTab.h)

- `ClInclude` `stdafx.h` → [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h)

- `ClCompile` `DlgCrowReplace.cpp` → [RanSource/EditorLevel/DlgCrowReplace.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.cpp)

- `ClCompile` `DlgFindCrow.cpp` → [RanSource/EditorLevel/DlgFindCrow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindCrow.cpp)

- `ClCompile` `DlgFindItem.cpp` → [RanSource/EditorLevel/DlgFindItem.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindItem.cpp)

- `ClCompile` `DlgFindMap.cpp` → [RanSource/EditorLevel/DlgFindMap.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp)

- `ClCompile` `DlgFindQuest.cpp` → [RanSource/EditorLevel/DlgFindQuest.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindQuest.cpp)

- `ClCompile` `DlgFindSkill.cpp` → [RanSource/EditorLevel/DlgFindSkill.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.cpp)

- `ClCompile` `DlgInsertLeader.cpp` → [RanSource/EditorLevel/DlgInsertLeader.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp)

- `ClCompile` `DlgInsertMember.cpp` → [RanSource/EditorLevel/DlgInsertMember.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp)

- `ClCompile` `EditorBar.cpp` → [RanSource/EditorLevel/EditorBar.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorBar.cpp)

- `ClCompile` `EditorLevel.cpp` → [RanSource/EditorLevel/EditorLevel.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevel.cpp)

- `ClCompile` `EditorLevelDoc.cpp` → [RanSource/EditorLevel/EditorLevelDoc.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelDoc.cpp)

- `ClCompile` `EditorLevelView.cpp` → [RanSource/EditorLevel/EditorLevelView.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp)

- `ClCompile` `EditorLevelViewD3d.cpp` → [RanSource/EditorLevel/EditorLevelViewD3d.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelViewD3d.cpp)

- `ClCompile` `GenerateName.cpp` → [RanSource/EditorLevel/GenerateName.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/GenerateName.cpp)

- `ClCompile` `MainFrm.cpp` → [RanSource/EditorLevel/MainFrm.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.cpp)

- `ClCompile` `PageBasic.cpp` → [RanSource/EditorLevel/PageBasic.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageBasic.cpp)

- `ClCompile` `PageCondition.cpp` → [RanSource/EditorLevel/PageCondition.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp)

- `ClCompile` `PageCrow.cpp` → [RanSource/EditorLevel/PageCrow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCrow.cpp)

- `ClCompile` `PageEditCrow.cpp` → [RanSource/EditorLevel/PageEditCrow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp)

- `ClCompile` `PageEditEffect.cpp` → [RanSource/EditorLevel/PageEditEffect.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp)

- `ClCompile` `PageEditGate.cpp` → [RanSource/EditorLevel/PageEditGate.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditGate.cpp)

- `ClCompile` `PageEditLandMark.cpp` → [RanSource/EditorLevel/PageEditLandMark.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditLandMark.cpp)

- `ClCompile` `PageEffect.cpp` → [RanSource/EditorLevel/PageEffect.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEffect.cpp)

- `ClCompile` `PageEtc.cpp` → [RanSource/EditorLevel/PageEtc.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEtc.cpp)

- `ClCompile` `PageGate.cpp` → [RanSource/EditorLevel/PageGate.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageGate.cpp)

- `ClCompile` `PageLandMark.cpp` → [RanSource/EditorLevel/PageLandMark.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp)

- `ClCompile` `PageMain.cpp` → [RanSource/EditorLevel/PageMain.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageMain.cpp)

- `ClCompile` `SheetWithTab.cpp` → [RanSource/EditorLevel/SheetWithTab.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/SheetWithTab.cpp)

- `ClCompile` `stdafx.cpp` → [RanSource/EditorLevel/stdafx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.cpp)

- `ProjectReference` `..\BugTrap\BugTrap.vcxproj` → [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)

- `ProjectReference` `..\Lib_Engine\Lib_Engine.vcxproj` → [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)

- `ProjectReference` `..\Lib_Helper\Lib_Helper.vcxproj` → [RanSource/Lib_Helper/Lib_Helper.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Lib_Helper.vcxproj)

- `ProjectReference` `..\Lib_Network\Lib_Network.vcxproj` → [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)

- `ProjectReference` `..\Lib_ClientUI\Lib_ClientUI.vcxproj` → [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)

- `ProjectReference` `..\Lib_Client\Lib_Client.vcxproj` → [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)

- `Image` `res\LevelEditorDoc.ico` — unresolved/generated/external

- `Image` `res\Toolbar.bmp` → [RanSource/EditorLevel/res/Toolbar.bmp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/res/Toolbar.bmp)

- `ResourceCompile` `EditorLevel.rc` → [RanSource/EditorLevel/EditorLevel.rc](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevel.rc)

- `None` `res\EditorLevel.rc2` → [RanSource/EditorLevel/res/EditorLevel.rc2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/res/EditorLevel.rc2)
