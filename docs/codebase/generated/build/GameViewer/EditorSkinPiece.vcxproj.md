# RanSource/GameViewer/EditorSkinPiece.vcxproj

Source: [RanSource/GameViewer/EditorSkinPiece.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/EditorSkinPiece.vcxproj)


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
- `TargetName`: `Editor_SkinPiece`

### PropertyGroup `"<string>"=="<string>"`
- `OutDir`: `..\_Bin\Data`
- `IntDir`: `$(SolutionDir)_Build\$(Configuration)\$(ProjectName)\`
- `TargetName`: `Editor_SkinPieceD`

### ItemDefinitionGroup `"<string>"=="<string>"`
- `PrecompiledHeader`: `Use`
- `Optimization`: `MaxSpeed`
- `PreprocessorDefinitions`: `WIN32;NDEBUG;_WINDOWS;%(PreprocessorDefinitions)`
- `PrecompiledHeaderFile`: `stdafx.h`
- `AdditionalIncludeDirectories`: `./;./res;../Lib_Engine;../Lib_Engine/Common;../Lib_Engine/DxCommon;../Lib_Engine/DxCommon9;../Lib_Engine/DxEffect;../Lib_Engine/DxEffect/Char;../Lib_Engine/DxEffect/EffAni;../Lib_Engine/DxEffect/EffKeep;../Lib_Engine/DxEffect/EffProj;../Lib_Engine/DxEffect/Single;../Lib_Engine/DxFrame;../Lib_Engine/DxOctree;../Lib_Engine/Meshs;../Lib_Engine/DxSound;../Lib_Engine/G-Logic;../Lib_Engine/GUInterface;../Lib_Engine/Utils;../Lib_Helper;../Lib_Network;../Lib_Client;../Lib_Client/G-Logic;../Lib_Client/NpcTalk;../Lib_ClientUI/Interface;../Tik/DXInclude;../Tik/DXLib;../Tik/Include;../Tik/Library;../Tik/TbbLib`
- `SubSystem`: `Windows`
- `AdditionalLibraryDirectories`: `../Tik/DXInclude;../Tik/DXLib;../Tik/Include;../Tik/Library;../Tik/TbbLib;%(AdditionalLibraryDirectories)`
- `AdditionalDependencies`: `dsound.lib;dinput8.lib;dxerr9.lib;d3dx9.lib;d3d9.lib;d3dxof.lib;dxguid.lib;imm32.lib;libogg.lib;libvorbis_static.lib;libvorbisfile_static.lib;legacy_stdio_definitions.lib;%(AdditionalDependencies)`

### ItemDefinitionGroup `"<string>"=="<string>"`
- `PrecompiledHeader`: `Use`
- `Optimization`: `Disabled`
- `PreprocessorDefinitions`: `WIN32;_DEBUG;_WINDOWS;%(PreprocessorDefinitions)`
- `PrecompiledHeaderFile`: `stdafx.h`
- `AdditionalIncludeDirectories`: `./;./Resources;./Sources;../[Lib]__Engine/Sources;../[Lib]__Engine/Sources/Common;../[Lib]__Engine/Sources/DxCommon;../[Lib]__Engine/Sources/DxCommon9;../[Lib]__Engine/Sources/DxEffect;../[Lib]__Engine/Sources/DxMeshs;../[Lib]__Engine/Sources/DxTools;../[Lib]__Engine/Sources/G-Logic;../[Lib]__MfcEx/Sources;../[Lib]__MfcEx/Sources/ExLibs;../[Lib]__NetClient/Sources;../[Lib]__RanClient/Sources;../[Lib]__RanClient/Sources/G-Logic;../[Lib]__RanClient/Sources/G-Logic/Data;../[Lib]__RanClient/Sources/G-Logic/Npc;../[Lib]__RanClient/Sources/G-Logic/Quest;../Dependency/common;../Dependency/directx;../Dependency/lzo;../Dependency/NetGlobal`
- `SubSystem`: `Windows`
- `AdditionalLibraryDirectories`: `../Dependency/commonlib;../Dependency/directx/x86;../Dependency/lzo;%(AdditionalLibraryDirectories)`
- `AdditionalDependencies`: `dsound.lib;dinput8.lib;dxerr9.lib;d3dx9.lib;d3d9.lib;d3dxof.lib;dxguid.lib;imm32.lib;libogg.lib;libvorbis_static.lib;libvorbisfile_static.lib;legacy_stdio_definitions.lib;%(AdditionalDependencies)`

### ItemGroup `(all)`
- `PrecompiledHeader`: `Create`
- `PrecompiledHeader`: `Create`


## Project membership and references


- `ProjectConfiguration` `Debug\|Win32`

- `ProjectConfiguration` `Release\|Win32`

- `None` `res\dragitem.cur` — unresolved/generated/external

- `None` `res\EditorSkinPiece.rc2` — unresolved/generated/external

- `ResourceCompile` `EditorSkinPiece.rc` — unresolved/generated/external

- `Image` `..\res\EditorSkinPiece.ico` — unresolved/generated/external

- `Image` `..\res\Icon_Tool.ico` → [RanSource/res/Icon_Tool.ico](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/res/Icon_Tool.ico)

- `Image` `res\EditorSkinPieceDoc.ico` — unresolved/generated/external

- `Image` `res\Toolbar.bmp` → [RanSource/GameViewer/res/Toolbar.bmp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/res/Toolbar.bmp)

- `ClCompile` `EditorBar.cpp` → [RanSource/GameViewer/EditorBar.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/EditorBar.cpp)

- `ClCompile` `EditorSkinPiece.cpp` — unresolved/generated/external

- `ClCompile` `EditorSkinPieceDoc.cpp` — unresolved/generated/external

- `ClCompile` `EditorSkinPieceView.cpp` — unresolved/generated/external

- `ClCompile` `EditorSkinPieceViewD3D.cpp` — unresolved/generated/external

- `ClCompile` `Global.cpp` — unresolved/generated/external

- `ClCompile` `MainFrm.cpp` → [RanSource/GameViewer/MainFrm.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/MainFrm.cpp)

- `ClCompile` `PageEff_00_Single.cpp` — unresolved/generated/external

- `ClCompile` `PageEff_01_Blur.cpp` — unresolved/generated/external

- `ClCompile` `PageEff_02_CloneBlur.cpp` — unresolved/generated/external

- `ClCompile` `PageEff_04_Shock.cpp` — unresolved/generated/external

- `ClCompile` `PageEff_06_Arrow.cpp` — unresolved/generated/external

- `ClCompile` `PageEff_08_Level.cpp` — unresolved/generated/external

- `ClCompile` `PageEff_10_Alpha.cpp` — unresolved/generated/external

- `ClCompile` `PageEff_11_Neon.cpp` — unresolved/generated/external

- `ClCompile` `PageEff_12_Mark.cpp` — unresolved/generated/external

- `ClCompile` `PageEff_13_NoAlpha.cpp` — unresolved/generated/external

- `ClCompile` `PageEff_14_Reflection2.cpp` — unresolved/generated/external

- `ClCompile` `PageEff_15_Ambient.cpp` — unresolved/generated/external

- `ClCompile` `PageEff_17_MultiTex.cpp` — unresolved/generated/external

- `ClCompile` `PageEff_18_Ghosting.cpp` — unresolved/generated/external

- `ClCompile` `PageEff_19_Specular2.cpp` — unresolved/generated/external

- `ClCompile` `PageEff_20_Toon.cpp` — unresolved/generated/external

- `ClCompile` `PageEff_21_TexDiff.cpp` — unresolved/generated/external

- `ClCompile` `PageEff_22_Particle.cpp` — unresolved/generated/external

- `ClCompile` `PageEff_23_BonePos.cpp` — unresolved/generated/external

- `ClCompile` `PageEff_24_BoneList.cpp` — unresolved/generated/external

- `ClCompile` `PageEff_25_UserColor.cpp` — unresolved/generated/external

- `ClCompile` `PageEff_26_Normal.cpp` — unresolved/generated/external

- `ClCompile` `PageEff_27_Line2Bone.cpp` — unresolved/generated/external

- `ClCompile` `PageEff_28_AroundEff.cpp` — unresolved/generated/external

- `ClCompile` `PageMain.cpp` — unresolved/generated/external

- `ClCompile` `SelColorDlg.cpp` — unresolved/generated/external

- `ClCompile` `SheetWithTab.cpp` → [RanSource/GameViewer/SheetWithTab.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/SheetWithTab.cpp)

- `ClCompile` `stdafx.cpp` → [RanSource/GameViewer/stdafx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.cpp)

- `ClInclude` `EditorBar.h` → [RanSource/GameViewer/EditorBar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/EditorBar.h)

- `ClInclude` `EditorSkinPiece.h` — unresolved/generated/external

- `ClInclude` `EditorSkinPieceDoc.h` — unresolved/generated/external

- `ClInclude` `EditorSkinPieceView.h` — unresolved/generated/external

- `ClInclude` `Global.h` — unresolved/generated/external

- `ClInclude` `MainFrm.h` → [RanSource/GameViewer/MainFrm.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/MainFrm.h)

- `ClInclude` `PageEff_00_Single.h` — unresolved/generated/external

- `ClInclude` `PageEff_01_Blur.h` — unresolved/generated/external

- `ClInclude` `PageEff_02_CloneBlur.h` — unresolved/generated/external

- `ClInclude` `PageEff_04_Shock.h` — unresolved/generated/external

- `ClInclude` `PageEff_06_Arrow.h` — unresolved/generated/external

- `ClInclude` `PageEff_08_Level.h` — unresolved/generated/external

- `ClInclude` `PageEff_10_Alpha.h` — unresolved/generated/external

- `ClInclude` `PageEff_11_Neon.h` — unresolved/generated/external

- `ClInclude` `PageEff_12_Mark.h` — unresolved/generated/external

- `ClInclude` `PageEff_13_NoAlpha.h` — unresolved/generated/external

- `ClInclude` `PageEff_14_Reflection2.h` — unresolved/generated/external

- `ClInclude` `PageEff_15_Ambient.h` — unresolved/generated/external

- `ClInclude` `PageEff_17_MultiTex.h` — unresolved/generated/external

- `ClInclude` `PageEff_18_Ghosting.h` — unresolved/generated/external

- `ClInclude` `PageEff_19_Specular2.h` — unresolved/generated/external

- `ClInclude` `PageEff_20_Toon.h` — unresolved/generated/external

- `ClInclude` `PageEff_21_TexDiff.h` — unresolved/generated/external

- `ClInclude` `PageEff_22_Particle.h` — unresolved/generated/external

- `ClInclude` `PageEff_23_BonePos.h` — unresolved/generated/external

- `ClInclude` `PageEff_24_BoneList.h` — unresolved/generated/external

- `ClInclude` `PageEff_25_UserColor.h` — unresolved/generated/external

- `ClInclude` `PageEff_26_Normal.h` — unresolved/generated/external

- `ClInclude` `PageEff_27_Line2Bone.h` — unresolved/generated/external

- `ClInclude` `PageEff_28_AroundEff.h` — unresolved/generated/external

- `ClInclude` `PageMain.h` — unresolved/generated/external

- `ClInclude` `resource.h` → [RanSource/GameViewer/resource.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/resource.h)

- `ClInclude` `SelColorDlg.h` — unresolved/generated/external

- `ClInclude` `SheetWithTab.h` → [RanSource/GameViewer/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/SheetWithTab.h)

- `ClInclude` `stdafx.h` → [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h)

- `ProjectReference` `..\BugTrap\BugTrap.vcxproj` → [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)

- `ProjectReference` `..\Lib_Engine\Lib_Engine.vcxproj` → [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)

- `ProjectReference` `..\Lib_Helper\Lib_Helper.vcxproj` → [RanSource/Lib_Helper/Lib_Helper.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Lib_Helper.vcxproj)

- `ProjectReference` `..\Lib_Network\Lib_Network.vcxproj` → [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)

- `ProjectReference` `..\Lib_ClientUI\Lib_ClientUI.vcxproj` → [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)

- `ProjectReference` `..\Lib_Client\Lib_Client.vcxproj` → [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
