# RanSource/GMTool/GMTool.vcxproj

Source: [RanSource/GMTool/GMTool.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.vcxproj)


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
- `TargetName`: `GM_Tool`

### PropertyGroup `"<string>"=="<string>"`
- `OutDir`: `..\_Bin\Data`
- `IntDir`: `$(SolutionDir)_Build\$(Configuration)\$(ProjectName)\`
- `TargetName`: `GM_ToolD`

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

- `None` `res\dragitem.cur` → [RanSource/GMTool/res/dragitem.cur](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/res/dragitem.cur)

- `None` `res\GMTool.rc2` → [RanSource/GMTool/res/GMTool.rc2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/res/GMTool.rc2)

- `ResourceCompile` `GMTool.rc` → [RanSource/GMTool/GMTool.rc](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.rc)

- `Image` `..\res\EditorGMTool.ico` — unresolved/generated/external

- `Image` `..\res\Icon_Server.ico` → [RanSource/res/Icon_Server.ico](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/res/Icon_Server.ico)

- `ClCompile` `CharEditPageActivity.cpp` → [RanSource/GMTool/CharEditPageActivity.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageActivity.cpp)

- `ClCompile` `CharEditPageBasic.cpp` → [RanSource/GMTool/CharEditPageBasic.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageBasic.cpp)

- `ClCompile` `CharEditPageCoolTime.cpp` → [RanSource/GMTool/CharEditPageCoolTime.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageCoolTime.cpp)

- `ClCompile` `CharEditPageInven.cpp` → [RanSource/GMTool/CharEditPageInven.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageInven.cpp)

- `ClCompile` `CharEditPageItemFood.cpp` → [RanSource/GMTool/CharEditPageItemFood.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageItemFood.cpp)

- `ClCompile` `CharEditPageLocker.cpp` → [RanSource/GMTool/CharEditPageLocker.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageLocker.cpp)

- `ClCompile` `CharEditPagePutOn.cpp` → [RanSource/GMTool/CharEditPagePutOn.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp)

- `ClCompile` `CharEditPageQuest.cpp` → [RanSource/GMTool/CharEditPageQuest.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageQuest.cpp)

- `ClCompile` `CharEditPageSkills.cpp` → [RanSource/GMTool/CharEditPageSkills.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSkills.cpp)

- `ClCompile` `CharEditPageSlotAction.cpp` → [RanSource/GMTool/CharEditPageSlotAction.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp)

- `ClCompile` `CharEditPageSlotSkill.cpp` → [RanSource/GMTool/CharEditPageSlotSkill.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp)

- `ClCompile` `CharEditTab.cpp` → [RanSource/GMTool/CharEditTab.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditTab.cpp)

- `ClCompile` `DlgActivityEdit.cpp` → [RanSource/GMTool/DlgActivityEdit.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp)

- `ClCompile` `DlgActivityList.cpp` → [RanSource/GMTool/DlgActivityList.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityList.cpp)

- `ClCompile` `DlgCharCopy.cpp` → [RanSource/GMTool/DlgCharCopy.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp)

- `ClCompile` `DlgCharEdit.cpp` → [RanSource/GMTool/DlgCharEdit.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharEdit.cpp)

- `ClCompile` `DlgConfig.cpp` → [RanSource/GMTool/DlgConfig.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgConfig.cpp)

- `ClCompile` `DlgCrow.cpp` → [RanSource/GMTool/DlgCrow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCrow.cpp)

- `ClCompile` `DlgDatetime.cpp` → [RanSource/GMTool/DlgDatetime.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp)

- `ClCompile` `DlgEquipmentLockAdd.cpp` → [RanSource/GMTool/DlgEquipmentLockAdd.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockAdd.cpp)

- `ClCompile` `DlgEquipmentLockEdit.cpp` → [RanSource/GMTool/DlgEquipmentLockEdit.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp)

- `ClCompile` `DlgInvenList.cpp` → [RanSource/GMTool/DlgInvenList.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgInvenList.cpp)

- `ClCompile` `DlgItem.cpp` → [RanSource/GMTool/DlgItem.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgItem.cpp)

- `ClCompile` `DlgLockerGoldEdit.cpp` → [RanSource/GMTool/DlgLockerGoldEdit.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp)

- `ClCompile` `DlgLogin.cpp` → [RanSource/GMTool/DlgLogin.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLogin.cpp)

- `ClCompile` `DlgMap.cpp` → [RanSource/GMTool/DlgMap.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgMap.cpp)

- `ClCompile` `DlgPetEdit.cpp` → [RanSource/GMTool/DlgPetEdit.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp)

- `ClCompile` `DlgPetSkillList.cpp` → [RanSource/GMTool/DlgPetSkillList.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetSkillList.cpp)

- `ClCompile` `DlgPresetItem.cpp` → [RanSource/GMTool/DlgPresetItem.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetItem.cpp)

- `ClCompile` `DlgPresetItemEdit.cpp` → [RanSource/GMTool/DlgPresetItemEdit.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetItemEdit.cpp)

- `ClCompile` `DlgPresetSkill.cpp` → [RanSource/GMTool/DlgPresetSkill.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp)

- `ClCompile` `DlgPresetSkillEdit.cpp` → [RanSource/GMTool/DlgPresetSkillEdit.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkillEdit.cpp)

- `ClCompile` `DlgQuest.cpp` → [RanSource/GMTool/DlgQuest.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgQuest.cpp)

- `ClCompile` `DlgShopItemEdit.cpp` → [RanSource/GMTool/DlgShopItemEdit.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp)

- `ClCompile` `DlgShopItemList.cpp` → [RanSource/GMTool/DlgShopItemList.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemList.cpp)

- `ClCompile` `DlgSItemCustomEdit.cpp` → [RanSource/GMTool/DlgSItemCustomEdit.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp)

- `ClCompile` `DlgSkill.cpp` → [RanSource/GMTool/DlgSkill.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkill.cpp)

- `ClCompile` `DlgSkillAdd.cpp` → [RanSource/GMTool/DlgSkillAdd.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillAdd.cpp)

- `ClCompile` `DlgSkillLevelEdit.cpp` → [RanSource/GMTool/DlgSkillLevelEdit.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillLevelEdit.cpp)

- `ClCompile` `DlgSkillList.cpp` → [RanSource/GMTool/DlgSkillList.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp)

- `ClCompile` `DlgUserCharacters.cpp` → [RanSource/GMTool/DlgUserCharacters.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.cpp)

- `ClCompile` `DlgUserEdit.cpp` → [RanSource/GMTool/DlgUserEdit.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserEdit.cpp)

- `ClCompile` `DlgUserItemBank.cpp` → [RanSource/GMTool/DlgUserItemBank.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp)

- `ClCompile` `DlgUserLogLogin.cpp` → [RanSource/GMTool/DlgUserLogLogin.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserLogLogin.cpp)

- `ClCompile` `DlgUserNew.cpp` → [RanSource/GMTool/DlgUserNew.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserNew.cpp)

- `ClCompile` `DlgVehicleEdit.cpp` → [RanSource/GMTool/DlgVehicleEdit.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.cpp)

- `ClCompile` `GMTool.cpp` → [RanSource/GMTool/GMTool.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.cpp)

- `ClCompile` `GMToolDlg.cpp` → [RanSource/GMTool/GMToolDlg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp)

- `ClCompile` `LockerPageItem1.cpp` → [RanSource/GMTool/LockerPageItem1.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/LockerPageItem1.cpp)

- `ClCompile` `LockerPageItem2.cpp` → [RanSource/GMTool/LockerPageItem2.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/LockerPageItem2.cpp)

- `ClCompile` `LockerPageItem3.cpp` → [RanSource/GMTool/LockerPageItem3.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/LockerPageItem3.cpp)

- `ClCompile` `LockerPageItem4.cpp` → [RanSource/GMTool/LockerPageItem4.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/LockerPageItem4.cpp)

- `ClCompile` `LockerPageItemP.cpp` → [RanSource/GMTool/LockerPageItemP.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/LockerPageItemP.cpp)

- `ClCompile` `LockerPageMain.cpp` → [RanSource/GMTool/LockerPageMain.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/LockerPageMain.cpp)

- `ClCompile` `LockerTab.cpp` → [RanSource/GMTool/LockerTab.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/LockerTab.cpp)

- `ClCompile` `Logic\GMToolConfig.cpp` → [RanSource/GMTool/Logic/GMToolConfig.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolConfig.cpp)

- `ClCompile` `Logic\GMToolGlobal.cpp` → [RanSource/GMTool/Logic/GMToolGlobal.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolGlobal.cpp)

- `ClCompile` `Logic\GMToolGlobalDataCheck.cpp` → [RanSource/GMTool/Logic/GMToolGlobalDataCheck.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolGlobalDataCheck.cpp)

- `ClCompile` `Logic\GMToolGlobalString.cpp` → [RanSource/GMTool/Logic/GMToolGlobalString.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolGlobalString.cpp)

- `ClCompile` `Logic\GMToolLogs.cpp` → [RanSource/GMTool/Logic/GMToolLogs.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolLogs.cpp)

- `ClCompile` `Logic\GMToolOdbcBase.cpp` → [RanSource/GMTool/Logic/GMToolOdbcBase.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcBase.cpp)

- `ClCompile` `Logic\GMToolOdbcChar.cpp` → [RanSource/GMTool/Logic/GMToolOdbcChar.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcChar.cpp)

- `ClCompile` `Logic\GMToolOdbcCharCopy.cpp` → [RanSource/GMTool/Logic/GMToolOdbcCharCopy.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcCharCopy.cpp)

- `ClCompile` `Logic\GMToolOdbcCharRead.cpp` → [RanSource/GMTool/Logic/GMToolOdbcCharRead.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcCharRead.cpp)

- `ClCompile` `Logic\GMToolOdbcCharSave.cpp` → [RanSource/GMTool/Logic/GMToolOdbcCharSave.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcCharSave.cpp)

- `ClCompile` `Logic\GMToolOdbcCharUserInven.cpp` → [RanSource/GMTool/Logic/GMToolOdbcCharUserInven.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcCharUserInven.cpp)

- `ClCompile` `Logic\GMToolOdbcConn.cpp` → [RanSource/GMTool/Logic/GMToolOdbcConn.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcConn.cpp)

- `ClCompile` `Logic\GMToolOdbcEquipmentLock.cpp` → [RanSource/GMTool/Logic/GMToolOdbcEquipmentLock.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcEquipmentLock.cpp)

- `ClCompile` `Logic\GMToolOdbcGM.cpp` → [RanSource/GMTool/Logic/GMToolOdbcGM.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcGM.cpp)

- `ClCompile` `Logic\GMToolOdbcHenv.cpp` → [RanSource/GMTool/Logic/GMToolOdbcHenv.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp)

- `ClCompile` `Logic\GMToolOdbcPet.cpp` → [RanSource/GMTool/Logic/GMToolOdbcPet.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcPet.cpp)

- `ClCompile` `Logic\GMToolOdbcShop.cpp` → [RanSource/GMTool/Logic/GMToolOdbcShop.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcShop.cpp)

- `ClCompile` `Logic\GMToolOdbcUser.cpp` → [RanSource/GMTool/Logic/GMToolOdbcUser.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcUser.cpp)

- `ClCompile` `Logic\GMToolOdbcVehicle.cpp` → [RanSource/GMTool/Logic/GMToolOdbcVehicle.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcVehicle.cpp)

- `ClCompile` `Logic\GMToolPresetItem.cpp` → [RanSource/GMTool/Logic/GMToolPresetItem.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolPresetItem.cpp)

- `ClCompile` `Logic\GMToolPresetSkill.cpp` → [RanSource/GMTool/Logic/GMToolPresetSkill.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolPresetSkill.cpp)

- `ClCompile` `Logic\GMToolShopData.cpp` → [RanSource/GMTool/Logic/GMToolShopData.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolShopData.cpp)

- `ClCompile` `PageChar.cpp` → [RanSource/GMTool/PageChar.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PageChar.cpp)

- `ClCompile` `PageEquipmentLock.cpp` → [RanSource/GMTool/PageEquipmentLock.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PageEquipmentLock.cpp)

- `ClCompile` `PageItemShop.cpp` → [RanSource/GMTool/PageItemShop.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PageItemShop.cpp)

- `ClCompile` `PageMain.cpp` → [RanSource/GMTool/PageMain.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PageMain.cpp)

- `ClCompile` `PagePet.cpp` → [RanSource/GMTool/PagePet.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PagePet.cpp)

- `ClCompile` `PageUser.cpp` → [RanSource/GMTool/PageUser.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PageUser.cpp)

- `ClCompile` `PageVehicle.cpp` → [RanSource/GMTool/PageVehicle.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PageVehicle.cpp)

- `ClCompile` `PetEditPageBasic.cpp` → [RanSource/GMTool/PetEditPageBasic.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageBasic.cpp)

- `ClCompile` `PetEditPageInven.cpp` → [RanSource/GMTool/PetEditPageInven.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageInven.cpp)

- `ClCompile` `PetEditPageSkill.cpp` → [RanSource/GMTool/PetEditPageSkill.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkill.cpp)

- `ClCompile` `PetEditPageSkillSlot.cpp` → [RanSource/GMTool/PetEditPageSkillSlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp)

- `ClCompile` `PetEditTab.cpp` → [RanSource/GMTool/PetEditTab.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.cpp)

- `ClCompile` `SelColorDlg.cpp` → [RanSource/GMTool/SelColorDlg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp)

- `ClCompile` `SheetWithTab.cpp` → [RanSource/GMTool/SheetWithTab.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.cpp)

- `ClCompile` `stdafx.cpp` → [RanSource/GMTool/stdafx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.cpp)

- `ClCompile` `VehicleEditPageBasic.cpp` → [RanSource/GMTool/VehicleEditPageBasic.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp)

- `ClCompile` `VehicleEditPageColor.cpp` → [RanSource/GMTool/VehicleEditPageColor.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageColor.cpp)

- `ClCompile` `VehicleEditPageInven.cpp` → [RanSource/GMTool/VehicleEditPageInven.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp)

- `ClCompile` `VehicleEditTab.cpp` → [RanSource/GMTool/VehicleEditTab.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditTab.cpp)

- `ClInclude` `CharEditPageActivity.h` → [RanSource/GMTool/CharEditPageActivity.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageActivity.h)

- `ClInclude` `CharEditPageBasic.h` → [RanSource/GMTool/CharEditPageBasic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageBasic.h)

- `ClInclude` `CharEditPageCoolTime.h` → [RanSource/GMTool/CharEditPageCoolTime.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageCoolTime.h)

- `ClInclude` `CharEditPageInven.h` → [RanSource/GMTool/CharEditPageInven.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageInven.h)

- `ClInclude` `CharEditPageItemFood.h` → [RanSource/GMTool/CharEditPageItemFood.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageItemFood.h)

- `ClInclude` `CharEditPageLocker.h` → [RanSource/GMTool/CharEditPageLocker.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageLocker.h)

- `ClInclude` `CharEditPagePutOn.h` → [RanSource/GMTool/CharEditPagePutOn.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.h)

- `ClInclude` `CharEditPageQuest.h` → [RanSource/GMTool/CharEditPageQuest.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageQuest.h)

- `ClInclude` `CharEditPageSkills.h` → [RanSource/GMTool/CharEditPageSkills.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSkills.h)

- `ClInclude` `CharEditPageSlotAction.h` → [RanSource/GMTool/CharEditPageSlotAction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.h)

- `ClInclude` `CharEditPageSlotSkill.h` → [RanSource/GMTool/CharEditPageSlotSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.h)

- `ClInclude` `CharEditTab.h` → [RanSource/GMTool/CharEditTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditTab.h)

- `ClInclude` `DlgActivityEdit.h` → [RanSource/GMTool/DlgActivityEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.h)

- `ClInclude` `DlgActivityList.h` → [RanSource/GMTool/DlgActivityList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityList.h)

- `ClInclude` `DlgCharCopy.h` → [RanSource/GMTool/DlgCharCopy.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h)

- `ClInclude` `DlgCharEdit.h` → [RanSource/GMTool/DlgCharEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharEdit.h)

- `ClInclude` `DlgConfig.h` → [RanSource/GMTool/DlgConfig.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgConfig.h)

- `ClInclude` `DlgCrow.h` → [RanSource/GMTool/DlgCrow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCrow.h)

- `ClInclude` `DlgDatetime.h` → [RanSource/GMTool/DlgDatetime.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.h)

- `ClInclude` `DlgEquipmentLockAdd.h` → [RanSource/GMTool/DlgEquipmentLockAdd.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockAdd.h)

- `ClInclude` `DlgEquipmentLockEdit.h` → [RanSource/GMTool/DlgEquipmentLockEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.h)

- `ClInclude` `DlgInvenList.h` → [RanSource/GMTool/DlgInvenList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgInvenList.h)

- `ClInclude` `DlgItem.h` → [RanSource/GMTool/DlgItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgItem.h)

- `ClInclude` `DlgLockerGoldEdit.h` → [RanSource/GMTool/DlgLockerGoldEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.h)

- `ClInclude` `DlgLogin.h` → [RanSource/GMTool/DlgLogin.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLogin.h)

- `ClInclude` `DlgMap.h` → [RanSource/GMTool/DlgMap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgMap.h)

- `ClInclude` `DlgPetEdit.h` → [RanSource/GMTool/DlgPetEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.h)

- `ClInclude` `DlgPetSkillList.h` → [RanSource/GMTool/DlgPetSkillList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetSkillList.h)

- `ClInclude` `DlgPresetItem.h` → [RanSource/GMTool/DlgPresetItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetItem.h)

- `ClInclude` `DlgPresetItemEdit.h` → [RanSource/GMTool/DlgPresetItemEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetItemEdit.h)

- `ClInclude` `DlgPresetSkill.h` → [RanSource/GMTool/DlgPresetSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.h)

- `ClInclude` `DlgPresetSkillEdit.h` → [RanSource/GMTool/DlgPresetSkillEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkillEdit.h)

- `ClInclude` `DlgQuest.h` → [RanSource/GMTool/DlgQuest.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgQuest.h)

- `ClInclude` `DlgShopItemEdit.h` → [RanSource/GMTool/DlgShopItemEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.h)

- `ClInclude` `DlgShopItemList.h` → [RanSource/GMTool/DlgShopItemList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemList.h)

- `ClInclude` `DlgSItemCustomEdit.h` → [RanSource/GMTool/DlgSItemCustomEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.h)

- `ClInclude` `DlgSkill.h` → [RanSource/GMTool/DlgSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkill.h)

- `ClInclude` `DlgSkillAdd.h` → [RanSource/GMTool/DlgSkillAdd.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillAdd.h)

- `ClInclude` `DlgSkillLevelEdit.h` → [RanSource/GMTool/DlgSkillLevelEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillLevelEdit.h)

- `ClInclude` `DlgSkillList.h` → [RanSource/GMTool/DlgSkillList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.h)

- `ClInclude` `DlgUserCharacters.h` → [RanSource/GMTool/DlgUserCharacters.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h)

- `ClInclude` `DlgUserEdit.h` → [RanSource/GMTool/DlgUserEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserEdit.h)

- `ClInclude` `DlgUserItemBank.h` → [RanSource/GMTool/DlgUserItemBank.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.h)

- `ClInclude` `DlgUserLogLogin.h` → [RanSource/GMTool/DlgUserLogLogin.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserLogLogin.h)

- `ClInclude` `DlgUserNew.h` → [RanSource/GMTool/DlgUserNew.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserNew.h)

- `ClInclude` `DlgVehicleEdit.h` → [RanSource/GMTool/DlgVehicleEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h)

- `ClInclude` `GMTool.h` → [RanSource/GMTool/GMTool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.h)

- `ClInclude` `GMToolDlg.h` → [RanSource/GMTool/GMToolDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.h)

- `ClInclude` `GMToolTab.h` → [RanSource/GMTool/GMToolTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolTab.h)

- `ClInclude` `LockerPageItem1.h` → [RanSource/GMTool/LockerPageItem1.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/LockerPageItem1.h)

- `ClInclude` `LockerPageItem2.h` → [RanSource/GMTool/LockerPageItem2.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/LockerPageItem2.h)

- `ClInclude` `LockerPageItem3.h` → [RanSource/GMTool/LockerPageItem3.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/LockerPageItem3.h)

- `ClInclude` `LockerPageItem4.h` → [RanSource/GMTool/LockerPageItem4.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/LockerPageItem4.h)

- `ClInclude` `LockerPageItemP.h` → [RanSource/GMTool/LockerPageItemP.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/LockerPageItemP.h)

- `ClInclude` `LockerPageMain.h` → [RanSource/GMTool/LockerPageMain.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/LockerPageMain.h)

- `ClInclude` `LockerTab.h` → [RanSource/GMTool/LockerTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/LockerTab.h)

- `ClInclude` `Logic\GMToolConfig.h` → [RanSource/GMTool/Logic/GMToolConfig.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolConfig.h)

- `ClInclude` `Logic\GMToolData.h` → [RanSource/GMTool/Logic/GMToolData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h)

- `ClInclude` `Logic\GMToolGlobal.h` → [RanSource/GMTool/Logic/GMToolGlobal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolGlobal.h)

- `ClInclude` `Logic\GMToolLogs.h` → [RanSource/GMTool/Logic/GMToolLogs.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolLogs.h)

- `ClInclude` `Logic\GMToolOdbcBase.h` → [RanSource/GMTool/Logic/GMToolOdbcBase.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcBase.h)

- `ClInclude` `Logic\GMToolOdbcConn.h` → [RanSource/GMTool/Logic/GMToolOdbcConn.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcConn.h)

- `ClInclude` `Logic\GMToolOdbcHenv.h` → [RanSource/GMTool/Logic/GMToolOdbcHenv.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.h)

- `ClInclude` `Logic\GMToolPresetItem.h` → [RanSource/GMTool/Logic/GMToolPresetItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolPresetItem.h)

- `ClInclude` `Logic\GMToolPresetSkill.h` → [RanSource/GMTool/Logic/GMToolPresetSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolPresetSkill.h)

- `ClInclude` `Logic\GMToolShopData.h` → [RanSource/GMTool/Logic/GMToolShopData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolShopData.h)

- `ClInclude` `PageChar.h` → [RanSource/GMTool/PageChar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PageChar.h)

- `ClInclude` `PageEquipmentLock.h` → [RanSource/GMTool/PageEquipmentLock.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PageEquipmentLock.h)

- `ClInclude` `PageItemShop.h` → [RanSource/GMTool/PageItemShop.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PageItemShop.h)

- `ClInclude` `PageMain.h` → [RanSource/GMTool/PageMain.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PageMain.h)

- `ClInclude` `PagePet.h` → [RanSource/GMTool/PagePet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PagePet.h)

- `ClInclude` `PageUser.h` → [RanSource/GMTool/PageUser.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PageUser.h)

- `ClInclude` `PageVehicle.h` → [RanSource/GMTool/PageVehicle.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PageVehicle.h)

- `ClInclude` `PetEditPageBasic.h` → [RanSource/GMTool/PetEditPageBasic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageBasic.h)

- `ClInclude` `PetEditPageInven.h` → [RanSource/GMTool/PetEditPageInven.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageInven.h)

- `ClInclude` `PetEditPageSkill.h` → [RanSource/GMTool/PetEditPageSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkill.h)

- `ClInclude` `PetEditPageSkillSlot.h` → [RanSource/GMTool/PetEditPageSkillSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.h)

- `ClInclude` `PetEditTab.h` → [RanSource/GMTool/PetEditTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h)

- `ClInclude` `resource.h` → [RanSource/GMTool/resource.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/resource.h)

- `ClInclude` `SelColorDlg.h` → [RanSource/GMTool/SelColorDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.h)

- `ClInclude` `SheetWithTab.h` → [RanSource/GMTool/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.h)

- `ClInclude` `stdafx.h` → [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h)

- `ClInclude` `VehicleEditPageBasic.h` → [RanSource/GMTool/VehicleEditPageBasic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h)

- `ClInclude` `VehicleEditPageColor.h` → [RanSource/GMTool/VehicleEditPageColor.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageColor.h)

- `ClInclude` `VehicleEditPageInven.h` → [RanSource/GMTool/VehicleEditPageInven.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.h)

- `ClInclude` `VehicleEditTab.h` → [RanSource/GMTool/VehicleEditTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditTab.h)

- `ProjectReference` `..\BugTrap\BugTrap.vcxproj` → [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)

- `ProjectReference` `..\Lib_Engine\Lib_Engine.vcxproj` → [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)

- `ProjectReference` `..\Lib_Helper\Lib_Helper.vcxproj` → [RanSource/Lib_Helper/Lib_Helper.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Lib_Helper.vcxproj)

- `ProjectReference` `..\Lib_Network\Lib_Network.vcxproj` → [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)

- `ProjectReference` `..\Lib_ClientUI\Lib_ClientUI.vcxproj` → [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)

- `ProjectReference` `..\Lib_Client\Lib_Client.vcxproj` → [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
