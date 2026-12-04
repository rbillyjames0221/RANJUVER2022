# RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj

Source: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)


## Build settings by configuration


### PropertyGroup `(all)`
- `WindowsTargetPlatformVersion`: `10.0`

### PropertyGroup `"<string>"=="<string>"`
- `ConfigurationType`: `StaticLibrary`
- `PlatformToolset`: `v143`
- `CharacterSet`: `MultiByte`
- `UseOfMfc`: `Dynamic`

### PropertyGroup `"<string>"=="<string>"`
- `ConfigurationType`: `StaticLibrary`
- `PlatformToolset`: `v143`
- `WholeProgramOptimization`: `false`
- `CharacterSet`: `MultiByte`
- `UseOfMfc`: `Dynamic`

### PropertyGroup `"<string>"=="<string>"`
- `OutDir`: `..\_Bin\Data`
- `IntDir`: `$(SolutionDir)_Build\$(Configuration)\$(ProjectName)\`
- `TargetName`: `Lib_ClientUI`

### PropertyGroup `"<string>"=="<string>"`
- `OutDir`: `..\_Bin\Data`
- `IntDir`: `$(SolutionDir)_Build\$(Configuration)\$(ProjectName)\`
- `TargetName`: `RanClientUID`

### ItemDefinitionGroup `"<string>"=="<string>"`
- `PrecompiledHeader`: `Use`
- `Optimization`: `MaxSpeed`
- `PreprocessorDefinitions`: `WIN32;NDEBUG;_LIB;%(PreprocessorDefinitions)`
- `PrecompiledHeaderFile`: `stdafx.h`
- `AdditionalIncludeDirectories`: `./;./Interface;../Lib_Engine;../Lib_Engine/Common;../Lib_Engine/DxCommon;../Lib_Engine/DxCommon9;../Lib_Engine/DxEffect;../Lib_Engine/DxEffect/Char;../Lib_Engine/DxEffect/EffAni;../Lib_Engine/DxEffect/EffKeep;../Lib_Engine/DxEffect/EffProj;../Lib_Engine/DxEffect/Single;../Lib_Engine/DxFrame;../Lib_Engine/DxOctree;../Lib_Engine/Meshs;../Lib_Engine/DxSound;../Lib_Engine/G-Logic;../Lib_Engine/GUInterface;../Lib_Engine/Utils;../Lib_Helper;../Lib_Network;../Lib_Client;../Lib_Client/G-Logic;../Lib_Client/NpcTalk;../Tik/DXInclude;../Tik/DXLib;../Tik/Include;../Tik/Library;../Tik/TbbLib`
- `SubSystem`: `Windows`

### ItemDefinitionGroup `"<string>"=="<string>"`
- `PrecompiledHeader`: `Use`
- `Optimization`: `Disabled`
- `PreprocessorDefinitions`: `WIN32;_DEBUG;_LIB;%(PreprocessorDefinitions)`
- `PrecompiledHeaderFile`: `stdafx.h`
- `AdditionalIncludeDirectories`: `./;./Sources/ControlExUI;./Sources/InnerUI;./Sources/LoaderUI;./Sources/OuterUI;./Sources/TextUI;../Lib_Engine/Sources;../Lib_Engine/Sources/Common;../Lib_Engine/Sources/DxCommon;../Lib_Engine/Sources/DxCommon9;../Lib_Engine/Sources/DxEffect;../Lib_Engine/Sources/DxLand;../Lib_Engine/Sources/DxMeshs;../Lib_Engine/Sources/DxTools;../Lib_Engine/Sources/G-Logic;../Lib_EngineSound/Sources;../Lib_EngineSound/Sources/DxSound;../Lib_EngineSound/Sources/ogg;../Lib_EngineSound/Sources/vorbis;../Lib_EngineUI/Sources;../Lib_Helper/Sources;../Lib_Helper/Sources/ExLibs;../[Lib]__NetClient/Sources;../Lib_Network/Sources;../Lib_Client/Sources;../Lib_Client/Sources/DbAction;../Lib_Client/Sources/G-Logic;../Lib_Client/Sources/G-Logic/Client;../Lib_Client/Sources/G-Logic/Data;../Lib_Client/Sources/G-Logic/GLMsg;../Lib_Client/Sources/G-Logic/Npc;../Lib_Client/Sources/G-Logic/Quest;../Lib_Client/Sources/G-Logic/Server;../Dependency/common;../Dependency/directx;../Dependency/lzo;../Dependency/NetGlobal;../Dependency/tbblib/Include`
- `SubSystem`: `Windows`

### ItemGroup `(all)`
- `PrecompiledHeader`: `Create`
- `PrecompiledHeader`: `Create`


## Project membership and references


- `ProjectConfiguration` `Debug\|Win32`

- `ProjectConfiguration` `Release\|Win32`

- `ClInclude` `framework.h` — unresolved/generated/external

- `ClInclude` `Interface\ActivityItemList.h` → [RanSource/Lib_ClientUI/Interface/ActivityItemList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ActivityItemList.h)

- `ClInclude` `Interface\ActivityItemListSlot.h` → [RanSource/Lib_ClientUI/Interface/ActivityItemListSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ActivityItemListSlot.h)

- `ClInclude` `Interface\ActivityItemWindow.h` → [RanSource/Lib_ClientUI/Interface/ActivityItemWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ActivityItemWindow.h)

- `ClInclude` `Interface\ActivityPage.h` → [RanSource/Lib_ClientUI/Interface/ActivityPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ActivityPage.h)

- `ClInclude` `Interface\ActivityPageMain.h` → [RanSource/Lib_ClientUI/Interface/ActivityPageMain.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ActivityPageMain.h)

- `ClInclude` `Interface\ActivityPageMainSlot.h` → [RanSource/Lib_ClientUI/Interface/ActivityPageMainSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ActivityPageMainSlot.h)

- `ClInclude` `Interface\BasicAnimationBox.h` → [RanSource/Lib_ClientUI/Interface/BasicAnimationBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.h)

- `ClInclude` `Interface\BasicButton.h` → [RanSource/Lib_ClientUI/Interface/BasicButton.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicButton.h)

- `ClInclude` `Interface\BasicCarrat.h` → [RanSource/Lib_ClientUI/Interface/BasicCarrat.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicCarrat.h)

- `ClInclude` `Interface\BasicMiniBarGauge.h` → [RanSource/Lib_ClientUI/Interface/BasicMiniBarGauge.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicMiniBarGauge.h)

- `ClInclude` `Interface\BasicNewGameMenu.h` → [RanSource/Lib_ClientUI/Interface/BasicNewGameMenu.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicNewGameMenu.h)

- `ClInclude` `Interface\BasicProgressBar.h` → [RanSource/Lib_ClientUI/Interface/BasicProgressBar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicProgressBar.h)

- `ClInclude` `Interface\BasicScrollBar.h` → [RanSource/Lib_ClientUI/Interface/BasicScrollBar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicScrollBar.h)

- `ClInclude` `Interface\BasicScrollThumb.h` → [RanSource/Lib_ClientUI/Interface/BasicScrollThumb.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicScrollThumb.h)

- `ClInclude` `Interface\BasicScrollThumbFrame.h` → [RanSource/Lib_ClientUI/Interface/BasicScrollThumbFrame.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicScrollThumbFrame.h)

- `ClInclude` `Interface\BasicTextBox.h` → [RanSource/Lib_ClientUI/Interface/BasicTextBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBox.h)

- `ClInclude` `Interface\BasicTree.h` → [RanSource/Lib_ClientUI/Interface/BasicTree.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTree.h)

- `ClInclude` `Interface\BasicTreeNode.h` → [RanSource/Lib_ClientUI/Interface/BasicTreeNode.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h)

- `ClInclude` `Interface\BasicVarTextBoxItemLink.h` → [RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.h)

- `ClInclude` `Interface\BikeColorSelect.h` → [RanSource/Lib_ClientUI/Interface/BikeColorSelect.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BikeColorSelect.h)

- `ClInclude` `Interface\BikeColorSelectSlot.h` → [RanSource/Lib_ClientUI/Interface/BikeColorSelectSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BikeColorSelectSlot.h)

- `ClInclude` `Interface\BikeColorWindow.h` → [RanSource/Lib_ClientUI/Interface/BikeColorWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BikeColorWindow.h)

- `ClInclude` `Interface\CarColorSelectSlot.h` → [RanSource/Lib_ClientUI/Interface/CarColorSelectSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CarColorSelectSlot.h)

- `ClInclude` `Interface\CarColorWindow.h` → [RanSource/Lib_ClientUI/Interface/CarColorWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CarColorWindow.h)

- `ClInclude` `Interface\CdmRankingDisplaySlot.h` → [RanSource/Lib_ClientUI/Interface/CdmRankingDisplaySlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CdmRankingDisplaySlot.h)

- `ClInclude` `Interface\ChangeScaleWindow.h` → [RanSource/Lib_ClientUI/Interface/ChangeScaleWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ChangeScaleWindow.h)

- `ClInclude` `Interface\ChangeSchoolWindow.h` → [RanSource/Lib_ClientUI/Interface/ChangeSchoolWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ChangeSchoolWindow.h)

- `ClInclude` `Interface\CharacterCreateInfo.h` → [RanSource/Lib_ClientUI/Interface/CharacterCreateInfo.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterCreateInfo.h)

- `ClInclude` `Interface\CharacterCreateInfoClass.h` → [RanSource/Lib_ClientUI/Interface/CharacterCreateInfoClass.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterCreateInfoClass.h)

- `ClInclude` `Interface\CharacterCreateInfoSchool.h` → [RanSource/Lib_ClientUI/Interface/CharacterCreateInfoSchool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterCreateInfoSchool.h)

- `ClInclude` `Interface\CharacterCreateInfoSex.h` → [RanSource/Lib_ClientUI/Interface/CharacterCreateInfoSex.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterCreateInfoSex.h)

- `ClInclude` `Interface\CharacterCreatePage.h` → [RanSource/Lib_ClientUI/Interface/CharacterCreatePage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterCreatePage.h)

- `ClInclude` `Interface\CharacterCreatePageSet.h` → [RanSource/Lib_ClientUI/Interface/CharacterCreatePageSet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterCreatePageSet.h)

- `ClInclude` `Interface\CharacterCreatePageStyle.h` → [RanSource/Lib_ClientUI/Interface/CharacterCreatePageStyle.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterCreatePageStyle.h)

- `ClInclude` `Interface\CharacterCreateRotate.h` → [RanSource/Lib_ClientUI/Interface/CharacterCreateRotate.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterCreateRotate.h)

- `ClInclude` `Interface\CharacterInfoViewPageStats.h` → [RanSource/Lib_ClientUI/Interface/CharacterInfoViewPageStats.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterInfoViewPageStats.h)

- `ClInclude` `Interface\CharacterInfoViewPageStatsMark.h` → [RanSource/Lib_ClientUI/Interface/CharacterInfoViewPageStatsMark.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterInfoViewPageStatsMark.h)

- `ClInclude` `Interface\CharacterInfoViewPageStatsRender.h` → [RanSource/Lib_ClientUI/Interface/CharacterInfoViewPageStatsRender.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterInfoViewPageStatsRender.h)

- `ClInclude` `Interface\CharacterInfoViewWindow.h` → [RanSource/Lib_ClientUI/Interface/CharacterInfoViewWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterInfoViewWindow.h)

- `ClInclude` `Interface\CharacterWindow.h` → [RanSource/Lib_ClientUI/Interface/CharacterWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow.h)

- `ClInclude` `Interface\CharacterWindow\ItemImageCharWear.h` → [RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h)

- `ClInclude` `Interface\CompetitionNotifyButton.h` → [RanSource/Lib_ClientUI/Interface/CompetitionNotifyButton.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CompetitionNotifyButton.h)

- `ClInclude` `Interface\CompetitionNotifyButtonAlarm.h` → [RanSource/Lib_ClientUI/Interface/CompetitionNotifyButtonAlarm.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CompetitionNotifyButtonAlarm.h)

- `ClInclude` `Interface\CompetitionWindow.h` → [RanSource/Lib_ClientUI/Interface/CompetitionWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CompetitionWindow.h)

- `ClInclude` `Interface\CrowTargetInfo.h` → [RanSource/Lib_ClientUI/Interface/CrowTargetInfo.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CrowTargetInfo.h)

- `ClInclude` `Interface\CrowTargetInfoNpc.h` → [RanSource/Lib_ClientUI/Interface/CrowTargetInfoNpc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CrowTargetInfoNpc.h)

- `ClInclude` `Interface\CrowTargetInfoPlayer.h` → [RanSource/Lib_ClientUI/Interface/CrowTargetInfoPlayer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CrowTargetInfoPlayer.h)

- `ClInclude` `Interface\EquipmentLockEnableWindow.h` → [RanSource/Lib_ClientUI/Interface/EquipmentLockEnableWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/EquipmentLockEnableWindow.h)

- `ClInclude` `Interface\EquipmentLockInputWindow.h` → [RanSource/Lib_ClientUI/Interface/EquipmentLockInputWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/EquipmentLockInputWindow.h)

- `ClInclude` `Interface\EquipmentLockRecoverWindow.h` → [RanSource/Lib_ClientUI/Interface/EquipmentLockRecoverWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/EquipmentLockRecoverWindow.h)

- `ClInclude` `Interface\ExtraNotice.h` → [RanSource/Lib_ClientUI/Interface/ExtraNotice.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ExtraNotice.h)

- `ClInclude` `Interface\FItemFactTimeDisplay.h` → [RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h)

- `ClInclude` `Interface\GambleBox.h` → [RanSource/Lib_ClientUI/Interface/GambleBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GambleBox.h)

- `ClInclude` `Interface\GameStats.h` → [RanSource/Lib_ClientUI/Interface/GameStats.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GameStats.h)

- `ClInclude` `Interface\HelpDataMan.h` → [RanSource/Lib_ClientUI/Interface/HelpDataMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HelpDataMan.h)

- `ClInclude` `Interface\InfoBoxContents.h` → [RanSource/Lib_ClientUI/Interface/InfoBoxContents.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InfoBoxContents.h)

- `ClInclude` `Interface\InventoryPageWear.h` → [RanSource/Lib_ClientUI/Interface/InventoryPageWear.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InventoryPageWear.h)

- `ClInclude` `Interface\InventoryPageWearEx.h` → [RanSource/Lib_ClientUI/Interface/InventoryPageWearEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InventoryPageWearEx.h)

- `ClInclude` `Interface\ItemColorSelectSlot.h` → [RanSource/Lib_ClientUI/Interface/ItemColorSelectSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemColorSelectSlot.h)

- `ClInclude` `Interface\ItemColorWindow.h` → [RanSource/Lib_ClientUI/Interface/ItemColorWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemColorWindow.h)

- `ClInclude` `Interface\ItemPreviewWindow.h` → [RanSource/Lib_ClientUI/Interface/ItemPreviewWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemPreviewWindow.h)

- `ClInclude` `Interface\ItemPreviewWindowRender.h` → [RanSource/Lib_ClientUI/Interface/ItemPreviewWindowRender.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemPreviewWindowRender.h)

- `ClInclude` `Interface\ItemRebuildOption.h` → [RanSource/Lib_ClientUI/Interface/ItemRebuildOption.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemRebuildOption.h)

- `ClInclude` `Interface\ItemRebuild\ItemRebuild.h` → [RanSource/Lib_ClientUI/Interface/ItemRebuild/ItemRebuild.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemRebuild/ItemRebuild.h)

- `ClInclude` `Interface\ItemRebuild\ItemRebuildOption.h` → [RanSource/Lib_ClientUI/Interface/ItemRebuild/ItemRebuildOption.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemRebuild/ItemRebuildOption.h)

- `ClInclude` `Interface\ItemShopButton.h` → [RanSource/Lib_ClientUI/Interface/ItemShopButton.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemShopButton.h)

- `ClInclude` `Interface\ItemTransferInventoryPage.h` → [RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.h)

- `ClInclude` `Interface\ItemTransferInventoryWindow.h` → [RanSource/Lib_ClientUI/Interface/ItemTransferInventoryWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryWindow.h)

- `ClInclude` `Interface\ItemTransferWindow.h` → [RanSource/Lib_ClientUI/Interface/ItemTransferWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferWindow.h)

- `ClInclude` `Interface\LobbyTitle.h` → [RanSource/Lib_ClientUI/Interface/LobbyTitle.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LobbyTitle.h)

- `ClInclude` `Interface\ModernQuestInfoDone.h` → [RanSource/Lib_ClientUI/Interface/ModernQuestInfoDone.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoDone.h)

- `ClInclude` `Interface\ModernQuestInfoProg.h` → [RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h)

- `ClInclude` `Interface\ModernQuestListDone.h` → [RanSource/Lib_ClientUI/Interface/ModernQuestListDone.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestListDone.h)

- `ClInclude` `Interface\ModernQuestListProg.h` → [RanSource/Lib_ClientUI/Interface/ModernQuestListProg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestListProg.h)

- `ClInclude` `Interface\ModernQuestWindow.h` → [RanSource/Lib_ClientUI/Interface/ModernQuestWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestWindow.h)

- `ClInclude` `Interface\MultiModeButton.h` → [RanSource/Lib_ClientUI/Interface/MultiModeButton.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.h)

- `ClInclude` `Interface\MultiModeButtonImage.h` → [RanSource/Lib_ClientUI/Interface/MultiModeButtonImage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButtonImage.h)

- `ClInclude` `Interface\NPCItemExchangeSlot.h` → [RanSource/Lib_ClientUI/Interface/NPCItemExchangeSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCItemExchangeSlot.h)

- `ClInclude` `Interface\NPCItemExchangeWindow.h` → [RanSource/Lib_ClientUI/Interface/NPCItemExchangeWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCItemExchangeWindow.h)

- `ClInclude` `Interface\NPCShopItemSlot.h` → [RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.h)

- `ClInclude` `Interface\NPCShopWindow.h` → [RanSource/Lib_ClientUI/Interface/NPCShopWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopWindow.h)

- `ClInclude` `Interface\PassengerIcon.h` → [RanSource/Lib_ClientUI/Interface/PassengerIcon.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PassengerIcon.h)

- `ClInclude` `Interface\PetQuickSkillSlot2.h` → [RanSource/Lib_ClientUI/Interface/PetQuickSkillSlot2.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetQuickSkillSlot2.h)

- `ClInclude` `Interface\PetSkillInfoDisplay.h` → [RanSource/Lib_ClientUI/Interface/PetSkillInfoDisplay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetSkillInfoDisplay.h)

- `ClInclude` `Interface\PetSkillInfoDisplay2.h` → [RanSource/Lib_ClientUI/Interface/PetSkillInfoDisplay2.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetSkillInfoDisplay2.h)

- `ClInclude` `Interface\PetStatus.h` → [RanSource/Lib_ClientUI/Interface/PetStatus.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetStatus.h)

- `ClInclude` `Interface\PetWindowRender.h` → [RanSource/Lib_ClientUI/Interface/PetWindowRender.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetWindowRender.h)

- `ClInclude` `Interface\PKComboDisplay.h` → [RanSource/Lib_ClientUI/Interface/PKComboDisplay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PKComboDisplay.h)

- `ClInclude` `Interface\PKComboType.h` → [RanSource/Lib_ClientUI/Interface/PKComboType.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PKComboType.h)

- `ClInclude` `Interface\PKRankNotification.h` → [RanSource/Lib_ClientUI/Interface/PKRankNotification.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PKRankNotification.h)

- `ClInclude` `Interface\PKRankNotificationInfo.h` → [RanSource/Lib_ClientUI/Interface/PKRankNotificationInfo.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PKRankNotificationInfo.h)

- `ClInclude` `Interface\ProcessListChar.h` → [RanSource/Lib_ClientUI/Interface/ProcessListChar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ProcessListChar.h)

- `ClInclude` `Interface\ProcessListDisplay.h` → [RanSource/Lib_ClientUI/Interface/ProcessListDisplay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ProcessListDisplay.h)

- `ClInclude` `Interface\ProcessListProc.h` → [RanSource/Lib_ClientUI/Interface/ProcessListProc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ProcessListProc.h)

- `ClInclude` `Interface\ProductButton.h` → [RanSource/Lib_ClientUI/Interface/ProductButton.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ProductButton.h)

- `ClInclude` `Interface\ProductWindow.h` → [RanSource/Lib_ClientUI/Interface/ProductWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ProductWindow.h)

- `ClInclude` `Interface\ProductWindowList.h` → [RanSource/Lib_ClientUI/Interface/ProductWindowList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ProductWindowList.h)

- `ClInclude` `Interface\ProductWindowProduct.h` → [RanSource/Lib_ClientUI/Interface/ProductWindowProduct.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ProductWindowProduct.h)

- `ClInclude` `Interface\ProductWindowType.h` → [RanSource/Lib_ClientUI/Interface/ProductWindowType.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ProductWindowType.h)

- `ClInclude` `Interface\ProductWindowTypeBase.h` → [RanSource/Lib_ClientUI/Interface/ProductWindowTypeBase.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ProductWindowTypeBase.h)

- `ClInclude` `Interface\PVPCaptureTheFlagBattleNotice.h` → [RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagBattleNotice.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagBattleNotice.h)

- `ClInclude` `Interface\PVPCaptureTheFlagHoldIcon.h` → [RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagHoldIcon.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagHoldIcon.h)

- `ClInclude` `Interface\PVPCaptureTheFlagPage.h` → [RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.h)

- `ClInclude` `Interface\PVPCaptureTheFlagPageBattle.h` → [RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPageBattle.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPageBattle.h)

- `ClInclude` `Interface\PVPCaptureTheFlagPageHistory.h` → [RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPageHistory.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPageHistory.h)

- `ClInclude` `Interface\PVPCaptureTheFlagRankingPage.h` → [RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.h)

- `ClInclude` `Interface\PVPCaptureTheFlagRankingPageSlot.h` → [RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPageSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPageSlot.h)

- `ClInclude` `Interface\PVPCaptureTheFlagRankings.h` → [RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankings.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankings.h)

- `ClInclude` `Interface\PVPCaptureTheFlagRebirthDialogue.h` → [RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRebirthDialogue.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRebirthDialogue.h)

- `ClInclude` `Interface\PVPCaptureTheFlagScore.h` → [RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagScore.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagScore.h)

- `ClInclude` `Interface\PVPCaptureTheFlagTopRankings.h` → [RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagTopRankings.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagTopRankings.h)

- `ClInclude` `Interface\PVPCaptureTheFlagTopRankingsSlot.h` → [RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagTopRankingsSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagTopRankingsSlot.h)

- `ClInclude` `Interface\PVPSchoolWarsBattleNotice.h` → [RanSource/Lib_ClientUI/Interface/PVPSchoolWarsBattleNotice.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsBattleNotice.h)

- `ClInclude` `Interface\PVPSchoolWarsPage.h` → [RanSource/Lib_ClientUI/Interface/PVPSchoolWarsPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsPage.h)

- `ClInclude` `Interface\PVPSchoolWarsPageBattle.h` → [RanSource/Lib_ClientUI/Interface/PVPSchoolWarsPageBattle.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsPageBattle.h)

- `ClInclude` `Interface\PVPSchoolWarsPageHistory.h` → [RanSource/Lib_ClientUI/Interface/PVPSchoolWarsPageHistory.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsPageHistory.h)

- `ClInclude` `Interface\PVPSchoolWarsRankingPage.h` → [RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.h)

- `ClInclude` `Interface\PVPSchoolWarsRankingPageSlot.h` → [RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPageSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPageSlot.h)

- `ClInclude` `Interface\PVPSchoolWarsRankings.h` → [RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankings.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankings.h)

- `ClInclude` `Interface\PVPSchoolWarsRebirthDialogue.h` → [RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRebirthDialogue.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRebirthDialogue.h)

- `ClInclude` `Interface\PVPSchoolWarsScore.h` → [RanSource/Lib_ClientUI/Interface/PVPSchoolWarsScore.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsScore.h)

- `ClInclude` `Interface\PVPSchoolWarsTopRankings.h` → [RanSource/Lib_ClientUI/Interface/PVPSchoolWarsTopRankings.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsTopRankings.h)

- `ClInclude` `Interface\PVPSchoolWarsTopRankingsSlot.h` → [RanSource/Lib_ClientUI/Interface/PVPSchoolWarsTopRankingsSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsTopRankingsSlot.h)

- `ClInclude` `Interface\PVPTyranny2CaptureNotice.h` → [RanSource/Lib_ClientUI/Interface/PVPTyranny2CaptureNotice.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyranny2CaptureNotice.h)

- `ClInclude` `Interface\PVPTyrannyBattleNotice.h` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyBattleNotice.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyBattleNotice.h)

- `ClInclude` `Interface\PVPTyrannyCaptureNotice.h` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyCaptureNotice.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyCaptureNotice.h)

- `ClInclude` `Interface\PVPTyrannyPage.h` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyPage.h)

- `ClInclude` `Interface\PVPTyrannyPageBattle.h` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyPageBattle.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyPageBattle.h)

- `ClInclude` `Interface\PVPTyrannyPageHistory.h` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyPageHistory.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyPageHistory.h)

- `ClInclude` `Interface\PVPTyrannyPageHistoryBuff.h` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyPageHistoryBuff.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyPageHistoryBuff.h)

- `ClInclude` `Interface\PVPTyrannyRankingPage.h` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyRankingPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankingPage.h)

- `ClInclude` `Interface\PVPTyrannyRankingPageSlot.h` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyRankingPageSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankingPageSlot.h)

- `ClInclude` `Interface\PVPTyrannyRankings.h` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.h)

- `ClInclude` `Interface\PVPTyrannyRebirthDialogue.h` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyRebirthDialogue.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRebirthDialogue.h)

- `ClInclude` `Interface\PVPTyrannyTopRankings.h` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyTopRankings.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTopRankings.h)

- `ClInclude` `Interface\PVPTyrannyTopRankingsSlot.h` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyTopRankingsSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTopRankingsSlot.h)

- `ClInclude` `Interface\PVPTyrannyTowerCapture.h` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h)

- `ClInclude` `Interface\PVPTyrannyTowerProgress.h` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerProgress.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerProgress.h)

- `ClInclude` `Interface\QBoxButtonIcon.h` → [RanSource/Lib_ClientUI/Interface/QBoxButtonIcon.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/QBoxButtonIcon.h)

- `ClInclude` `Interface\RegisterPage.h` → [RanSource/Lib_ClientUI/Interface/RegisterPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RegisterPage.h)

- `ClInclude` `Interface\SelectCharacterButton.h` → [RanSource/Lib_ClientUI/Interface/SelectCharacterButton.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SelectCharacterButton.h)

- `ClInclude` `Interface\SelectCharacterInfoPage.h` → [RanSource/Lib_ClientUI/Interface/SelectCharacterInfoPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SelectCharacterInfoPage.h)

- `ClInclude` `Interface\SelectCharacterList.h` → [RanSource/Lib_ClientUI/Interface/SelectCharacterList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SelectCharacterList.h)

- `ClInclude` `Interface\SelectCharacterListItem.h` → [RanSource/Lib_ClientUI/Interface/SelectCharacterListItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SelectCharacterListItem.h)

- `ClInclude` `Interface\SelectCharacterPage.h` → [RanSource/Lib_ClientUI/Interface/SelectCharacterPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SelectCharacterPage.h)

- `ClInclude` `Interface\SelectChinaAreaPage.h` → [RanSource/Lib_ClientUI/Interface/SelectChinaAreaPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SelectChinaAreaPage.h)

- `ClInclude` `Interface\SelectServerChannel.h` → [RanSource/Lib_ClientUI/Interface/SelectServerChannel.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SelectServerChannel.h)

- `ClInclude` `Interface\SelectServerPage.h` → [RanSource/Lib_ClientUI/Interface/SelectServerPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SelectServerPage.h)

- `ClInclude` `Interface\StudentRecordButton.h` → [RanSource/Lib_ClientUI/Interface/StudentRecordButton.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/StudentRecordButton.h)

- `ClInclude` `Interface\StudentRecordWindow.h` → [RanSource/Lib_ClientUI/Interface/StudentRecordWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/StudentRecordWindow.h)

- `ClInclude` `Interface\SystemBuffTimeDisplay.h` → [RanSource/Lib_ClientUI/Interface/SystemBuffTimeDisplay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SystemBuffTimeDisplay.h)

- `ClInclude` `Interface\TargetInfoDisplayNpc.h` → [RanSource/Lib_ClientUI/Interface/TargetInfoDisplayNpc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/TargetInfoDisplayNpc.h)

- `ClInclude` `Interface\TargetInfoDisplayPlayer.h` → [RanSource/Lib_ClientUI/Interface/TargetInfoDisplayPlayer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/TargetInfoDisplayPlayer.h)

- `ClInclude` `Interface\UIEditBox.h` → [RanSource/Lib_ClientUI/Interface/UIEditBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h)

- `ClInclude` `Interface\UIEditBoxMan.h` → [RanSource/Lib_ClientUI/Interface/UIEditBoxMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBoxMan.h)

- `ClInclude` `Interface\UIModal.h` → [RanSource/Lib_ClientUI/Interface/UIModal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIModal.h)

- `ClInclude` `Interface\UIMultiEditBox.h` → [RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h)

- `ClInclude` `Interface\UIWindow.h` → [RanSource/Lib_ClientUI/Interface/UIWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIWindow.h)

- `ClInclude` `Interface\UIWindowBody.h` → [RanSource/Lib_ClientUI/Interface/UIWindowBody.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIWindowBody.h)

- `ClInclude` `Interface\UIWindowTitle.h` → [RanSource/Lib_ClientUI/Interface/UIWindowTitle.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIWindowTitle.h)

- `ClInclude` `Interface\VehicleBoosterDisplay.h` → [RanSource/Lib_ClientUI/Interface/VehicleBoosterDisplay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VehicleBoosterDisplay.h)

- `ClInclude` `Interface\VehicleStatus.h` → [RanSource/Lib_ClientUI/Interface/VehicleStatus.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VehicleStatus.h)

- `ClInclude` `Interface\VehicleWindowRender.h` → [RanSource/Lib_ClientUI/Interface/VehicleWindowRender.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VehicleWindowRender.h)

- `ClInclude` `stdafx.h` → [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h)

- `ClInclude` `Interface\BasicComboBox.h` → [RanSource/Lib_ClientUI/Interface/BasicComboBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicComboBox.h)

- `ClInclude` `Interface\BasicComboBoxRollOver.h` → [RanSource/Lib_ClientUI/Interface/BasicComboBoxRollOver.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicComboBoxRollOver.h)

- `ClInclude` `Interface\BasicLineBox.h` → [RanSource/Lib_ClientUI/Interface/BasicLineBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicLineBox.h)

- `ClInclude` `Interface\BasicLineBoxButton.h` → [RanSource/Lib_ClientUI/Interface/BasicLineBoxButton.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicLineBoxButton.h)

- `ClInclude` `Interface\BasicLineBoxEx.h` → [RanSource/Lib_ClientUI/Interface/BasicLineBoxEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicLineBoxEx.h)

- `ClInclude` `Interface\BasicTextBoxEx.h` → [RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.h)

- `ClInclude` `Interface\BasicTextButton.h` → [RanSource/Lib_ClientUI/Interface/BasicTextButton.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextButton.h)

- `ClInclude` `Interface\BasicTextButtonImage.h` → [RanSource/Lib_ClientUI/Interface/BasicTextButtonImage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextButtonImage.h)

- `ClInclude` `Interface\BasicTreeEx.h` → [RanSource/Lib_ClientUI/Interface/BasicTreeEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeEx.h)

- `ClInclude` `Interface\BasicVarTextBox.h` → [RanSource/Lib_ClientUI/Interface/BasicVarTextBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.h)

- `ClInclude` `Interface\ModalWindow.h` → [RanSource/Lib_ClientUI/Interface/ModalWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModalWindow.h)

- `ClInclude` `Interface\UIOuterWindow.h` → [RanSource/Lib_ClientUI/Interface/UIOuterWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIOuterWindow.h)

- `ClInclude` `Interface\UIWindowEx.h` → [RanSource/Lib_ClientUI/Interface/UIWindowEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIWindowEx.h)

- `ClInclude` `Interface\AcademyConftDisplay.h` → [RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.h)

- `ClInclude` `Interface\AdminMessageDisplay.h` → [RanSource/Lib_ClientUI/Interface/AdminMessageDisplay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AdminMessageDisplay.h)

- `ClInclude` `Interface\AttendanceBookWindow.h` → [RanSource/Lib_ClientUI/Interface/AttendanceBookWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AttendanceBookWindow.h)

- `ClInclude` `Interface\AudioOption.h` → [RanSource/Lib_ClientUI/Interface/AudioOption.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AudioOption.h)

- `ClInclude` `Interface\BasicChat.h` → [RanSource/Lib_ClientUI/Interface/BasicChat.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChat.h)

- `ClInclude` `Interface\BasicChatLeftBar.h` → [RanSource/Lib_ClientUI/Interface/BasicChatLeftBar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatLeftBar.h)

- `ClInclude` `Interface\BasicChatRightBody.h` → [RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h)

- `ClInclude` `Interface\BasicEscMenu.h` → [RanSource/Lib_ClientUI/Interface/BasicEscMenu.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicEscMenu.h)

- `ClInclude` `Interface\BasicGameMenu.h` → [RanSource/Lib_ClientUI/Interface/BasicGameMenu.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicGameMenu.h)

- `ClInclude` `Interface\BasicHWOptionWindow.h` → [RanSource/Lib_ClientUI/Interface/BasicHWOptionWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicHWOptionWindow.h)

- `ClInclude` `Interface\BasicInfoView.h` → [RanSource/Lib_ClientUI/Interface/BasicInfoView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicInfoView.h)

- `ClInclude` `Interface\BasicLevelDisplay.h` → [RanSource/Lib_ClientUI/Interface/BasicLevelDisplay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicLevelDisplay.h)

- `ClInclude` `Interface\BasicPotionTray.h` → [RanSource/Lib_ClientUI/Interface/BasicPotionTray.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicPotionTray.h)

- `ClInclude` `Interface\BasicQuickPotionSlot.h` → [RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h)

- `ClInclude` `Interface\BasicQuickPotionSlotEx.h` → [RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlotEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlotEx.h)

- `ClInclude` `Interface\BasicQuickSkillSlot.h` → [RanSource/Lib_ClientUI/Interface/BasicQuickSkillSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickSkillSlot.h)

- `ClInclude` `Interface\BasicQuickSkillSlotEx.h` → [RanSource/Lib_ClientUI/Interface/BasicQuickSkillSlotEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickSkillSlotEx.h)

- `ClInclude` `Interface\BasicScrollBarEx.h` → [RanSource/Lib_ClientUI/Interface/BasicScrollBarEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicScrollBarEx.h)

- `ClInclude` `Interface\BasicSkillTray.h` → [RanSource/Lib_ClientUI/Interface/BasicSkillTray.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicSkillTray.h)

- `ClInclude` `Interface\BlockProgramAlarm.h` → [RanSource/Lib_ClientUI/Interface/BlockProgramAlarm.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BlockProgramAlarm.h)

- `ClInclude` `Interface\BonusTimeDisplay.h` → [RanSource/Lib_ClientUI/Interface/BonusTimeDisplay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BonusTimeDisplay.h)

- `ClInclude` `Interface\BonusTimeGauge.h` → [RanSource/Lib_ClientUI/Interface/BonusTimeGauge.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BonusTimeGauge.h)

- `ClInclude` `Interface\BonusTimeType.h` → [RanSource/Lib_ClientUI/Interface/BonusTimeType.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BonusTimeType.h)

- `ClInclude` `Interface\BusWindow.h` → [RanSource/Lib_ClientUI/Interface/BusWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BusWindow.h)

- `ClInclude` `Interface\Calendar.h` → [RanSource/Lib_ClientUI/Interface/Calendar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/Calendar.h)

- `ClInclude` `Interface\CdmRankingDisplay.h` → [RanSource/Lib_ClientUI/Interface/CdmRankingDisplay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CdmRankingDisplay.h)

- `ClInclude` `Interface\ChatMacroWindow.h` → [RanSource/Lib_ClientUI/Interface/ChatMacroWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ChatMacroWindow.h)

- `ClInclude` `Interface\ChatShowFlag.h` → [RanSource/Lib_ClientUI/Interface/ChatShowFlag.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ChatShowFlag.h)

- `ClInclude` `Interface\ClubAnnounce.h` → [RanSource/Lib_ClientUI/Interface/ClubAnnounce.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ClubAnnounce.h)

- `ClInclude` `Interface\ClubBattle.h` → [RanSource/Lib_ClientUI/Interface/ClubBattle.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ClubBattle.h)

- `ClInclude` `Interface\ClubBattleModalWindow.h` → [RanSource/Lib_ClientUI/Interface/ClubBattleModalWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ClubBattleModalWindow.h)

- `ClInclude` `Interface\ClubMake.h` → [RanSource/Lib_ClientUI/Interface/ClubMake.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ClubMake.h)

- `ClInclude` `Interface\ClubMember.h` → [RanSource/Lib_ClientUI/Interface/ClubMember.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ClubMember.h)

- `ClInclude` `Interface\ClubUnion.h` → [RanSource/Lib_ClientUI/Interface/ClubUnion.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ClubUnion.h)

- `ClInclude` `Interface\ClubWindow.h` → [RanSource/Lib_ClientUI/Interface/ClubWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ClubWindow.h)

- `ClInclude` `Interface\ConftConfirm.h` → [RanSource/Lib_ClientUI/Interface/ConftConfirm.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ConftConfirm.h)

- `ClInclude` `Interface\ConftDisplayMan.h` → [RanSource/Lib_ClientUI/Interface/ConftDisplayMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ConftDisplayMan.h)

- `ClInclude` `Interface\ConftModalWindow.h` → [RanSource/Lib_ClientUI/Interface/ConftModalWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ConftModalWindow.h)

- `ClInclude` `Interface\CountMsg.h` → [RanSource/Lib_ClientUI/Interface/CountMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CountMsg.h)

- `ClInclude` `Interface\DamageDisplay.h` → [RanSource/Lib_ClientUI/Interface/DamageDisplay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/DamageDisplay.h)

- `ClInclude` `Interface\DamageDisplayMan.h` → [RanSource/Lib_ClientUI/Interface/DamageDisplayMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/DamageDisplayMan.h)

- `ClInclude` `Interface\DayBox.h` → [RanSource/Lib_ClientUI/Interface/DayBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/DayBox.h)

- `ClInclude` `Interface\DialogueWindow.h` → [RanSource/Lib_ClientUI/Interface/DialogueWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/DialogueWindow.h)

- `ClInclude` `Interface\EscMenuOpen.h` → [RanSource/Lib_ClientUI/Interface/EscMenuOpen.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/EscMenuOpen.h)

- `ClInclude` `Interface\FaceStyleCard.h` → [RanSource/Lib_ClientUI/Interface/FaceStyleCard.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FaceStyleCard.h)

- `ClInclude` `Interface\FriendWindow.h` → [RanSource/Lib_ClientUI/Interface/FriendWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindow.h)

- `ClInclude` `Interface\FriendWindowBlockPage.h` → [RanSource/Lib_ClientUI/Interface/FriendWindowBlockPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowBlockPage.h)

- `ClInclude` `Interface\FriendWindowNormalPage.h` → [RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h)

- `ClInclude` `Interface\GambleAgainBox.h` → [RanSource/Lib_ClientUI/Interface/GambleAgainBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GambleAgainBox.h)

- `ClInclude` `Interface\GambleAnimationBox.h` → [RanSource/Lib_ClientUI/Interface/GambleAnimationBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GambleAnimationBox.h)

- `ClInclude` `Interface\GambleResultBox.h` → [RanSource/Lib_ClientUI/Interface/GambleResultBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GambleResultBox.h)

- `ClInclude` `Interface\GambleResultEvenBox.h` → [RanSource/Lib_ClientUI/Interface/GambleResultEvenBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GambleResultEvenBox.h)

- `ClInclude` `Interface\GambleResultOddBox.h` → [RanSource/Lib_ClientUI/Interface/GambleResultOddBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GambleResultOddBox.h)

- `ClInclude` `Interface\GambleSelectBox.h` → [RanSource/Lib_ClientUI/Interface/GambleSelectBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GambleSelectBox.h)

- `ClInclude` `Interface\GamePlayOption.h` → [RanSource/Lib_ClientUI/Interface/GamePlayOption.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GamePlayOption.h)

- `ClInclude` `Interface\GarbageInventoryPage.h` → [RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.h)

- `ClInclude` `Interface\GarbageInventoryWindow.h` → [RanSource/Lib_ClientUI/Interface/GarbageInventoryWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryWindow.h)

- `ClInclude` `Interface\GatherGauge.h` → [RanSource/Lib_ClientUI/Interface/GatherGauge.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.h)

- `ClInclude` `Interface\GenderChangeWindow.h` → [RanSource/Lib_ClientUI/Interface/GenderChangeWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GenderChangeWindow.h)

- `ClInclude` `Interface\HairColorCard.h` → [RanSource/Lib_ClientUI/Interface/HairColorCard.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HairColorCard.h)

- `ClInclude` `Interface\HairStyleCard.h` → [RanSource/Lib_ClientUI/Interface/HairStyleCard.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HairStyleCard.h)

- `ClInclude` `Interface\HeadChatDisplay.h` → [RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h)

- `ClInclude` `Interface\HeadChatDisplayMan.h` → [RanSource/Lib_ClientUI/Interface/HeadChatDisplayMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplayMan.h)

- `ClInclude` `Interface\HelpWindow.h` → [RanSource/Lib_ClientUI/Interface/HelpWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HelpWindow.h)

- `ClInclude` `Interface\HelpWindowWeb.h` → [RanSource/Lib_ClientUI/Interface/HelpWindowWeb.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HelpWindowWeb.h)

- `ClInclude` `Interface\InBoxWindow.h` → [RanSource/Lib_ClientUI/Interface/InBoxWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InBoxWindow.h)

- `ClInclude` `Interface\InnerInterface.h` → [RanSource/Lib_ClientUI/Interface/InnerInterface.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterface.h)

- `ClInclude` `Interface\InnerInterfaceGuid.h` → [RanSource/Lib_ClientUI/Interface/InnerInterfaceGuid.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceGuid.h)

- `ClInclude` `Interface\InventoryPage.h` → [RanSource/Lib_ClientUI/Interface/InventoryPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InventoryPage.h)

- `ClInclude` `Interface\InventoryWindow.h` → [RanSource/Lib_ClientUI/Interface/InventoryWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InventoryWindow.h)

- `ClInclude` `Interface\ItemBankPage.h` → [RanSource/Lib_ClientUI/Interface/ItemBankPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemBankPage.h)

- `ClInclude` `Interface\ItemBankWindow.h` → [RanSource/Lib_ClientUI/Interface/ItemBankWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemBankWindow.h)

- `ClInclude` `Interface\ItemGarbage.h` → [RanSource/Lib_ClientUI/Interface/ItemGarbage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemGarbage.h)

- `ClInclude` `Interface\ItemImage.h` → [RanSource/Lib_ClientUI/Interface/ItemImage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemImage.h)

- `ClInclude` `Interface\ItemMixInventoryPage.h` → [RanSource/Lib_ClientUI/Interface/ItemMixInventoryPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemMixInventoryPage.h)

- `ClInclude` `Interface\ItemMixInventoryWindow.h` → [RanSource/Lib_ClientUI/Interface/ItemMixInventoryWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemMixInventoryWindow.h)

- `ClInclude` `Interface\ItemMixWindow.h` → [RanSource/Lib_ClientUI/Interface/ItemMixWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemMixWindow.h)

- `ClInclude` `Interface\ItemMove.h` → [RanSource/Lib_ClientUI/Interface/ItemMove.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemMove.h)

- `ClInclude` `Interface\ItemSearchResultWindow.h` → [RanSource/Lib_ClientUI/Interface/ItemSearchResultWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemSearchResultWindow.h)

- `ClInclude` `Interface\ItemShopIcon.h` → [RanSource/Lib_ClientUI/Interface/ItemShopIcon.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemShopIcon.h)

- `ClInclude` `Interface\ItemShopIconMan.h` → [RanSource/Lib_ClientUI/Interface/ItemShopIconMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemShopIconMan.h)

- `ClInclude` `Interface\ItemShopWindowWeb.h` → [RanSource/Lib_ClientUI/Interface/ItemShopWindowWeb.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemShopWindowWeb.h)

- `ClInclude` `Interface\ItemSlot.h` → [RanSource/Lib_ClientUI/Interface/ItemSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemSlot.h)

- `ClInclude` `Interface\ItemSlotEx.h` → [RanSource/Lib_ClientUI/Interface/ItemSlotEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemSlotEx.h)

- `ClInclude` `Interface\ItemSlotPrivateMarket.h` → [RanSource/Lib_ClientUI/Interface/ItemSlotPrivateMarket.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemSlotPrivateMarket.h)

- `ClInclude` `Interface\KeySettingWindow.h` → [RanSource/Lib_ClientUI/Interface/KeySettingWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/KeySettingWindow.h)

- `ClInclude` `Interface\LargeMapWindow.h` → [RanSource/Lib_ClientUI/Interface/LargeMapWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h)

- `ClInclude` `Interface\MapMoveDisplay.h` → [RanSource/Lib_ClientUI/Interface/MapMoveDisplay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MapMoveDisplay.h)

- `ClInclude` `Interface\MapRequireCheck.h` → [RanSource/Lib_ClientUI/Interface/MapRequireCheck.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MapRequireCheck.h)

- `ClInclude` `Interface\MarketPage.h` → [RanSource/Lib_ClientUI/Interface/MarketPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.h)

- `ClInclude` `Interface\MarketWindow.h` → [RanSource/Lib_ClientUI/Interface/MarketWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketWindow.h)

- `ClInclude` `Interface\MiniMap.h` → [RanSource/Lib_ClientUI/Interface/MiniMap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MiniMap.h)

- `ClInclude` `Interface\MiniMapInfo.h` → [RanSource/Lib_ClientUI/Interface/MiniMapInfo.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MiniMapInfo.h)

- `ClInclude` `Interface\MiniPartySlot.h` → [RanSource/Lib_ClientUI/Interface/MiniPartySlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MiniPartySlot.h)

- `ClInclude` `Interface\MiniPartyWindow.h` → [RanSource/Lib_ClientUI/Interface/MiniPartyWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MiniPartyWindow.h)

- `ClInclude` `Interface\ModalCallerID.h` → [RanSource/Lib_ClientUI/Interface/ModalCallerID.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModalCallerID.h)

- `ClInclude` `Interface\NameDisplay.h` → [RanSource/Lib_ClientUI/Interface/NameDisplay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h)

- `ClInclude` `Interface\NameDisplayMan.h` → [RanSource/Lib_ClientUI/Interface/NameDisplayMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplayMan.h)

- `ClInclude` `Interface\PartyBuffInfo.h` → [RanSource/Lib_ClientUI/Interface/PartyBuffInfo.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PartyBuffInfo.h)

- `ClInclude` `Interface\PartyBuffInfoUnit.h` → [RanSource/Lib_ClientUI/Interface/PartyBuffInfoUnit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PartyBuffInfoUnit.h)

- `ClInclude` `Interface\PartyModalWindow.h` → [RanSource/Lib_ClientUI/Interface/PartyModalWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PartyModalWindow.h)

- `ClInclude` `Interface\PartySlot.h` → [RanSource/Lib_ClientUI/Interface/PartySlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PartySlot.h)

- `ClInclude` `Interface\PartyWindow.h` → [RanSource/Lib_ClientUI/Interface/PartyWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PartyWindow.h)

- `ClInclude` `Interface\PetColorCard.h` → [RanSource/Lib_ClientUI/Interface/PetColorCard.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetColorCard.h)

- `ClInclude` `Interface\PetQuickSkillSlot.h` → [RanSource/Lib_ClientUI/Interface/PetQuickSkillSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetQuickSkillSlot.h)

- `ClInclude` `Interface\PetRebirthDialogue.h` → [RanSource/Lib_ClientUI/Interface/PetRebirthDialogue.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetRebirthDialogue.h)

- `ClInclude` `Interface\PetSkillImage.h` → [RanSource/Lib_ClientUI/Interface/PetSkillImage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetSkillImage.h)

- `ClInclude` `Interface\PetSkillPage.h` → [RanSource/Lib_ClientUI/Interface/PetSkillPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetSkillPage.h)

- `ClInclude` `Interface\PetSkillSlot.h` → [RanSource/Lib_ClientUI/Interface/PetSkillSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetSkillSlot.h)

- `ClInclude` `Interface\PetSkillWindow.h` → [RanSource/Lib_ClientUI/Interface/PetSkillWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetSkillWindow.h)

- `ClInclude` `Interface\PetskinMixImage.h` → [RanSource/Lib_ClientUI/Interface/PetskinMixImage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetskinMixImage.h)

- `ClInclude` `Interface\PetStyleCard.h` → [RanSource/Lib_ClientUI/Interface/PetStyleCard.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetStyleCard.h)

- `ClInclude` `Interface\PetWindow.h` → [RanSource/Lib_ClientUI/Interface/PetWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetWindow.h)

- `ClInclude` `Interface\PrivateMarketMake.h` → [RanSource/Lib_ClientUI/Interface/PrivateMarketMake.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketMake.h)

- `ClInclude` `Interface\PrivateMarketPage.h` → [RanSource/Lib_ClientUI/Interface/PrivateMarketPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketPage.h)

- `ClInclude` `Interface\PrivateMarketSellWindow.h` → [RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.h)

- `ClInclude` `Interface\PrivateMarketShow.h` → [RanSource/Lib_ClientUI/Interface/PrivateMarketShow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShow.h)

- `ClInclude` `Interface\PrivateMarketShowMan.h` → [RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h)

- `ClInclude` `Interface\PrivateMarketWindow.h` → [RanSource/Lib_ClientUI/Interface/PrivateMarketWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketWindow.h)

- `ClInclude` `Interface\PtoPWindow.h` → [RanSource/Lib_ClientUI/Interface/PtoPWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PtoPWindow.h)

- `ClInclude` `Interface\QBoxButton.h` → [RanSource/Lib_ClientUI/Interface/QBoxButton.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/QBoxButton.h)

- `ClInclude` `Interface\QuestAlarm.h` → [RanSource/Lib_ClientUI/Interface/QuestAlarm.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/QuestAlarm.h)

- `ClInclude` `Interface\QuestGiftView.h` → [RanSource/Lib_ClientUI/Interface/QuestGiftView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/QuestGiftView.h)

- `ClInclude` `Interface\QuestHelper.h` → [RanSource/Lib_ClientUI/Interface/QuestHelper.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/QuestHelper.h)

- `ClInclude` `Interface\QuestionItemDisplay.h` → [RanSource/Lib_ClientUI/Interface/QuestionItemDisplay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/QuestionItemDisplay.h)

- `ClInclude` `Interface\QuestionItemType.h` → [RanSource/Lib_ClientUI/Interface/QuestionItemType.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/QuestionItemType.h)

- `ClInclude` `Interface\QuestList.h` → [RanSource/Lib_ClientUI/Interface/QuestList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/QuestList.h)

- `ClInclude` `Interface\QuestMain.h` → [RanSource/Lib_ClientUI/Interface/QuestMain.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/QuestMain.h)

- `ClInclude` `Interface\QuestStep.h` → [RanSource/Lib_ClientUI/Interface/QuestStep.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/QuestStep.h)

- `ClInclude` `Interface\QuestWindow.h` → [RanSource/Lib_ClientUI/Interface/QuestWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/QuestWindow.h)

- `ClInclude` `Interface\RebirthDialogue.h` → [RanSource/Lib_ClientUI/Interface/RebirthDialogue.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebirthDialogue.h)

- `ClInclude` `Interface\RebuildInventoryPage.h` → [RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.h)

- `ClInclude` `Interface\RebuildInventoryWindow.h` → [RanSource/Lib_ClientUI/Interface/RebuildInventoryWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryWindow.h)

- `ClInclude` `Interface\ReceiveNoteWindow.h` → [RanSource/Lib_ClientUI/Interface/ReceiveNoteWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ReceiveNoteWindow.h)

- `ClInclude` `Interface\SentWindow.h` → [RanSource/Lib_ClientUI/Interface/SentWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SentWindow.h)

- `ClInclude` `Interface\ShopItemSearchWindow.h` → [RanSource/Lib_ClientUI/Interface/ShopItemSearchWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShopItemSearchWindow.h)

- `ClInclude` `Interface\ShotCutBox.h` → [RanSource/Lib_ClientUI/Interface/ShotCutBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h)

- `ClInclude` `Interface\SimpleHP.h` → [RanSource/Lib_ClientUI/Interface/SimpleHP.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SimpleHP.h)

- `ClInclude` `Interface\SimpleMessageMan.h` → [RanSource/Lib_ClientUI/Interface/SimpleMessageMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SimpleMessageMan.h)

- `ClInclude` `Interface\SkillFunc.h` → [RanSource/Lib_ClientUI/Interface/SkillFunc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SkillFunc.h)

- `ClInclude` `Interface\SkillImage.h` → [RanSource/Lib_ClientUI/Interface/SkillImage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SkillImage.h)

- `ClInclude` `Interface\SkillImage33.h` → [RanSource/Lib_ClientUI/Interface/SkillImage33.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SkillImage33.h)

- `ClInclude` `Interface\SkillPage.h` → [RanSource/Lib_ClientUI/Interface/SkillPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SkillPage.h)

- `ClInclude` `Interface\SkillSlot.h` → [RanSource/Lib_ClientUI/Interface/SkillSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SkillSlot.h)

- `ClInclude` `Interface\SkillTimeDisplay.h` → [RanSource/Lib_ClientUI/Interface/SkillTimeDisplay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SkillTimeDisplay.h)

- `ClInclude` `Interface\SkillTimeUnit.h` → [RanSource/Lib_ClientUI/Interface/SkillTimeUnit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SkillTimeUnit.h)

- `ClInclude` `Interface\SkillTrayTab.h` → [RanSource/Lib_ClientUI/Interface/SkillTrayTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SkillTrayTab.h)

- `ClInclude` `Interface\SkillWindow.h` → [RanSource/Lib_ClientUI/Interface/SkillWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SkillWindow.h)

- `ClInclude` `Interface\SkillWindowToTray.h` → [RanSource/Lib_ClientUI/Interface/SkillWindowToTray.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SkillWindowToTray.h)

- `ClInclude` `Interface\SMSSendWindow.h` → [RanSource/Lib_ClientUI/Interface/SMSSendWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SMSSendWindow.h)

- `ClInclude` `Interface\StorageChargeCard.h` → [RanSource/Lib_ClientUI/Interface/StorageChargeCard.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/StorageChargeCard.h)

- `ClInclude` `Interface\StoragePage.h` → [RanSource/Lib_ClientUI/Interface/StoragePage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/StoragePage.h)

- `ClInclude` `Interface\StorageWindow.h` → [RanSource/Lib_ClientUI/Interface/StorageWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/StorageWindow.h)

- `ClInclude` `Interface\SubMasterSet.h` → [RanSource/Lib_ClientUI/Interface/SubMasterSet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SubMasterSet.h)

- `ClInclude` `Interface\SystemMessageDisplay.h` → [RanSource/Lib_ClientUI/Interface/SystemMessageDisplay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SystemMessageDisplay.h)

- `ClInclude` `Interface\SystemMessageWindow.h` → [RanSource/Lib_ClientUI/Interface/SystemMessageWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SystemMessageWindow.h)

- `ClInclude` `Interface\TargetInfoDisplay.h` → [RanSource/Lib_ClientUI/Interface/TargetInfoDisplay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/TargetInfoDisplay.h)

- `ClInclude` `Interface\TaxiWindow.h` → [RanSource/Lib_ClientUI/Interface/TaxiWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/TaxiWindow.h)

- `ClInclude` `Interface\ThaiCCafeMark.h` → [RanSource/Lib_ClientUI/Interface/ThaiCCafeMark.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ThaiCCafeMark.h)

- `ClInclude` `Interface\TradeControlPage.h` → [RanSource/Lib_ClientUI/Interface/TradeControlPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/TradeControlPage.h)

- `ClInclude` `Interface\TradeInventoryPage.h` → [RanSource/Lib_ClientUI/Interface/TradeInventoryPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/TradeInventoryPage.h)

- `ClInclude` `Interface\TradeInventoryWindow.h` → [RanSource/Lib_ClientUI/Interface/TradeInventoryWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/TradeInventoryWindow.h)

- `ClInclude` `Interface\TradePage.h` → [RanSource/Lib_ClientUI/Interface/TradePage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/TradePage.h)

- `ClInclude` `Interface\TradeWindow.h` → [RanSource/Lib_ClientUI/Interface/TradeWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/TradeWindow.h)

- `ClInclude` `Interface\UIInfoLoader.h` → [RanSource/Lib_ClientUI/Interface/UIInfoLoader.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIInfoLoader.h)

- `ClInclude` `Interface\UILeftTopGroup.h` → [RanSource/Lib_ClientUI/Interface/UILeftTopGroup.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UILeftTopGroup.h)

- `ClInclude` `Interface\VehicleWindow.h` → [RanSource/Lib_ClientUI/Interface/VehicleWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VehicleWindow.h)

- `ClInclude` `Interface\VideoOption.h` → [RanSource/Lib_ClientUI/Interface/VideoOption.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VideoOption.h)

- `ClInclude` `Interface\VNGainSysGauge.h` → [RanSource/Lib_ClientUI/Interface/VNGainSysGauge.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysGauge.h)

- `ClInclude` `Interface\VNGainSysInventory.h` → [RanSource/Lib_ClientUI/Interface/VNGainSysInventory.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysInventory.h)

- `ClInclude` `Interface\VNGainSysPage.h` → [RanSource/Lib_ClientUI/Interface/VNGainSysPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.h)

- `ClInclude` `Interface\WaitServerDialogue.h` → [RanSource/Lib_ClientUI/Interface/WaitServerDialogue.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitServerDialogue.h)

- `ClInclude` `Interface\WarningMsg.h` → [RanSource/Lib_ClientUI/Interface/WarningMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WarningMsg.h)

- `ClInclude` `Interface\WeaponDisplay.h` → [RanSource/Lib_ClientUI/Interface/WeaponDisplay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WeaponDisplay.h)

- `ClInclude` `Interface\WriteNoteWindow.h` → [RanSource/Lib_ClientUI/Interface/WriteNoteWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WriteNoteWindow.h)

- `ClInclude` `Interface\LoadingMapThread.h` → [RanSource/Lib_ClientUI/Interface/LoadingMapThread.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LoadingMapThread.h)

- `ClInclude` `Interface\LoadingThread.h` → [RanSource/Lib_ClientUI/Interface/LoadingThread.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LoadingThread.h)

- `ClInclude` `Interface\LoginPage.h` → [RanSource/Lib_ClientUI/Interface/LoginPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LoginPage.h)

- `ClInclude` `Interface\MessageWindow.h` → [RanSource/Lib_ClientUI/Interface/MessageWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MessageWindow.h)

- `ClInclude` `Interface\OuterInterface.h` → [RanSource/Lib_ClientUI/Interface/OuterInterface.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h)

- `ClInclude` `Interface\PassKeyboard.h` → [RanSource/Lib_ClientUI/Interface/PassKeyboard.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PassKeyboard.h)

- `ClInclude` `Interface\SecPassCheckPage.h` → [RanSource/Lib_ClientUI/Interface/SecPassCheckPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SecPassCheckPage.h)

- `ClInclude` `Interface\SecPassSetPage.h` → [RanSource/Lib_ClientUI/Interface/SecPassSetPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SecPassSetPage.h)

- `ClInclude` `Interface\WaitDialogue.h` → [RanSource/Lib_ClientUI/Interface/WaitDialogue.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h)

- `ClInclude` `Interface\GameTextControl.h` → [RanSource/Lib_ClientUI/Interface/GameTextControl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GameTextControl.h)

- `ClInclude` `Interface\UITextControl.h` → [RanSource/Lib_ClientUI/Interface/UITextControl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UITextControl.h)

- `ClCompile` `Interface\ActivityItemList.cpp` → [RanSource/Lib_ClientUI/Interface/ActivityItemList.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ActivityItemList.cpp)

- `ClCompile` `Interface\ActivityItemListSlot.cpp` → [RanSource/Lib_ClientUI/Interface/ActivityItemListSlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ActivityItemListSlot.cpp)

- `ClCompile` `Interface\ActivityItemWindow.cpp` → [RanSource/Lib_ClientUI/Interface/ActivityItemWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ActivityItemWindow.cpp)

- `ClCompile` `Interface\ActivityPage.cpp` → [RanSource/Lib_ClientUI/Interface/ActivityPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ActivityPage.cpp)

- `ClCompile` `Interface\ActivityPageMain.cpp` → [RanSource/Lib_ClientUI/Interface/ActivityPageMain.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ActivityPageMain.cpp)

- `ClCompile` `Interface\ActivityPageMainSlot.cpp` → [RanSource/Lib_ClientUI/Interface/ActivityPageMainSlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ActivityPageMainSlot.cpp)

- `ClCompile` `Interface\BasicAnimationBox.cpp` → [RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp)

- `ClCompile` `Interface\BasicButton.cpp` → [RanSource/Lib_ClientUI/Interface/BasicButton.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicButton.cpp)

- `ClCompile` `Interface\BasicCarrat.cpp` → [RanSource/Lib_ClientUI/Interface/BasicCarrat.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicCarrat.cpp)

- `ClCompile` `Interface\BasicMiniBarGauge.cpp` → [RanSource/Lib_ClientUI/Interface/BasicMiniBarGauge.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicMiniBarGauge.cpp)

- `ClCompile` `Interface\BasicNewGameMenu.cpp` → [RanSource/Lib_ClientUI/Interface/BasicNewGameMenu.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicNewGameMenu.cpp)

- `ClCompile` `Interface\BasicProgressBar.cpp` → [RanSource/Lib_ClientUI/Interface/BasicProgressBar.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicProgressBar.cpp)

- `ClCompile` `Interface\BasicScrollBar.cpp` → [RanSource/Lib_ClientUI/Interface/BasicScrollBar.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicScrollBar.cpp)

- `ClCompile` `Interface\BasicScrollThumb.cpp` → [RanSource/Lib_ClientUI/Interface/BasicScrollThumb.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicScrollThumb.cpp)

- `ClCompile` `Interface\BasicScrollThumbFrame.cpp` → [RanSource/Lib_ClientUI/Interface/BasicScrollThumbFrame.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicScrollThumbFrame.cpp)

- `ClCompile` `Interface\BasicScrollThumbFrameUpdate.cpp` → [RanSource/Lib_ClientUI/Interface/BasicScrollThumbFrameUpdate.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicScrollThumbFrameUpdate.cpp)

- `ClCompile` `Interface\BasicTextBox.cpp` → [RanSource/Lib_ClientUI/Interface/BasicTextBox.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBox.cpp)

- `ClCompile` `Interface\BasicTextBoxEtc.cpp` → [RanSource/Lib_ClientUI/Interface/BasicTextBoxEtc.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEtc.cpp)

- `ClCompile` `Interface\BasicTextBoxSimple.cpp` → [RanSource/Lib_ClientUI/Interface/BasicTextBoxSimple.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxSimple.cpp)

- `ClCompile` `Interface\BasicTree.cpp` → [RanSource/Lib_ClientUI/Interface/BasicTree.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTree.cpp)

- `ClCompile` `Interface\BasicTreeNode.cpp` → [RanSource/Lib_ClientUI/Interface/BasicTreeNode.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.cpp)

- `ClCompile` `Interface\BasicVarTextBoxItemLink.cpp` → [RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp)

- `ClCompile` `Interface\BikeColorSelect.cpp` → [RanSource/Lib_ClientUI/Interface/BikeColorSelect.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BikeColorSelect.cpp)

- `ClCompile` `Interface\BikeColorSelectSlot.cpp` → [RanSource/Lib_ClientUI/Interface/BikeColorSelectSlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BikeColorSelectSlot.cpp)

- `ClCompile` `Interface\BikeColorWindow.cpp` → [RanSource/Lib_ClientUI/Interface/BikeColorWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BikeColorWindow.cpp)

- `ClCompile` `Interface\CarColorSelectSlot.cpp` → [RanSource/Lib_ClientUI/Interface/CarColorSelectSlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CarColorSelectSlot.cpp)

- `ClCompile` `Interface\CarColorWindow.cpp` → [RanSource/Lib_ClientUI/Interface/CarColorWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CarColorWindow.cpp)

- `ClCompile` `Interface\CdmRankingDisplaySlot.cpp` → [RanSource/Lib_ClientUI/Interface/CdmRankingDisplaySlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CdmRankingDisplaySlot.cpp)

- `ClCompile` `Interface\ChangeScaleWindow.cpp` → [RanSource/Lib_ClientUI/Interface/ChangeScaleWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ChangeScaleWindow.cpp)

- `ClCompile` `Interface\ChangeSchoolWindow.cpp` → [RanSource/Lib_ClientUI/Interface/ChangeSchoolWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ChangeSchoolWindow.cpp)

- `ClCompile` `Interface\CharacterCreateInfo.cpp` → [RanSource/Lib_ClientUI/Interface/CharacterCreateInfo.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterCreateInfo.cpp)

- `ClCompile` `Interface\CharacterCreateInfoClass.cpp` → [RanSource/Lib_ClientUI/Interface/CharacterCreateInfoClass.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterCreateInfoClass.cpp)

- `ClCompile` `Interface\CharacterCreateInfoSchool.cpp` → [RanSource/Lib_ClientUI/Interface/CharacterCreateInfoSchool.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterCreateInfoSchool.cpp)

- `ClCompile` `Interface\CharacterCreateInfoSex.cpp` → [RanSource/Lib_ClientUI/Interface/CharacterCreateInfoSex.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterCreateInfoSex.cpp)

- `ClCompile` `Interface\CharacterCreatePage.cpp` → [RanSource/Lib_ClientUI/Interface/CharacterCreatePage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterCreatePage.cpp)

- `ClCompile` `Interface\CharacterCreatePageSet.cpp` → [RanSource/Lib_ClientUI/Interface/CharacterCreatePageSet.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterCreatePageSet.cpp)

- `ClCompile` `Interface\CharacterCreatePageStyle.cpp` → [RanSource/Lib_ClientUI/Interface/CharacterCreatePageStyle.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterCreatePageStyle.cpp)

- `ClCompile` `Interface\CharacterCreateRotate.cpp` → [RanSource/Lib_ClientUI/Interface/CharacterCreateRotate.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterCreateRotate.cpp)

- `ClCompile` `Interface\CharacterInfoViewPageStats.cpp` → [RanSource/Lib_ClientUI/Interface/CharacterInfoViewPageStats.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterInfoViewPageStats.cpp)

- `ClCompile` `Interface\CharacterInfoViewPageStatsMark.cpp` → [RanSource/Lib_ClientUI/Interface/CharacterInfoViewPageStatsMark.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterInfoViewPageStatsMark.cpp)

- `ClCompile` `Interface\CharacterInfoViewPageStatsRender.cpp` → [RanSource/Lib_ClientUI/Interface/CharacterInfoViewPageStatsRender.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterInfoViewPageStatsRender.cpp)

- `ClCompile` `Interface\CharacterInfoViewWindow.cpp` → [RanSource/Lib_ClientUI/Interface/CharacterInfoViewWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterInfoViewWindow.cpp)

- `ClCompile` `Interface\CharacterWindow.cpp` → [RanSource/Lib_ClientUI/Interface/CharacterWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow.cpp)

- `ClCompile` `Interface\CharacterWindowEx.cpp` → [RanSource/Lib_ClientUI/Interface/CharacterWindowEx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindowEx.cpp)

- `ClCompile` `Interface\CharacterWindowMsg.cpp` → [RanSource/Lib_ClientUI/Interface/CharacterWindowMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindowMsg.cpp)

- `ClCompile` `Interface\CharacterWindowUpdate.cpp` → [RanSource/Lib_ClientUI/Interface/CharacterWindowUpdate.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindowUpdate.cpp)

- `ClCompile` `Interface\CharacterWindow\ItemImageCharWear.cpp` → [RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.cpp)

- `ClCompile` `Interface\CompetitionNotifyButton.cpp` → [RanSource/Lib_ClientUI/Interface/CompetitionNotifyButton.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CompetitionNotifyButton.cpp)

- `ClCompile` `Interface\CompetitionNotifyButtonAlarm.cpp` → [RanSource/Lib_ClientUI/Interface/CompetitionNotifyButtonAlarm.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CompetitionNotifyButtonAlarm.cpp)

- `ClCompile` `Interface\CompetitionWindow.cpp` → [RanSource/Lib_ClientUI/Interface/CompetitionWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CompetitionWindow.cpp)

- `ClCompile` `Interface\CrowTargetInfo.cpp` → [RanSource/Lib_ClientUI/Interface/CrowTargetInfo.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CrowTargetInfo.cpp)

- `ClCompile` `Interface\CrowTargetInfoNpc.cpp` → [RanSource/Lib_ClientUI/Interface/CrowTargetInfoNpc.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CrowTargetInfoNpc.cpp)

- `ClCompile` `Interface\CrowTargetInfoPlayer.cpp` → [RanSource/Lib_ClientUI/Interface/CrowTargetInfoPlayer.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CrowTargetInfoPlayer.cpp)

- `ClCompile` `Interface\EquipmentLockEnableWindow.cpp` → [RanSource/Lib_ClientUI/Interface/EquipmentLockEnableWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/EquipmentLockEnableWindow.cpp)

- `ClCompile` `Interface\EquipmentLockInputWindow.cpp` → [RanSource/Lib_ClientUI/Interface/EquipmentLockInputWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/EquipmentLockInputWindow.cpp)

- `ClCompile` `Interface\EquipmentLockRecoverWindow.cpp` → [RanSource/Lib_ClientUI/Interface/EquipmentLockRecoverWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/EquipmentLockRecoverWindow.cpp)

- `ClCompile` `Interface\ExtraNotice.cpp` → [RanSource/Lib_ClientUI/Interface/ExtraNotice.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ExtraNotice.cpp)

- `ClCompile` `Interface\FItemFactTimeDisplay.cpp` → [RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.cpp)

- `ClCompile` `Interface\GambleBox.cpp` → [RanSource/Lib_ClientUI/Interface/GambleBox.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GambleBox.cpp)

- `ClCompile` `Interface\GameStats.cpp` → [RanSource/Lib_ClientUI/Interface/GameStats.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GameStats.cpp)

- `ClCompile` `Interface\HelpDataMan.cpp` → [RanSource/Lib_ClientUI/Interface/HelpDataMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HelpDataMan.cpp)

- `ClCompile` `Interface\InfoBoxContents.cpp` → [RanSource/Lib_ClientUI/Interface/InfoBoxContents.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InfoBoxContents.cpp)

- `ClCompile` `Interface\InventoryPageWear.cpp` → [RanSource/Lib_ClientUI/Interface/InventoryPageWear.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InventoryPageWear.cpp)

- `ClCompile` `Interface\InventoryPageWearEx.cpp` → [RanSource/Lib_ClientUI/Interface/InventoryPageWearEx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InventoryPageWearEx.cpp)

- `ClCompile` `Interface\ItemColorSelectSlot.cpp` → [RanSource/Lib_ClientUI/Interface/ItemColorSelectSlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemColorSelectSlot.cpp)

- `ClCompile` `Interface\ItemColorWindow.cpp` → [RanSource/Lib_ClientUI/Interface/ItemColorWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemColorWindow.cpp)

- `ClCompile` `Interface\ItemPreviewWindow.cpp` → [RanSource/Lib_ClientUI/Interface/ItemPreviewWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemPreviewWindow.cpp)

- `ClCompile` `Interface\ItemPreviewWindowRender.cpp` → [RanSource/Lib_ClientUI/Interface/ItemPreviewWindowRender.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemPreviewWindowRender.cpp)

- `ClCompile` `Interface\ItemRebuildOption.cpp` → [RanSource/Lib_ClientUI/Interface/ItemRebuildOption.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemRebuildOption.cpp)

- `ClCompile` `Interface\ItemRebuild\ItemRebuild.cpp` → [RanSource/Lib_ClientUI/Interface/ItemRebuild/ItemRebuild.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemRebuild/ItemRebuild.cpp)

- `ClCompile` `Interface\ItemRebuild\ItemRebuildOption.cpp` → [RanSource/Lib_ClientUI/Interface/ItemRebuild/ItemRebuildOption.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemRebuild/ItemRebuildOption.cpp)

- `ClCompile` `Interface\ItemShopButton.cpp` → [RanSource/Lib_ClientUI/Interface/ItemShopButton.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemShopButton.cpp)

- `ClCompile` `Interface\ItemTransferInventoryPage.cpp` → [RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryPage.cpp)

- `ClCompile` `Interface\ItemTransferInventoryWindow.cpp` → [RanSource/Lib_ClientUI/Interface/ItemTransferInventoryWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferInventoryWindow.cpp)

- `ClCompile` `Interface\ItemTransferWindow.cpp` → [RanSource/Lib_ClientUI/Interface/ItemTransferWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemTransferWindow.cpp)

- `ClCompile` `Interface\LobbyTitle.cpp` → [RanSource/Lib_ClientUI/Interface/LobbyTitle.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LobbyTitle.cpp)

- `ClCompile` `Interface\ModernQuestInfoDone.cpp` → [RanSource/Lib_ClientUI/Interface/ModernQuestInfoDone.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoDone.cpp)

- `ClCompile` `Interface\ModernQuestInfoProg.cpp` → [RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.cpp)

- `ClCompile` `Interface\ModernQuestListDone.cpp` → [RanSource/Lib_ClientUI/Interface/ModernQuestListDone.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestListDone.cpp)

- `ClCompile` `Interface\ModernQuestListProg.cpp` → [RanSource/Lib_ClientUI/Interface/ModernQuestListProg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestListProg.cpp)

- `ClCompile` `Interface\ModernQuestWindow.cpp` → [RanSource/Lib_ClientUI/Interface/ModernQuestWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestWindow.cpp)

- `ClCompile` `Interface\MultiModeButton.cpp` → [RanSource/Lib_ClientUI/Interface/MultiModeButton.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButton.cpp)

- `ClCompile` `Interface\MultiModeButtonImage.cpp` → [RanSource/Lib_ClientUI/Interface/MultiModeButtonImage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MultiModeButtonImage.cpp)

- `ClCompile` `Interface\NPCItemExchangeSlot.cpp` → [RanSource/Lib_ClientUI/Interface/NPCItemExchangeSlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCItemExchangeSlot.cpp)

- `ClCompile` `Interface\NPCItemExchangeWindow.cpp` → [RanSource/Lib_ClientUI/Interface/NPCItemExchangeWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCItemExchangeWindow.cpp)

- `ClCompile` `Interface\NPCShopItemSlot.cpp` → [RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopItemSlot.cpp)

- `ClCompile` `Interface\NPCShopWindow.cpp` → [RanSource/Lib_ClientUI/Interface/NPCShopWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NPCShopWindow.cpp)

- `ClCompile` `Interface\PassengerIcon.cpp` → [RanSource/Lib_ClientUI/Interface/PassengerIcon.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PassengerIcon.cpp)

- `ClCompile` `Interface\PetQuickSkillSlot2.cpp` → [RanSource/Lib_ClientUI/Interface/PetQuickSkillSlot2.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetQuickSkillSlot2.cpp)

- `ClCompile` `Interface\PetSkillInfoDisplay.cpp` → [RanSource/Lib_ClientUI/Interface/PetSkillInfoDisplay.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetSkillInfoDisplay.cpp)

- `ClCompile` `Interface\PetSkillInfoDisplay2.cpp` → [RanSource/Lib_ClientUI/Interface/PetSkillInfoDisplay2.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetSkillInfoDisplay2.cpp)

- `ClCompile` `Interface\PetStatus.cpp` → [RanSource/Lib_ClientUI/Interface/PetStatus.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetStatus.cpp)

- `ClCompile` `Interface\PetWindowRender.cpp` → [RanSource/Lib_ClientUI/Interface/PetWindowRender.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetWindowRender.cpp)

- `ClCompile` `Interface\PKComboDisplay.cpp` → [RanSource/Lib_ClientUI/Interface/PKComboDisplay.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PKComboDisplay.cpp)

- `ClCompile` `Interface\PKComboType.cpp` → [RanSource/Lib_ClientUI/Interface/PKComboType.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PKComboType.cpp)

- `ClCompile` `Interface\PKRankNotification.cpp` → [RanSource/Lib_ClientUI/Interface/PKRankNotification.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PKRankNotification.cpp)

- `ClCompile` `Interface\PKRankNotificationInfo.cpp` → [RanSource/Lib_ClientUI/Interface/PKRankNotificationInfo.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PKRankNotificationInfo.cpp)

- `ClCompile` `Interface\ProcessListChar.cpp` → [RanSource/Lib_ClientUI/Interface/ProcessListChar.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ProcessListChar.cpp)

- `ClCompile` `Interface\ProcessListDisplay.cpp` → [RanSource/Lib_ClientUI/Interface/ProcessListDisplay.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ProcessListDisplay.cpp)

- `ClCompile` `Interface\ProcessListProc.cpp` → [RanSource/Lib_ClientUI/Interface/ProcessListProc.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ProcessListProc.cpp)

- `ClCompile` `Interface\ProductButton.cpp` → [RanSource/Lib_ClientUI/Interface/ProductButton.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ProductButton.cpp)

- `ClCompile` `Interface\ProductWindow.cpp` → [RanSource/Lib_ClientUI/Interface/ProductWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ProductWindow.cpp)

- `ClCompile` `Interface\ProductWindowList.cpp` → [RanSource/Lib_ClientUI/Interface/ProductWindowList.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ProductWindowList.cpp)

- `ClCompile` `Interface\ProductWindowProduct.cpp` → [RanSource/Lib_ClientUI/Interface/ProductWindowProduct.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ProductWindowProduct.cpp)

- `ClCompile` `Interface\ProductWindowType.cpp` → [RanSource/Lib_ClientUI/Interface/ProductWindowType.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ProductWindowType.cpp)

- `ClCompile` `Interface\ProductWindowTypeBase.cpp` → [RanSource/Lib_ClientUI/Interface/ProductWindowTypeBase.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ProductWindowTypeBase.cpp)

- `ClCompile` `Interface\PVPCaptureTheFlagBattleNotice.cpp` → [RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagBattleNotice.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagBattleNotice.cpp)

- `ClCompile` `Interface\PVPCaptureTheFlagHoldIcon.cpp` → [RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagHoldIcon.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagHoldIcon.cpp)

- `ClCompile` `Interface\PVPCaptureTheFlagPage.cpp` → [RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPage.cpp)

- `ClCompile` `Interface\PVPCaptureTheFlagPageBattle.cpp` → [RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPageBattle.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPageBattle.cpp)

- `ClCompile` `Interface\PVPCaptureTheFlagPageHistory.cpp` → [RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPageHistory.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagPageHistory.cpp)

- `ClCompile` `Interface\PVPCaptureTheFlagRankingPage.cpp` → [RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPage.cpp)

- `ClCompile` `Interface\PVPCaptureTheFlagRankingPageSlot.cpp` → [RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPageSlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankingPageSlot.cpp)

- `ClCompile` `Interface\PVPCaptureTheFlagRankings.cpp` → [RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankings.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRankings.cpp)

- `ClCompile` `Interface\PVPCaptureTheFlagRebirthDialogue.cpp` → [RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRebirthDialogue.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagRebirthDialogue.cpp)

- `ClCompile` `Interface\PVPCaptureTheFlagScore.cpp` → [RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagScore.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagScore.cpp)

- `ClCompile` `Interface\PVPCaptureTheFlagTopRankings.cpp` → [RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagTopRankings.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagTopRankings.cpp)

- `ClCompile` `Interface\PVPCaptureTheFlagTopRankingsSlot.cpp` → [RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagTopRankingsSlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPCaptureTheFlagTopRankingsSlot.cpp)

- `ClCompile` `Interface\PVPSchoolWarsBattleNotice.cpp` → [RanSource/Lib_ClientUI/Interface/PVPSchoolWarsBattleNotice.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsBattleNotice.cpp)

- `ClCompile` `Interface\PVPSchoolWarsPage.cpp` → [RanSource/Lib_ClientUI/Interface/PVPSchoolWarsPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsPage.cpp)

- `ClCompile` `Interface\PVPSchoolWarsPageBattle.cpp` → [RanSource/Lib_ClientUI/Interface/PVPSchoolWarsPageBattle.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsPageBattle.cpp)

- `ClCompile` `Interface\PVPSchoolWarsPageHistory.cpp` → [RanSource/Lib_ClientUI/Interface/PVPSchoolWarsPageHistory.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsPageHistory.cpp)

- `ClCompile` `Interface\PVPSchoolWarsRankingPage.cpp` → [RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPage.cpp)

- `ClCompile` `Interface\PVPSchoolWarsRankingPageSlot.cpp` → [RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPageSlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankingPageSlot.cpp)

- `ClCompile` `Interface\PVPSchoolWarsRankings.cpp` → [RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankings.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRankings.cpp)

- `ClCompile` `Interface\PVPSchoolWarsRebirthDialogue.cpp` → [RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRebirthDialogue.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsRebirthDialogue.cpp)

- `ClCompile` `Interface\PVPSchoolWarsScore.cpp` → [RanSource/Lib_ClientUI/Interface/PVPSchoolWarsScore.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsScore.cpp)

- `ClCompile` `Interface\PVPSchoolWarsTopRankings.cpp` → [RanSource/Lib_ClientUI/Interface/PVPSchoolWarsTopRankings.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsTopRankings.cpp)

- `ClCompile` `Interface\PVPSchoolWarsTopRankingsSlot.cpp` → [RanSource/Lib_ClientUI/Interface/PVPSchoolWarsTopRankingsSlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPSchoolWarsTopRankingsSlot.cpp)

- `ClCompile` `Interface\PVPTyranny2CaptureNotice.cpp` → [RanSource/Lib_ClientUI/Interface/PVPTyranny2CaptureNotice.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyranny2CaptureNotice.cpp)

- `ClCompile` `Interface\PVPTyrannyBattleNotice.cpp` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyBattleNotice.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyBattleNotice.cpp)

- `ClCompile` `Interface\PVPTyrannyCaptureNotice.cpp` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyCaptureNotice.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyCaptureNotice.cpp)

- `ClCompile` `Interface\PVPTyrannyPage.cpp` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyPage.cpp)

- `ClCompile` `Interface\PVPTyrannyPageBattle.cpp` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyPageBattle.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyPageBattle.cpp)

- `ClCompile` `Interface\PVPTyrannyPageHistory.cpp` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyPageHistory.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyPageHistory.cpp)

- `ClCompile` `Interface\PVPTyrannyPageHistoryBuff.cpp` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyPageHistoryBuff.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyPageHistoryBuff.cpp)

- `ClCompile` `Interface\PVPTyrannyRankingPage.cpp` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyRankingPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankingPage.cpp)

- `ClCompile` `Interface\PVPTyrannyRankingPageSlot.cpp` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyRankingPageSlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankingPageSlot.cpp)

- `ClCompile` `Interface\PVPTyrannyRankings.cpp` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRankings.cpp)

- `ClCompile` `Interface\PVPTyrannyRebirthDialogue.cpp` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyRebirthDialogue.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyRebirthDialogue.cpp)

- `ClCompile` `Interface\PVPTyrannyTopRankings.cpp` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyTopRankings.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTopRankings.cpp)

- `ClCompile` `Interface\PVPTyrannyTopRankingsSlot.cpp` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyTopRankingsSlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTopRankingsSlot.cpp)

- `ClCompile` `Interface\PVPTyrannyTowerCapture.cpp` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.cpp)

- `ClCompile` `Interface\PVPTyrannyTowerProgress.cpp` → [RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerProgress.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerProgress.cpp)

- `ClCompile` `Interface\QBoxButtonIcon.cpp` → [RanSource/Lib_ClientUI/Interface/QBoxButtonIcon.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/QBoxButtonIcon.cpp)

- `ClCompile` `Interface\RegisterPage.cpp` → [RanSource/Lib_ClientUI/Interface/RegisterPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RegisterPage.cpp)

- `ClCompile` `Interface\SelectCharacterButton.cpp` → [RanSource/Lib_ClientUI/Interface/SelectCharacterButton.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SelectCharacterButton.cpp)

- `ClCompile` `Interface\SelectCharacterInfoPage.cpp` → [RanSource/Lib_ClientUI/Interface/SelectCharacterInfoPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SelectCharacterInfoPage.cpp)

- `ClCompile` `Interface\SelectCharacterList.cpp` → [RanSource/Lib_ClientUI/Interface/SelectCharacterList.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SelectCharacterList.cpp)

- `ClCompile` `Interface\SelectCharacterListItem.cpp` → [RanSource/Lib_ClientUI/Interface/SelectCharacterListItem.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SelectCharacterListItem.cpp)

- `ClCompile` `Interface\SelectCharacterPage.cpp` → [RanSource/Lib_ClientUI/Interface/SelectCharacterPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SelectCharacterPage.cpp)

- `ClCompile` `Interface\SelectChinaAreaPage.cpp` → [RanSource/Lib_ClientUI/Interface/SelectChinaAreaPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SelectChinaAreaPage.cpp)

- `ClCompile` `Interface\SelectServerChannel.cpp` → [RanSource/Lib_ClientUI/Interface/SelectServerChannel.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SelectServerChannel.cpp)

- `ClCompile` `Interface\SelectServerPage.cpp` → [RanSource/Lib_ClientUI/Interface/SelectServerPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SelectServerPage.cpp)

- `ClCompile` `Interface\SelectServerPageTw.cpp` → [RanSource/Lib_ClientUI/Interface/SelectServerPageTw.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SelectServerPageTw.cpp)

- `ClCompile` `Interface\StudentRecordButton.cpp` → [RanSource/Lib_ClientUI/Interface/StudentRecordButton.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/StudentRecordButton.cpp)

- `ClCompile` `Interface\StudentRecordWindow.cpp` → [RanSource/Lib_ClientUI/Interface/StudentRecordWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/StudentRecordWindow.cpp)

- `ClCompile` `Interface\SystemBuffTimeDisplay.cpp` → [RanSource/Lib_ClientUI/Interface/SystemBuffTimeDisplay.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SystemBuffTimeDisplay.cpp)

- `ClCompile` `Interface\TargetInfoDisplayNpc.cpp` → [RanSource/Lib_ClientUI/Interface/TargetInfoDisplayNpc.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/TargetInfoDisplayNpc.cpp)

- `ClCompile` `Interface\TargetInfoDisplayPlayer.cpp` → [RanSource/Lib_ClientUI/Interface/TargetInfoDisplayPlayer.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/TargetInfoDisplayPlayer.cpp)

- `ClCompile` `Interface\UIEditBox.cpp` → [RanSource/Lib_ClientUI/Interface/UIEditBox.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.cpp)

- `ClCompile` `Interface\UIEditBoxMan.cpp` → [RanSource/Lib_ClientUI/Interface/UIEditBoxMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBoxMan.cpp)

- `ClCompile` `Interface\UIModal.cpp` → [RanSource/Lib_ClientUI/Interface/UIModal.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIModal.cpp)

- `ClCompile` `Interface\UIMultiEditBox.cpp` → [RanSource/Lib_ClientUI/Interface/UIMultiEditBox.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.cpp)

- `ClCompile` `Interface\UIWindow.cpp` → [RanSource/Lib_ClientUI/Interface/UIWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIWindow.cpp)

- `ClCompile` `Interface\UIWindowBody.cpp` → [RanSource/Lib_ClientUI/Interface/UIWindowBody.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIWindowBody.cpp)

- `ClCompile` `Interface\UIWindowTitle.cpp` → [RanSource/Lib_ClientUI/Interface/UIWindowTitle.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIWindowTitle.cpp)

- `ClCompile` `Interface\VehicleBoosterDisplay.cpp` → [RanSource/Lib_ClientUI/Interface/VehicleBoosterDisplay.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VehicleBoosterDisplay.cpp)

- `ClCompile` `Interface\VehicleStatus.cpp` → [RanSource/Lib_ClientUI/Interface/VehicleStatus.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VehicleStatus.cpp)

- `ClCompile` `Interface\VehicleWindowRender.cpp` → [RanSource/Lib_ClientUI/Interface/VehicleWindowRender.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VehicleWindowRender.cpp)

- `ClCompile` `stdafx.cpp` → [RanSource/Lib_ClientUI/stdafx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.cpp)

- `ClCompile` `Interface\BasicComboBox.cpp` → [RanSource/Lib_ClientUI/Interface/BasicComboBox.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicComboBox.cpp)

- `ClCompile` `Interface\BasicComboBoxRollOver.cpp` → [RanSource/Lib_ClientUI/Interface/BasicComboBoxRollOver.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicComboBoxRollOver.cpp)

- `ClCompile` `Interface\BasicLineBox.cpp` → [RanSource/Lib_ClientUI/Interface/BasicLineBox.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicLineBox.cpp)

- `ClCompile` `Interface\BasicLineBoxButton.cpp` → [RanSource/Lib_ClientUI/Interface/BasicLineBoxButton.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicLineBoxButton.cpp)

- `ClCompile` `Interface\BasicLineBoxEx.cpp` → [RanSource/Lib_ClientUI/Interface/BasicLineBoxEx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicLineBoxEx.cpp)

- `ClCompile` `Interface\BasicTextBoxEx.cpp` → [RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp)

- `ClCompile` `Interface\BasicTextButton.cpp` → [RanSource/Lib_ClientUI/Interface/BasicTextButton.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextButton.cpp)

- `ClCompile` `Interface\BasicTextButtonEx.cpp` → [RanSource/Lib_ClientUI/Interface/BasicTextButtonEx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextButtonEx.cpp)

- `ClCompile` `Interface\BasicTextButtonImage.cpp` → [RanSource/Lib_ClientUI/Interface/BasicTextButtonImage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextButtonImage.cpp)

- `ClCompile` `Interface\BasicTreeEx.cpp` → [RanSource/Lib_ClientUI/Interface/BasicTreeEx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeEx.cpp)

- `ClCompile` `Interface\BasicVarTextBox.cpp` → [RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp)

- `ClCompile` `Interface\ModalWindow.cpp` → [RanSource/Lib_ClientUI/Interface/ModalWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModalWindow.cpp)

- `ClCompile` `Interface\UIOuterWindow.cpp` → [RanSource/Lib_ClientUI/Interface/UIOuterWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIOuterWindow.cpp)

- `ClCompile` `Interface\UIWindowEx.cpp` → [RanSource/Lib_ClientUI/Interface/UIWindowEx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIWindowEx.cpp)

- `ClCompile` `Interface\AcademyConftDisplay.cpp` → [RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp)

- `ClCompile` `Interface\AdminMessageDisplay.cpp` → [RanSource/Lib_ClientUI/Interface/AdminMessageDisplay.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AdminMessageDisplay.cpp)

- `ClCompile` `Interface\AttendanceBookWindow.cpp` → [RanSource/Lib_ClientUI/Interface/AttendanceBookWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AttendanceBookWindow.cpp)

- `ClCompile` `Interface\AudioOption.cpp` → [RanSource/Lib_ClientUI/Interface/AudioOption.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AudioOption.cpp)

- `ClCompile` `Interface\BasicChat.cpp` → [RanSource/Lib_ClientUI/Interface/BasicChat.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChat.cpp)

- `ClCompile` `Interface\BasicChatLeftBar.cpp` → [RanSource/Lib_ClientUI/Interface/BasicChatLeftBar.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatLeftBar.cpp)

- `ClCompile` `Interface\BasicChatRightBody.cpp` → [RanSource/Lib_ClientUI/Interface/BasicChatRightBody.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.cpp)

- `ClCompile` `Interface\BasicChatRightBodyEx.cpp` → [RanSource/Lib_ClientUI/Interface/BasicChatRightBodyEx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBodyEx.cpp)

- `ClCompile` `Interface\BasicEscMenu.cpp` → [RanSource/Lib_ClientUI/Interface/BasicEscMenu.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicEscMenu.cpp)

- `ClCompile` `Interface\BasicGameMenu.cpp` → [RanSource/Lib_ClientUI/Interface/BasicGameMenu.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicGameMenu.cpp)

- `ClCompile` `Interface\BasicHWOptionWindow.cpp` → [RanSource/Lib_ClientUI/Interface/BasicHWOptionWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicHWOptionWindow.cpp)

- `ClCompile` `Interface\BasicInfoView.cpp` → [RanSource/Lib_ClientUI/Interface/BasicInfoView.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicInfoView.cpp)

- `ClCompile` `Interface\BasicLevelDisplay.cpp` → [RanSource/Lib_ClientUI/Interface/BasicLevelDisplay.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicLevelDisplay.cpp)

- `ClCompile` `Interface\BasicPotionTray.cpp` → [RanSource/Lib_ClientUI/Interface/BasicPotionTray.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicPotionTray.cpp)

- `ClCompile` `Interface\BasicQuickPotionSlot.cpp` → [RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.cpp)

- `ClCompile` `Interface\BasicQuickPotionSlotEx.cpp` → [RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlotEx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlotEx.cpp)

- `ClCompile` `Interface\BasicQuickSkillSlot.cpp` → [RanSource/Lib_ClientUI/Interface/BasicQuickSkillSlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickSkillSlot.cpp)

- `ClCompile` `Interface\BasicQuickSkillSlotEx.cpp` → [RanSource/Lib_ClientUI/Interface/BasicQuickSkillSlotEx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickSkillSlotEx.cpp)

- `ClCompile` `Interface\BasicScrollBarEx.cpp` → [RanSource/Lib_ClientUI/Interface/BasicScrollBarEx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicScrollBarEx.cpp)

- `ClCompile` `Interface\BasicSkillTray.cpp` → [RanSource/Lib_ClientUI/Interface/BasicSkillTray.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicSkillTray.cpp)

- `ClCompile` `Interface\BlockProgramAlarm.cpp` → [RanSource/Lib_ClientUI/Interface/BlockProgramAlarm.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BlockProgramAlarm.cpp)

- `ClCompile` `Interface\BonusTimeDisplay.cpp` → [RanSource/Lib_ClientUI/Interface/BonusTimeDisplay.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BonusTimeDisplay.cpp)

- `ClCompile` `Interface\BonusTimeGauge.cpp` → [RanSource/Lib_ClientUI/Interface/BonusTimeGauge.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BonusTimeGauge.cpp)

- `ClCompile` `Interface\BonusTimeType.cpp` → [RanSource/Lib_ClientUI/Interface/BonusTimeType.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BonusTimeType.cpp)

- `ClCompile` `Interface\BusWindow.cpp` → [RanSource/Lib_ClientUI/Interface/BusWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BusWindow.cpp)

- `ClCompile` `Interface\Calendar.cpp` → [RanSource/Lib_ClientUI/Interface/Calendar.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/Calendar.cpp)

- `ClCompile` `Interface\CdmRankingDisplay.cpp` → [RanSource/Lib_ClientUI/Interface/CdmRankingDisplay.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CdmRankingDisplay.cpp)

- `ClCompile` `Interface\ChatMacroWindow.cpp` → [RanSource/Lib_ClientUI/Interface/ChatMacroWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ChatMacroWindow.cpp)

- `ClCompile` `Interface\ChatShowFlag.cpp` → [RanSource/Lib_ClientUI/Interface/ChatShowFlag.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ChatShowFlag.cpp)

- `ClCompile` `Interface\ClubAnnounce.cpp` → [RanSource/Lib_ClientUI/Interface/ClubAnnounce.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ClubAnnounce.cpp)

- `ClCompile` `Interface\ClubBattle.cpp` → [RanSource/Lib_ClientUI/Interface/ClubBattle.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ClubBattle.cpp)

- `ClCompile` `Interface\ClubBattleModalWindow.cpp` → [RanSource/Lib_ClientUI/Interface/ClubBattleModalWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ClubBattleModalWindow.cpp)

- `ClCompile` `Interface\ClubMake.cpp` → [RanSource/Lib_ClientUI/Interface/ClubMake.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ClubMake.cpp)

- `ClCompile` `Interface\ClubMember.cpp` → [RanSource/Lib_ClientUI/Interface/ClubMember.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ClubMember.cpp)

- `ClCompile` `Interface\ClubUnion.cpp` → [RanSource/Lib_ClientUI/Interface/ClubUnion.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ClubUnion.cpp)

- `ClCompile` `Interface\ClubWindow.cpp` → [RanSource/Lib_ClientUI/Interface/ClubWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ClubWindow.cpp)

- `ClCompile` `Interface\ConftConfirm.cpp` → [RanSource/Lib_ClientUI/Interface/ConftConfirm.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ConftConfirm.cpp)

- `ClCompile` `Interface\ConftDisplayMan.cpp` → [RanSource/Lib_ClientUI/Interface/ConftDisplayMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ConftDisplayMan.cpp)

- `ClCompile` `Interface\ConftModalWindow.cpp` → [RanSource/Lib_ClientUI/Interface/ConftModalWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ConftModalWindow.cpp)

- `ClCompile` `Interface\ConftModalWindowMsg.cpp` → [RanSource/Lib_ClientUI/Interface/ConftModalWindowMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ConftModalWindowMsg.cpp)

- `ClCompile` `Interface\CountMsg.cpp` → [RanSource/Lib_ClientUI/Interface/CountMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CountMsg.cpp)

- `ClCompile` `Interface\DamageDisplay.cpp` → [RanSource/Lib_ClientUI/Interface/DamageDisplay.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/DamageDisplay.cpp)

- `ClCompile` `Interface\DamageDisplayMan.cpp` → [RanSource/Lib_ClientUI/Interface/DamageDisplayMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/DamageDisplayMan.cpp)

- `ClCompile` `Interface\DayBox.cpp` → [RanSource/Lib_ClientUI/Interface/DayBox.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/DayBox.cpp)

- `ClCompile` `Interface\DialogueWindow.cpp` → [RanSource/Lib_ClientUI/Interface/DialogueWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/DialogueWindow.cpp)

- `ClCompile` `Interface\EscMenuOpen.cpp` → [RanSource/Lib_ClientUI/Interface/EscMenuOpen.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/EscMenuOpen.cpp)

- `ClCompile` `Interface\FaceStyleCard.cpp` → [RanSource/Lib_ClientUI/Interface/FaceStyleCard.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FaceStyleCard.cpp)

- `ClCompile` `Interface\FriendWindow.cpp` → [RanSource/Lib_ClientUI/Interface/FriendWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindow.cpp)

- `ClCompile` `Interface\FriendWindowBlockPage.cpp` → [RanSource/Lib_ClientUI/Interface/FriendWindowBlockPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowBlockPage.cpp)

- `ClCompile` `Interface\FriendWindowNormalPage.cpp` → [RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.cpp)

- `ClCompile` `Interface\GambleAgainBox.cpp` → [RanSource/Lib_ClientUI/Interface/GambleAgainBox.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GambleAgainBox.cpp)

- `ClCompile` `Interface\GambleAnimationBox.cpp` → [RanSource/Lib_ClientUI/Interface/GambleAnimationBox.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GambleAnimationBox.cpp)

- `ClCompile` `Interface\GambleResultBox.cpp` → [RanSource/Lib_ClientUI/Interface/GambleResultBox.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GambleResultBox.cpp)

- `ClCompile` `Interface\GambleResultEvenBox.cpp` → [RanSource/Lib_ClientUI/Interface/GambleResultEvenBox.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GambleResultEvenBox.cpp)

- `ClCompile` `Interface\GambleResultOddBox.cpp` → [RanSource/Lib_ClientUI/Interface/GambleResultOddBox.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GambleResultOddBox.cpp)

- `ClCompile` `Interface\GambleSelectBox.cpp` → [RanSource/Lib_ClientUI/Interface/GambleSelectBox.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GambleSelectBox.cpp)

- `ClCompile` `Interface\GamePlayOption.cpp` → [RanSource/Lib_ClientUI/Interface/GamePlayOption.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GamePlayOption.cpp)

- `ClCompile` `Interface\GamePlayOptionMsg.cpp` → [RanSource/Lib_ClientUI/Interface/GamePlayOptionMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GamePlayOptionMsg.cpp)

- `ClCompile` `Interface\GarbageInventoryPage.cpp` → [RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryPage.cpp)

- `ClCompile` `Interface\GarbageInventoryWindow.cpp` → [RanSource/Lib_ClientUI/Interface/GarbageInventoryWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryWindow.cpp)

- `ClCompile` `Interface\GatherGauge.cpp` → [RanSource/Lib_ClientUI/Interface/GatherGauge.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp)

- `ClCompile` `Interface\GenderChangeWindow.cpp` → [RanSource/Lib_ClientUI/Interface/GenderChangeWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GenderChangeWindow.cpp)

- `ClCompile` `Interface\HairColorCard.cpp` → [RanSource/Lib_ClientUI/Interface/HairColorCard.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HairColorCard.cpp)

- `ClCompile` `Interface\HairStyleCard.cpp` → [RanSource/Lib_ClientUI/Interface/HairStyleCard.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HairStyleCard.cpp)

- `ClCompile` `Interface\HeadChatDisplay.cpp` → [RanSource/Lib_ClientUI/Interface/HeadChatDisplay.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.cpp)

- `ClCompile` `Interface\HeadChatDisplayMan.cpp` → [RanSource/Lib_ClientUI/Interface/HeadChatDisplayMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplayMan.cpp)

- `ClCompile` `Interface\HelpWindow.cpp` → [RanSource/Lib_ClientUI/Interface/HelpWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HelpWindow.cpp)

- `ClCompile` `Interface\HelpWindowWeb.cpp` → [RanSource/Lib_ClientUI/Interface/HelpWindowWeb.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HelpWindowWeb.cpp)

- `ClCompile` `Interface\InBoxWindow.cpp` → [RanSource/Lib_ClientUI/Interface/InBoxWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InBoxWindow.cpp)

- `ClCompile` `Interface\InnerInterface.cpp` → [RanSource/Lib_ClientUI/Interface/InnerInterface.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterface.cpp)

- `ClCompile` `Interface\InnerInterfaceModalMsg.cpp` → [RanSource/Lib_ClientUI/Interface/InnerInterfaceModalMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceModalMsg.cpp)

- `ClCompile` `Interface\InnerInterfaceMsg.cpp` → [RanSource/Lib_ClientUI/Interface/InnerInterfaceMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceMsg.cpp)

- `ClCompile` `Interface\InnerInterfaceSimple.cpp` → [RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp)

- `ClCompile` `Interface\InventoryPage.cpp` → [RanSource/Lib_ClientUI/Interface/InventoryPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InventoryPage.cpp)

- `ClCompile` `Interface\InventoryWindow.cpp` → [RanSource/Lib_ClientUI/Interface/InventoryWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InventoryWindow.cpp)

- `ClCompile` `Interface\ItemBankPage.cpp` → [RanSource/Lib_ClientUI/Interface/ItemBankPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemBankPage.cpp)

- `ClCompile` `Interface\ItemBankWindow.cpp` → [RanSource/Lib_ClientUI/Interface/ItemBankWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemBankWindow.cpp)

- `ClCompile` `Interface\ItemGarbage.cpp` → [RanSource/Lib_ClientUI/Interface/ItemGarbage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemGarbage.cpp)

- `ClCompile` `Interface\ItemImage.cpp` → [RanSource/Lib_ClientUI/Interface/ItemImage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemImage.cpp)

- `ClCompile` `Interface\ItemMixInventoryPage.cpp` → [RanSource/Lib_ClientUI/Interface/ItemMixInventoryPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemMixInventoryPage.cpp)

- `ClCompile` `Interface\ItemMixInventoryWindow.cpp` → [RanSource/Lib_ClientUI/Interface/ItemMixInventoryWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemMixInventoryWindow.cpp)

- `ClCompile` `Interface\ItemMixWindow.cpp` → [RanSource/Lib_ClientUI/Interface/ItemMixWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemMixWindow.cpp)

- `ClCompile` `Interface\ItemMove.cpp` → [RanSource/Lib_ClientUI/Interface/ItemMove.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemMove.cpp)

- `ClCompile` `Interface\ItemSearchResultWindow.cpp` → [RanSource/Lib_ClientUI/Interface/ItemSearchResultWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemSearchResultWindow.cpp)

- `ClCompile` `Interface\ItemShopIcon.cpp` → [RanSource/Lib_ClientUI/Interface/ItemShopIcon.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemShopIcon.cpp)

- `ClCompile` `Interface\ItemShopIconMan.cpp` → [RanSource/Lib_ClientUI/Interface/ItemShopIconMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemShopIconMan.cpp)

- `ClCompile` `Interface\ItemShopWindowWeb.cpp` → [RanSource/Lib_ClientUI/Interface/ItemShopWindowWeb.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemShopWindowWeb.cpp)

- `ClCompile` `Interface\ItemSlot.cpp` → [RanSource/Lib_ClientUI/Interface/ItemSlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemSlot.cpp)

- `ClCompile` `Interface\ItemSlotEx.cpp` → [RanSource/Lib_ClientUI/Interface/ItemSlotEx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemSlotEx.cpp)

- `ClCompile` `Interface\ItemSlotPrivateMarket.cpp` → [RanSource/Lib_ClientUI/Interface/ItemSlotPrivateMarket.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemSlotPrivateMarket.cpp)

- `ClCompile` `Interface\KeySettingWindow.cpp` → [RanSource/Lib_ClientUI/Interface/KeySettingWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/KeySettingWindow.cpp)

- `ClCompile` `Interface\LargeMapWindow.cpp` → [RanSource/Lib_ClientUI/Interface/LargeMapWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.cpp)

- `ClCompile` `Interface\LargeMapWindowEx.cpp` → [RanSource/Lib_ClientUI/Interface/LargeMapWindowEx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindowEx.cpp)

- `ClCompile` `Interface\MapMoveDisplay.cpp` → [RanSource/Lib_ClientUI/Interface/MapMoveDisplay.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MapMoveDisplay.cpp)

- `ClCompile` `Interface\MapRequireCheck.cpp` → [RanSource/Lib_ClientUI/Interface/MapRequireCheck.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MapRequireCheck.cpp)

- `ClCompile` `Interface\MarketPage.cpp` → [RanSource/Lib_ClientUI/Interface/MarketPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketPage.cpp)

- `ClCompile` `Interface\MarketWindow.cpp` → [RanSource/Lib_ClientUI/Interface/MarketWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MarketWindow.cpp)

- `ClCompile` `Interface\MiniMap.cpp` → [RanSource/Lib_ClientUI/Interface/MiniMap.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MiniMap.cpp)

- `ClCompile` `Interface\MiniMapInfo.cpp` → [RanSource/Lib_ClientUI/Interface/MiniMapInfo.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MiniMapInfo.cpp)

- `ClCompile` `Interface\MiniPartySlot.cpp` → [RanSource/Lib_ClientUI/Interface/MiniPartySlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MiniPartySlot.cpp)

- `ClCompile` `Interface\MiniPartyWindow.cpp` → [RanSource/Lib_ClientUI/Interface/MiniPartyWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MiniPartyWindow.cpp)

- `ClCompile` `Interface\NameDisplay.cpp` → [RanSource/Lib_ClientUI/Interface/NameDisplay.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.cpp)

- `ClCompile` `Interface\NameDisplayMan.cpp` → [RanSource/Lib_ClientUI/Interface/NameDisplayMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplayMan.cpp)

- `ClCompile` `Interface\PartyBuffInfo.cpp` → [RanSource/Lib_ClientUI/Interface/PartyBuffInfo.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PartyBuffInfo.cpp)

- `ClCompile` `Interface\PartyBuffInfoUnit.cpp` → [RanSource/Lib_ClientUI/Interface/PartyBuffInfoUnit.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PartyBuffInfoUnit.cpp)

- `ClCompile` `Interface\PartyModalWindow.cpp` → [RanSource/Lib_ClientUI/Interface/PartyModalWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PartyModalWindow.cpp)

- `ClCompile` `Interface\PartyModalWindowMsg.cpp` → [RanSource/Lib_ClientUI/Interface/PartyModalWindowMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PartyModalWindowMsg.cpp)

- `ClCompile` `Interface\PartySlot.cpp` → [RanSource/Lib_ClientUI/Interface/PartySlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PartySlot.cpp)

- `ClCompile` `Interface\PartyWindow.cpp` → [RanSource/Lib_ClientUI/Interface/PartyWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PartyWindow.cpp)

- `ClCompile` `Interface\PetColorCard.cpp` → [RanSource/Lib_ClientUI/Interface/PetColorCard.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetColorCard.cpp)

- `ClCompile` `Interface\PetQuickSkillSlot.cpp` → [RanSource/Lib_ClientUI/Interface/PetQuickSkillSlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetQuickSkillSlot.cpp)

- `ClCompile` `Interface\PetRebirthDialogue.cpp` → [RanSource/Lib_ClientUI/Interface/PetRebirthDialogue.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetRebirthDialogue.cpp)

- `ClCompile` `Interface\PetSkillImage.cpp` → [RanSource/Lib_ClientUI/Interface/PetSkillImage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetSkillImage.cpp)

- `ClCompile` `Interface\PetSkillPage.cpp` → [RanSource/Lib_ClientUI/Interface/PetSkillPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetSkillPage.cpp)

- `ClCompile` `Interface\PetSkillSlot.cpp` → [RanSource/Lib_ClientUI/Interface/PetSkillSlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetSkillSlot.cpp)

- `ClCompile` `Interface\PetSkillWindow.cpp` → [RanSource/Lib_ClientUI/Interface/PetSkillWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetSkillWindow.cpp)

- `ClCompile` `Interface\PetskinMixImage.cpp` → [RanSource/Lib_ClientUI/Interface/PetskinMixImage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetskinMixImage.cpp)

- `ClCompile` `Interface\PetStyleCard.cpp` → [RanSource/Lib_ClientUI/Interface/PetStyleCard.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetStyleCard.cpp)

- `ClCompile` `Interface\PetWindow.cpp` → [RanSource/Lib_ClientUI/Interface/PetWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PetWindow.cpp)

- `ClCompile` `Interface\PrivateMarketMake.cpp` → [RanSource/Lib_ClientUI/Interface/PrivateMarketMake.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketMake.cpp)

- `ClCompile` `Interface\PrivateMarketPage.cpp` → [RanSource/Lib_ClientUI/Interface/PrivateMarketPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketPage.cpp)

- `ClCompile` `Interface\PrivateMarketSellWindow.cpp` → [RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketSellWindow.cpp)

- `ClCompile` `Interface\PrivateMarketShow.cpp` → [RanSource/Lib_ClientUI/Interface/PrivateMarketShow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShow.cpp)

- `ClCompile` `Interface\PrivateMarketShowMan.cpp` → [RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.cpp)

- `ClCompile` `Interface\PrivateMarketWindow.cpp` → [RanSource/Lib_ClientUI/Interface/PrivateMarketWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketWindow.cpp)

- `ClCompile` `Interface\PtoPWindow.cpp` → [RanSource/Lib_ClientUI/Interface/PtoPWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PtoPWindow.cpp)

- `ClCompile` `Interface\QBoxButton.cpp` → [RanSource/Lib_ClientUI/Interface/QBoxButton.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/QBoxButton.cpp)

- `ClCompile` `Interface\QuestAlarm.cpp` → [RanSource/Lib_ClientUI/Interface/QuestAlarm.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/QuestAlarm.cpp)

- `ClCompile` `Interface\QuestGiftView.cpp` → [RanSource/Lib_ClientUI/Interface/QuestGiftView.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/QuestGiftView.cpp)

- `ClCompile` `Interface\QuestHelper.cpp` → [RanSource/Lib_ClientUI/Interface/QuestHelper.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/QuestHelper.cpp)

- `ClCompile` `Interface\QuestionItemDisplay.cpp` → [RanSource/Lib_ClientUI/Interface/QuestionItemDisplay.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/QuestionItemDisplay.cpp)

- `ClCompile` `Interface\QuestionItemType.cpp` → [RanSource/Lib_ClientUI/Interface/QuestionItemType.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/QuestionItemType.cpp)

- `ClCompile` `Interface\QuestList.cpp` → [RanSource/Lib_ClientUI/Interface/QuestList.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/QuestList.cpp)

- `ClCompile` `Interface\QuestMain.cpp` → [RanSource/Lib_ClientUI/Interface/QuestMain.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/QuestMain.cpp)

- `ClCompile` `Interface\QuestStep.cpp` → [RanSource/Lib_ClientUI/Interface/QuestStep.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/QuestStep.cpp)

- `ClCompile` `Interface\QuestWindow.cpp` → [RanSource/Lib_ClientUI/Interface/QuestWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/QuestWindow.cpp)

- `ClCompile` `Interface\RebirthDialogue.cpp` → [RanSource/Lib_ClientUI/Interface/RebirthDialogue.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebirthDialogue.cpp)

- `ClCompile` `Interface\RebuildInventoryPage.cpp` → [RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryPage.cpp)

- `ClCompile` `Interface\RebuildInventoryWindow.cpp` → [RanSource/Lib_ClientUI/Interface/RebuildInventoryWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/RebuildInventoryWindow.cpp)

- `ClCompile` `Interface\ReceiveNoteWindow.cpp` → [RanSource/Lib_ClientUI/Interface/ReceiveNoteWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ReceiveNoteWindow.cpp)

- `ClCompile` `Interface\SentWindow.cpp` → [RanSource/Lib_ClientUI/Interface/SentWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SentWindow.cpp)

- `ClCompile` `Interface\ShopItemSearchWindow.cpp` → [RanSource/Lib_ClientUI/Interface/ShopItemSearchWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShopItemSearchWindow.cpp)

- `ClCompile` `Interface\ShotCutBox.cpp` → [RanSource/Lib_ClientUI/Interface/ShotCutBox.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.cpp)

- `ClCompile` `Interface\SimpleHP.cpp` → [RanSource/Lib_ClientUI/Interface/SimpleHP.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SimpleHP.cpp)

- `ClCompile` `Interface\SimpleMessageMan.cpp` → [RanSource/Lib_ClientUI/Interface/SimpleMessageMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SimpleMessageMan.cpp)

- `ClCompile` `Interface\SkillFunc.cpp` → [RanSource/Lib_ClientUI/Interface/SkillFunc.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SkillFunc.cpp)

- `ClCompile` `Interface\SkillImage.cpp` → [RanSource/Lib_ClientUI/Interface/SkillImage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SkillImage.cpp)

- `ClCompile` `Interface\SkillImage33.cpp` → [RanSource/Lib_ClientUI/Interface/SkillImage33.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SkillImage33.cpp)

- `ClCompile` `Interface\SkillPage.cpp` → [RanSource/Lib_ClientUI/Interface/SkillPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SkillPage.cpp)

- `ClCompile` `Interface\SkillSlot.cpp` → [RanSource/Lib_ClientUI/Interface/SkillSlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SkillSlot.cpp)

- `ClCompile` `Interface\SkillTimeDisplay.cpp` → [RanSource/Lib_ClientUI/Interface/SkillTimeDisplay.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SkillTimeDisplay.cpp)

- `ClCompile` `Interface\SkillTimeUnit.cpp` → [RanSource/Lib_ClientUI/Interface/SkillTimeUnit.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SkillTimeUnit.cpp)

- `ClCompile` `Interface\SkillTrayTab.cpp` → [RanSource/Lib_ClientUI/Interface/SkillTrayTab.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SkillTrayTab.cpp)

- `ClCompile` `Interface\SkillWindow.cpp` → [RanSource/Lib_ClientUI/Interface/SkillWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SkillWindow.cpp)

- `ClCompile` `Interface\SkillWindowToTray.cpp` → [RanSource/Lib_ClientUI/Interface/SkillWindowToTray.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SkillWindowToTray.cpp)

- `ClCompile` `Interface\SMSSendWindow.cpp` → [RanSource/Lib_ClientUI/Interface/SMSSendWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SMSSendWindow.cpp)

- `ClCompile` `Interface\StorageChargeCard.cpp` → [RanSource/Lib_ClientUI/Interface/StorageChargeCard.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/StorageChargeCard.cpp)

- `ClCompile` `Interface\StoragePage.cpp` → [RanSource/Lib_ClientUI/Interface/StoragePage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/StoragePage.cpp)

- `ClCompile` `Interface\StorageWindow.cpp` → [RanSource/Lib_ClientUI/Interface/StorageWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/StorageWindow.cpp)

- `ClCompile` `Interface\SubMasterSet.cpp` → [RanSource/Lib_ClientUI/Interface/SubMasterSet.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SubMasterSet.cpp)

- `ClCompile` `Interface\SystemMessageDisplay.cpp` → [RanSource/Lib_ClientUI/Interface/SystemMessageDisplay.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SystemMessageDisplay.cpp)

- `ClCompile` `Interface\SystemMessageWindow.cpp` → [RanSource/Lib_ClientUI/Interface/SystemMessageWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SystemMessageWindow.cpp)

- `ClCompile` `Interface\TargetInfoDisplay.cpp` → [RanSource/Lib_ClientUI/Interface/TargetInfoDisplay.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/TargetInfoDisplay.cpp)

- `ClCompile` `Interface\TaxiWindow.cpp` → [RanSource/Lib_ClientUI/Interface/TaxiWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/TaxiWindow.cpp)

- `ClCompile` `Interface\ThaiCCafeMark.cpp` → [RanSource/Lib_ClientUI/Interface/ThaiCCafeMark.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ThaiCCafeMark.cpp)

- `ClCompile` `Interface\TradeControlPage.cpp` → [RanSource/Lib_ClientUI/Interface/TradeControlPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/TradeControlPage.cpp)

- `ClCompile` `Interface\TradeInventoryPage.cpp` → [RanSource/Lib_ClientUI/Interface/TradeInventoryPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/TradeInventoryPage.cpp)

- `ClCompile` `Interface\TradeInventoryWindow.cpp` → [RanSource/Lib_ClientUI/Interface/TradeInventoryWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/TradeInventoryWindow.cpp)

- `ClCompile` `Interface\TradePage.cpp` → [RanSource/Lib_ClientUI/Interface/TradePage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/TradePage.cpp)

- `ClCompile` `Interface\TradeWindow.cpp` → [RanSource/Lib_ClientUI/Interface/TradeWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/TradeWindow.cpp)

- `ClCompile` `Interface\UIItemInfoLoader.cpp` → [RanSource/Lib_ClientUI/Interface/UIItemInfoLoader.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIItemInfoLoader.cpp)

- `ClCompile` `Interface\UILeftTopGroup.cpp` → [RanSource/Lib_ClientUI/Interface/UILeftTopGroup.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UILeftTopGroup.cpp)

- `ClCompile` `Interface\UISkillInfoLoader.cpp` → [RanSource/Lib_ClientUI/Interface/UISkillInfoLoader.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UISkillInfoLoader.cpp)

- `ClCompile` `Interface\VehicleWindow.cpp` → [RanSource/Lib_ClientUI/Interface/VehicleWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VehicleWindow.cpp)

- `ClCompile` `Interface\VideoOption.cpp` → [RanSource/Lib_ClientUI/Interface/VideoOption.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VideoOption.cpp)

- `ClCompile` `Interface\VideoOptionMsg.cpp` → [RanSource/Lib_ClientUI/Interface/VideoOptionMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VideoOptionMsg.cpp)

- `ClCompile` `Interface\VNGainSysGauge.cpp` → [RanSource/Lib_ClientUI/Interface/VNGainSysGauge.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysGauge.cpp)

- `ClCompile` `Interface\VNGainSysInventory.cpp` → [RanSource/Lib_ClientUI/Interface/VNGainSysInventory.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysInventory.cpp)

- `ClCompile` `Interface\VNGainSysPage.cpp` → [RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/VNGainSysPage.cpp)

- `ClCompile` `Interface\WaitServerDialogue.cpp` → [RanSource/Lib_ClientUI/Interface/WaitServerDialogue.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitServerDialogue.cpp)

- `ClCompile` `Interface\WarningMsg.cpp` → [RanSource/Lib_ClientUI/Interface/WarningMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WarningMsg.cpp)

- `ClCompile` `Interface\WeaponDisplay.cpp` → [RanSource/Lib_ClientUI/Interface/WeaponDisplay.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WeaponDisplay.cpp)

- `ClCompile` `Interface\WriteNoteWindow.cpp` → [RanSource/Lib_ClientUI/Interface/WriteNoteWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WriteNoteWindow.cpp)

- `ClCompile` `Interface\LoadingMapThread.cpp` → [RanSource/Lib_ClientUI/Interface/LoadingMapThread.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LoadingMapThread.cpp)

- `ClCompile` `Interface\LoadingThread.cpp` → [RanSource/Lib_ClientUI/Interface/LoadingThread.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LoadingThread.cpp)

- `ClCompile` `Interface\LoginPage.cpp` → [RanSource/Lib_ClientUI/Interface/LoginPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LoginPage.cpp)

- `ClCompile` `Interface\MessageWindow.cpp` → [RanSource/Lib_ClientUI/Interface/MessageWindow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/MessageWindow.cpp)

- `ClCompile` `Interface\OuterInterface.cpp` → [RanSource/Lib_ClientUI/Interface/OuterInterface.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.cpp)

- `ClCompile` `Interface\OuterInterfaceModalMsg.cpp` → [RanSource/Lib_ClientUI/Interface/OuterInterfaceModalMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterfaceModalMsg.cpp)

- `ClCompile` `Interface\OuterInterfaceMsg.cpp` → [RanSource/Lib_ClientUI/Interface/OuterInterfaceMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterfaceMsg.cpp)

- `ClCompile` `Interface\OuterInterfaceSimple.cpp` → [RanSource/Lib_ClientUI/Interface/OuterInterfaceSimple.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterfaceSimple.cpp)

- `ClCompile` `Interface\PassKeyboard.cpp` → [RanSource/Lib_ClientUI/Interface/PassKeyboard.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PassKeyboard.cpp)

- `ClCompile` `Interface\SecPassCheckPage.cpp` → [RanSource/Lib_ClientUI/Interface/SecPassCheckPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SecPassCheckPage.cpp)

- `ClCompile` `Interface\SecPassSetPage.cpp` → [RanSource/Lib_ClientUI/Interface/SecPassSetPage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/SecPassSetPage.cpp)

- `ClCompile` `Interface\WaitDialogue.cpp` → [RanSource/Lib_ClientUI/Interface/WaitDialogue.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.cpp)

- `ClCompile` `Interface\GameTextControl.cpp` → [RanSource/Lib_ClientUI/Interface/GameTextControl.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GameTextControl.cpp)

- `ClCompile` `Interface\UITextControl.cpp` → [RanSource/Lib_ClientUI/Interface/UITextControl.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UITextControl.cpp)
