# RanSource/EditorText/EditorText.vcxproj

Source: [RanSource/EditorText/EditorText.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/EditorText.vcxproj)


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
- `TargetName`: `Editor_Text`

### PropertyGroup `"<string>"=="<string>"`
- `OutDir`: `..\_Bin\Data`
- `IntDir`: `$(SolutionDir)_Build\$(Configuration)\$(ProjectName)\`
- `TargetName`: `Editor_TextD`

### ItemDefinitionGroup `"<string>"=="<string>"`
- `PrecompiledHeader`: `Use`
- `Optimization`: `MaxSpeed`
- `PreprocessorDefinitions`: `WIN32;NDEBUG;_WINDOWS;%(PreprocessorDefinitions)`
- `PrecompiledHeaderFile`: `stdafx.h`
- `AdditionalIncludeDirectories`: `./;./res;../Lib_Engine;../Lib_Engine/Common;../Lib_Engine/DxCommon;../Lib_Engine/DxCommon9;../Lib_Engine/DxEffect;../Lib_Engine/DxEffect/Char;../Lib_Engine/DxEffect/EffAni;../Lib_Engine/DxEffect/EffKeep;../Lib_Engine/DxEffect/EffProj;../Lib_Engine/DxEffect/Single;../Lib_Engine/DxFrame;../Lib_Engine/DxOctree;../Lib_Engine/Meshs;../Lib_Engine/DxSound;../Lib_Engine/G-Logic;../Lib_Engine/GUInterface;../Lib_Engine/Utils;../Lib_Helper;../Lib_Network;../Lib_Client;../Lib_Client/G-Logic;../Lib_Client/NpcTalk;../Lib_ClientUI/Interface;../Tik/DXInclude;../Tik/DXLib;../Tik/Include;../Tik/Library;../Tik/TbbLib`
- `SubSystem`: `Windows`
- `AdditionalLibraryDirectories`: `../Tik/DXInclude;../Tik/DXLib;../Tik/Include;../Tik/Library;../Tik/TbbLib;%(AdditionalLibraryDirectories)`
- `AdditionalDependencies`: `dinput8.lib;dxguid.lib;imm32.lib`

### ItemDefinitionGroup `"<string>"=="<string>"`
- `PrecompiledHeader`: `Use`
- `Optimization`: `Disabled`
- `PreprocessorDefinitions`: `WIN32;_DEBUG;_WINDOWS;%(PreprocessorDefinitions)`
- `PrecompiledHeaderFile`: `stdafx.h`
- `AdditionalIncludeDirectories`: `./;./res;./Sources;../Lib_Engine/Sources;../Lib_Engine/Sources/Common;../Lib_Engine/Sources/DxCommon;../Lib_Engine/Sources/DxCommon9;../Lib_Engine/Sources/DxEffect;../Lib_Engine/Sources/DxLand;../Lib_Engine/Sources/DxMeshs;../Lib_Engine/Sources/DxTools;../Lib_Engine/Sources/G-Logic;../Lib_EngineSound/Sources;../Lib_EngineSound/Sources/DxSound;../Lib_EngineSound/Sources/ogg;../Lib_EngineSound/Sources/vorbis;../Lib_EngineUI/Sources;../Lib_Helper/Sources;../Lib_Helper/Sources/ExLibs;../[Lib]__NetClient/Sources;../Lib_Network/Sources;../Lib_Client/Sources;../Lib_Client/Sources/DbAction;../Lib_Client/Sources/G-Logic;../Lib_Client/Sources/G-Logic/Client;../Lib_Client/Sources/G-Logic/Data;../Lib_Client/Sources/G-Logic/GLMsg;../Lib_Client/Sources/G-Logic/Npc;../Lib_Client/Sources/G-Logic/Quest;../Lib_Client/Sources/G-Logic/Server;../Lib_ClientUI/Sources;../Lib_ClientUI/Sources/ControlExUI;../Lib_ClientUI/Sources/InnerUI;../Lib_ClientUI/Sources/LoaderUI;../Lib_ClientUI/Sources/OuterUI;../Lib_ClientUI/Sources/TextUI;../Tik/common;../Tik/directx;../Tik/lzo;../Tik/NetGlobal;../Tik/tbblib/Include`
- `SubSystem`: `Windows`
- `AdditionalLibraryDirectories`: `../Library;../Tik/directx/x86;../Tik/lzo;../Tik/tbblib/lib;%(AdditionalLibraryDirectories)`
- `AdditionalDependencies`: `dinput8.lib;dxguid.lib;imm32.lib`

### ItemGroup `(all)`
- `PrecompiledHeader`: `Create`
- `PrecompiledHeader`: `Create`


## Project membership and references


- `ProjectConfiguration` `Debug\|Win32`

- `ProjectConfiguration` `Release\|Win32`

- `ClInclude` `EditorText.h` → [RanSource/EditorText/EditorText.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/EditorText.h)

- `ClInclude` `stdafx.h` → [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h)

- `ClInclude` `resource.h` → [RanSource/EditorText/resource.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/resource.h)

- `ClInclude` `aboutbox.h` → [RanSource/EditorText/aboutbox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.h)

- `ClInclude` `ipframe.h` → [RanSource/EditorText/ipframe.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.h)

- `ClInclude` `linkitem.h` → [RanSource/EditorText/linkitem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.h)

- `ClInclude` `mainfrm.h` → [RanSource/EditorText/mainfrm.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.h)

- `ClInclude` `paddoc.h` → [RanSource/EditorText/paddoc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.h)

- `ClInclude` `padframe.h` → [RanSource/EditorText/padframe.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/padframe.h)

- `ClInclude` `paditem.h` → [RanSource/EditorText/paditem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.h)

- `ClInclude` `padview.h` → [RanSource/EditorText/padview.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/padview.h)

- `ClInclude` `pageset.h` → [RanSource/EditorText/pageset.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.h)

- `ClInclude` `tabstop.h` → [RanSource/EditorText/tabstop.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/tabstop.h)

- `ClCompile` `EditorText.cpp` → [RanSource/EditorText/EditorText.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/EditorText.cpp)

- `ClCompile` `stdafx.cpp` → [RanSource/EditorText/stdafx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.cpp)

- `ClCompile` `aboutbox.cpp` → [RanSource/EditorText/aboutbox.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp)

- `ClCompile` `ipframe.cpp` → [RanSource/EditorText/ipframe.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/ipframe.cpp)

- `ClCompile` `linkitem.cpp` → [RanSource/EditorText/linkitem.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/linkitem.cpp)

- `ClCompile` `mainfrm.cpp` → [RanSource/EditorText/mainfrm.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/mainfrm.cpp)

- `ClCompile` `paddoc.cpp` → [RanSource/EditorText/paddoc.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paddoc.cpp)

- `ClCompile` `padframe.cpp` → [RanSource/EditorText/padframe.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/padframe.cpp)

- `ClCompile` `paditem.cpp` → [RanSource/EditorText/paditem.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/paditem.cpp)

- `ClCompile` `padview.cpp` → [RanSource/EditorText/padview.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/padview.cpp)

- `ClCompile` `pageset.cpp` → [RanSource/EditorText/pageset.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp)

- `ClCompile` `tabstop.cpp` → [RanSource/EditorText/tabstop.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/tabstop.cpp)

- `Image` `res\Itoolbar.bmp` → [RanSource/EditorText/res/Itoolbar.bmp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/res/Itoolbar.bmp)

- `Image` `res\Toolbar.bmp` → [RanSource/EditorText/res/Toolbar.bmp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/res/Toolbar.bmp)

- `ResourceCompile` `EditorText.rc` → [RanSource/EditorText/EditorText.rc](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/EditorText.rc)

- `ProjectReference` `..\Lib_Engine\Lib_Engine.vcxproj` → [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
