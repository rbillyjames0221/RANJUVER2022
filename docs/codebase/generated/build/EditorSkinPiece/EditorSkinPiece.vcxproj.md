# RanSource/EditorSkinPiece/EditorSkinPiece.vcxproj

Source: [RanSource/EditorSkinPiece/EditorSkinPiece.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/EditorSkinPiece.vcxproj)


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

- `None` `res\dragitem.cur` → [RanSource/EditorSkinPiece/res/dragitem.cur](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/res/dragitem.cur)

- `None` `res\EditorSkinPiece.rc2` → [RanSource/EditorSkinPiece/res/EditorSkinPiece.rc2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/res/EditorSkinPiece.rc2)

- `ResourceCompile` `EditorSkinPiece.rc` → [RanSource/EditorSkinPiece/EditorSkinPiece.rc](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/EditorSkinPiece.rc)

- `Image` `..\res\EditorSkinPiece.ico` — unresolved/generated/external

- `Image` `..\res\Icon_Tool.ico` → [RanSource/res/Icon_Tool.ico](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/res/Icon_Tool.ico)

- `Image` `res\EditorSkinPieceDoc.ico` → [RanSource/EditorSkinPiece/res/EditorSkinPieceDoc.ico](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/res/EditorSkinPieceDoc.ico)

- `Image` `res\Toolbar.bmp` → [RanSource/EditorSkinPiece/res/Toolbar.bmp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/res/Toolbar.bmp)

- `ClCompile` `EditorBar.cpp` → [RanSource/EditorSkinPiece/EditorBar.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/EditorBar.cpp)

- `ClCompile` `EditorSkinPiece.cpp` → [RanSource/EditorSkinPiece/EditorSkinPiece.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/EditorSkinPiece.cpp)

- `ClCompile` `EditorSkinPieceDoc.cpp` → [RanSource/EditorSkinPiece/EditorSkinPieceDoc.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/EditorSkinPieceDoc.cpp)

- `ClCompile` `EditorSkinPieceView.cpp` → [RanSource/EditorSkinPiece/EditorSkinPieceView.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/EditorSkinPieceView.cpp)

- `ClCompile` `EditorSkinPieceViewD3D.cpp` → [RanSource/EditorSkinPiece/EditorSkinPieceViewD3D.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/EditorSkinPieceViewD3D.cpp)

- `ClCompile` `Global.cpp` → [RanSource/EditorSkinPiece/Global.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/Global.cpp)

- `ClCompile` `MainFrm.cpp` → [RanSource/EditorSkinPiece/MainFrm.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.cpp)

- `ClCompile` `PageEff_00_Single.cpp` → [RanSource/EditorSkinPiece/PageEff_00_Single.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_00_Single.cpp)

- `ClCompile` `PageEff_01_Blur.cpp` → [RanSource/EditorSkinPiece/PageEff_01_Blur.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_01_Blur.cpp)

- `ClCompile` `PageEff_02_CloneBlur.cpp` → [RanSource/EditorSkinPiece/PageEff_02_CloneBlur.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_02_CloneBlur.cpp)

- `ClCompile` `PageEff_04_Shock.cpp` → [RanSource/EditorSkinPiece/PageEff_04_Shock.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_04_Shock.cpp)

- `ClCompile` `PageEff_06_Arrow.cpp` → [RanSource/EditorSkinPiece/PageEff_06_Arrow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_06_Arrow.cpp)

- `ClCompile` `PageEff_08_Level.cpp` → [RanSource/EditorSkinPiece/PageEff_08_Level.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_08_Level.cpp)

- `ClCompile` `PageEff_10_Alpha.cpp` → [RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp)

- `ClCompile` `PageEff_11_Neon.cpp` → [RanSource/EditorSkinPiece/PageEff_11_Neon.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_11_Neon.cpp)

- `ClCompile` `PageEff_12_Mark.cpp` → [RanSource/EditorSkinPiece/PageEff_12_Mark.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_12_Mark.cpp)

- `ClCompile` `PageEff_13_NoAlpha.cpp` → [RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp)

- `ClCompile` `PageEff_14_Reflection2.cpp` → [RanSource/EditorSkinPiece/PageEff_14_Reflection2.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_14_Reflection2.cpp)

- `ClCompile` `PageEff_15_Ambient.cpp` → [RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp)

- `ClCompile` `PageEff_17_MultiTex.cpp` → [RanSource/EditorSkinPiece/PageEff_17_MultiTex.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_17_MultiTex.cpp)

- `ClCompile` `PageEff_18_Ghosting.cpp` → [RanSource/EditorSkinPiece/PageEff_18_Ghosting.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_18_Ghosting.cpp)

- `ClCompile` `PageEff_19_Specular2.cpp` → [RanSource/EditorSkinPiece/PageEff_19_Specular2.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_19_Specular2.cpp)

- `ClCompile` `PageEff_20_Toon.cpp` → [RanSource/EditorSkinPiece/PageEff_20_Toon.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp)

- `ClCompile` `PageEff_21_TexDiff.cpp` → [RanSource/EditorSkinPiece/PageEff_21_TexDiff.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_21_TexDiff.cpp)

- `ClCompile` `PageEff_22_Particle.cpp` → [RanSource/EditorSkinPiece/PageEff_22_Particle.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_22_Particle.cpp)

- `ClCompile` `PageEff_23_BonePos.cpp` → [RanSource/EditorSkinPiece/PageEff_23_BonePos.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_23_BonePos.cpp)

- `ClCompile` `PageEff_24_BoneList.cpp` → [RanSource/EditorSkinPiece/PageEff_24_BoneList.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_24_BoneList.cpp)

- `ClCompile` `PageEff_25_UserColor.cpp` → [RanSource/EditorSkinPiece/PageEff_25_UserColor.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_25_UserColor.cpp)

- `ClCompile` `PageEff_26_Normal.cpp` → [RanSource/EditorSkinPiece/PageEff_26_Normal.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_26_Normal.cpp)

- `ClCompile` `PageEff_27_Line2Bone.cpp` → [RanSource/EditorSkinPiece/PageEff_27_Line2Bone.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_27_Line2Bone.cpp)

- `ClCompile` `PageEff_28_AroundEff.cpp` → [RanSource/EditorSkinPiece/PageEff_28_AroundEff.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_28_AroundEff.cpp)

- `ClCompile` `PageMain.cpp` → [RanSource/EditorSkinPiece/PageMain.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageMain.cpp)

- `ClCompile` `SelColorDlg.cpp` → [RanSource/EditorSkinPiece/SelColorDlg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.cpp)

- `ClCompile` `SheetWithTab.cpp` → [RanSource/EditorSkinPiece/SheetWithTab.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SheetWithTab.cpp)

- `ClCompile` `stdafx.cpp` → [RanSource/EditorSkinPiece/stdafx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.cpp)

- `ClInclude` `EditorBar.h` → [RanSource/EditorSkinPiece/EditorBar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/EditorBar.h)

- `ClInclude` `EditorSkinPiece.h` → [RanSource/EditorSkinPiece/EditorSkinPiece.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/EditorSkinPiece.h)

- `ClInclude` `EditorSkinPieceDoc.h` → [RanSource/EditorSkinPiece/EditorSkinPieceDoc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/EditorSkinPieceDoc.h)

- `ClInclude` `EditorSkinPieceView.h` → [RanSource/EditorSkinPiece/EditorSkinPieceView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/EditorSkinPieceView.h)

- `ClInclude` `Global.h` → [RanSource/EditorSkinPiece/Global.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/Global.h)

- `ClInclude` `MainFrm.h` → [RanSource/EditorSkinPiece/MainFrm.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/MainFrm.h)

- `ClInclude` `PageEff_00_Single.h` → [RanSource/EditorSkinPiece/PageEff_00_Single.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_00_Single.h)

- `ClInclude` `PageEff_01_Blur.h` → [RanSource/EditorSkinPiece/PageEff_01_Blur.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_01_Blur.h)

- `ClInclude` `PageEff_02_CloneBlur.h` → [RanSource/EditorSkinPiece/PageEff_02_CloneBlur.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_02_CloneBlur.h)

- `ClInclude` `PageEff_04_Shock.h` → [RanSource/EditorSkinPiece/PageEff_04_Shock.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_04_Shock.h)

- `ClInclude` `PageEff_06_Arrow.h` → [RanSource/EditorSkinPiece/PageEff_06_Arrow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_06_Arrow.h)

- `ClInclude` `PageEff_08_Level.h` → [RanSource/EditorSkinPiece/PageEff_08_Level.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_08_Level.h)

- `ClInclude` `PageEff_10_Alpha.h` → [RanSource/EditorSkinPiece/PageEff_10_Alpha.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.h)

- `ClInclude` `PageEff_11_Neon.h` → [RanSource/EditorSkinPiece/PageEff_11_Neon.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_11_Neon.h)

- `ClInclude` `PageEff_12_Mark.h` → [RanSource/EditorSkinPiece/PageEff_12_Mark.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_12_Mark.h)

- `ClInclude` `PageEff_13_NoAlpha.h` → [RanSource/EditorSkinPiece/PageEff_13_NoAlpha.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.h)

- `ClInclude` `PageEff_14_Reflection2.h` → [RanSource/EditorSkinPiece/PageEff_14_Reflection2.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_14_Reflection2.h)

- `ClInclude` `PageEff_15_Ambient.h` → [RanSource/EditorSkinPiece/PageEff_15_Ambient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.h)

- `ClInclude` `PageEff_17_MultiTex.h` → [RanSource/EditorSkinPiece/PageEff_17_MultiTex.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_17_MultiTex.h)

- `ClInclude` `PageEff_18_Ghosting.h` → [RanSource/EditorSkinPiece/PageEff_18_Ghosting.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_18_Ghosting.h)

- `ClInclude` `PageEff_19_Specular2.h` → [RanSource/EditorSkinPiece/PageEff_19_Specular2.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_19_Specular2.h)

- `ClInclude` `PageEff_20_Toon.h` → [RanSource/EditorSkinPiece/PageEff_20_Toon.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.h)

- `ClInclude` `PageEff_21_TexDiff.h` → [RanSource/EditorSkinPiece/PageEff_21_TexDiff.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_21_TexDiff.h)

- `ClInclude` `PageEff_22_Particle.h` → [RanSource/EditorSkinPiece/PageEff_22_Particle.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_22_Particle.h)

- `ClInclude` `PageEff_23_BonePos.h` → [RanSource/EditorSkinPiece/PageEff_23_BonePos.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_23_BonePos.h)

- `ClInclude` `PageEff_24_BoneList.h` → [RanSource/EditorSkinPiece/PageEff_24_BoneList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_24_BoneList.h)

- `ClInclude` `PageEff_25_UserColor.h` → [RanSource/EditorSkinPiece/PageEff_25_UserColor.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_25_UserColor.h)

- `ClInclude` `PageEff_26_Normal.h` → [RanSource/EditorSkinPiece/PageEff_26_Normal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_26_Normal.h)

- `ClInclude` `PageEff_27_Line2Bone.h` → [RanSource/EditorSkinPiece/PageEff_27_Line2Bone.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_27_Line2Bone.h)

- `ClInclude` `PageEff_28_AroundEff.h` → [RanSource/EditorSkinPiece/PageEff_28_AroundEff.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_28_AroundEff.h)

- `ClInclude` `PageMain.h` → [RanSource/EditorSkinPiece/PageMain.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageMain.h)

- `ClInclude` `resource.h` → [RanSource/EditorSkinPiece/resource.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/resource.h)

- `ClInclude` `SelColorDlg.h` → [RanSource/EditorSkinPiece/SelColorDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h)

- `ClInclude` `SheetWithTab.h` → [RanSource/EditorSkinPiece/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SheetWithTab.h)

- `ClInclude` `stdafx.h` → [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h)

- `ProjectReference` `..\BugTrap\BugTrap.vcxproj` → [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)

- `ProjectReference` `..\Lib_Engine\Lib_Engine.vcxproj` → [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)

- `ProjectReference` `..\Lib_Helper\Lib_Helper.vcxproj` → [RanSource/Lib_Helper/Lib_Helper.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Lib_Helper.vcxproj)

- `ProjectReference` `..\Lib_Network\Lib_Network.vcxproj` → [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)

- `ProjectReference` `..\Lib_ClientUI\Lib_ClientUI.vcxproj` → [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)

- `ProjectReference` `..\Lib_Client\Lib_Client.vcxproj` → [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
