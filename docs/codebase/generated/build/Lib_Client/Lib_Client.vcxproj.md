# RanSource/Lib_Client/Lib_Client.vcxproj

Source: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)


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
- `TargetName`: `Lib_Client`

### PropertyGroup `"<string>"=="<string>"`
- `OutDir`: `..\_Bin\Data`
- `IntDir`: `$(SolutionDir)_Build\$(Configuration)\$(ProjectName)\`
- `TargetName`: `RanClientD`

### ItemDefinitionGroup `"<string>"=="<string>"`
- `PrecompiledHeader`: `Use`
- `Optimization`: `MaxSpeed`
- `PreprocessorDefinitions`: `WIN32;NDEBUG;_LIB;%(PreprocessorDefinitions)`
- `PrecompiledHeaderFile`: `stdafx.h`
- `AdditionalIncludeDirectories`: `./;./G-Logic;./NpcTalk;../Lib_Engine;../Lib_Engine/Common;../Lib_Engine/DxCommon;../Lib_Engine/DxCommon9;../Lib_Engine/DxEffect;../Lib_Engine/DxEffect/Char;../Lib_Engine/DxEffect/EffAni;../Lib_Engine/DxEffect/EffKeep;../Lib_Engine/DxEffect/EffProj;../Lib_Engine/DxEffect/Single;../Lib_Engine/DxFrame;../Lib_Engine/DxOctree;../Lib_Engine/Meshs;../Lib_Engine/DxSound;../Lib_Engine/G-Logic;../Lib_Engine/GUInterface;../Lib_Engine/Utils;../Lib_Helper;../Lib_Network;../Lib_ClientUI/Interface;../Tik/DXInclude;../Tik/DXLib;../Tik/Include;../Tik/Library;../Tik/TbbLib`
- `SubSystem`: `Windows`

### ItemDefinitionGroup `"<string>"=="<string>"`
- `PrecompiledHeader`: `Use`
- `Optimization`: `Disabled`
- `PreprocessorDefinitions`: `WIN32;_DEBUG;_LIB;%(PreprocessorDefinitions)`
- `PrecompiledHeaderFile`: `stdafx.h`
- `AdditionalIncludeDirectories`: `./;./Sources;./Sources/DbAction;./Sources/G-Logic;./Sources/G-Logic/Client;./Sources/G-Logic/Data;./Sources/G-Logic/GLMsg;./Sources/G-Logic/Npc;./Sources/G-Logic/Quest;./Sources/G-Logic/Server;../Lib_Engine/Sources;../Lib_Engine/Sources/Common;../Lib_Engine/Sources/DxCommon;../Lib_Engine/Sources/DxCommon9;../Lib_Engine/Sources/DxEffect;../Lib_Engine/Sources/DxLand;../Lib_Engine/Sources/DxMeshs;../Lib_Engine/Sources/DxTools;../Lib_Engine/Sources/G-Logic;../Lib_EngineSound/Sources;../Lib_EngineSound/Sources/DxSound;../Lib_EngineSound/Sources/ogg;../Lib_EngineSound/Sources/vorbis;../Lib_Helper/Sources;../Lib_Helper/Sources/ExLibs;../[Lib]__NetClient/Sources;../Lib_Network/Sources;../Lib_ClientUI/Sources/ControlExUI;../Lib_ClientUI/Sources/InnerUI;../Lib_ClientUI/Sources/LoaderUI;../Lib_ClientUI/Sources/OuterUI;../Lib_ClientUI/Sources/TextUI;../Dependency/common;../Dependency/directx;../Dependency/lzo;../Dependency/NetGlobal;../Dependency/tbblib/Include`
- `SubSystem`: `Windows`

### ItemGroup `(all)`
- `PrecompiledHeader`: `Create`
- `PrecompiledHeader`: `Create`


## Project membership and references


- `ProjectConfiguration` `Debug\|Win32`

- `ProjectConfiguration` `Release\|Win32`

- `ClInclude` `G-Logic\GLActivity.h` → [RanSource/Lib_Client/G-Logic/GLActivity.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivity.h)

- `ClInclude` `G-Logic\GLActivityData.h` → [RanSource/Lib_Client/G-Logic/GLActivityData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityData.h)

- `ClInclude` `G-Logic\GLActivityDefine.h` → [RanSource/Lib_Client/G-Logic/GLActivityDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h)

- `ClInclude` `G-Logic\GLBikeColorDef.h` → [RanSource/Lib_Client/G-Logic/GLBikeColorDef.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h)

- `ClInclude` `G-Logic\GLContrlActivityMsg.h` → [RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h)

- `ClInclude` `G-Logic\GLContrlCaptureTheFlagMsg.h` → [RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h)

- `ClInclude` `G-Logic\GLContrlCaptureTheFlagMsgEnum.h` → [RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsgEnum.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsgEnum.h)

- `ClInclude` `G-Logic\GLContrlInvenMsgEnum.h` → [RanSource/Lib_Client/G-Logic/GLContrlInvenMsgEnum.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsgEnum.h)

- `ClInclude` `G-Logic\GLContrlPassengerMsg.h` → [RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h)

- `ClInclude` `G-Logic\GLContrlPcMsg2.h` → [RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h)

- `ClInclude` `G-Logic\GLContrlPcMsgEnum.h` → [RanSource/Lib_Client/G-Logic/GLContrlPcMsgEnum.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsgEnum.h)

- `ClInclude` `G-Logic\GLContrlSchoolWarsMsg.h` → [RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h)

- `ClInclude` `G-Logic\GLContrlSchoolWarsMsgEnum.h` → [RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsgEnum.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsgEnum.h)

- `ClInclude` `G-Logic\GLContrlTyrannyMsg.h` → [RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h)

- `ClInclude` `G-Logic\GLContrlTyrannyMsgEnum.h` → [RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsgEnum.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsgEnum.h)

- `ClInclude` `G-Logic\GLCrowDataAction.h` → [RanSource/Lib_Client/G-Logic/GLCrowDataAction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataAction.h)

- `ClInclude` `G-Logic\GLCrowDataAttack.h` → [RanSource/Lib_Client/G-Logic/GLCrowDataAttack.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataAttack.h)

- `ClInclude` `G-Logic\GLCrowDataBasic.h` → [RanSource/Lib_Client/G-Logic/GLCrowDataBasic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.h)

- `ClInclude` `G-Logic\GLCrowDataGen.h` → [RanSource/Lib_Client/G-Logic/GLCrowDataGen.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataGen.h)

- `ClInclude` `G-Logic\GLCrowDataItemExchange.h` → [RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h)

- `ClInclude` `G-Logic\GLCrowDataNPCShop.h` → [RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h)

- `ClInclude` `G-Logic\GLDescriptionFile.h` → [RanSource/Lib_Client/G-Logic/GLDescriptionFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLDescriptionFile.h)

- `ClInclude` `G-Logic\GLFactData.h` → [RanSource/Lib_Client/G-Logic/GLFactData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h)

- `ClInclude` `G-Logic\GLItemBasic.h` → [RanSource/Lib_Client/G-Logic/GLItemBasic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemBasic.h)

- `ClInclude` `G-Logic\GLItemBox.h` → [RanSource/Lib_Client/G-Logic/GLItemBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemBox.h)

- `ClInclude` `G-Logic\GLItemDefEX.h` → [RanSource/Lib_Client/G-Logic/GLItemDefEX.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemDefEX.h)

- `ClInclude` `G-Logic\GLItemDrug.h` → [RanSource/Lib_Client/G-Logic/GLItemDrug.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemDrug.h)

- `ClInclude` `G-Logic\GLItemGenerate.h` → [RanSource/Lib_Client/G-Logic/GLItemGenerate.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemGenerate.h)

- `ClInclude` `G-Logic\GLItemGrinding.h` → [RanSource/Lib_Client/G-Logic/GLItemGrinding.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemGrinding.h)

- `ClInclude` `G-Logic\GLItemLink.h` → [RanSource/Lib_Client/G-Logic/GLItemLink.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h)

- `ClInclude` `G-Logic\GLItemMix.h` → [RanSource/Lib_Client/G-Logic/GLItemMix.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMix.h)

- `ClInclude` `G-Logic\GLItemPet.h` → [RanSource/Lib_Client/G-Logic/GLItemPet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemPet.h)

- `ClInclude` `G-Logic\GLItemPetSkin.h` → [RanSource/Lib_Client/G-Logic/GLItemPetSkin.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemPetSkin.h)

- `ClInclude` `G-Logic\GLItemQuestion.h` → [RanSource/Lib_Client/G-Logic/GLItemQuestion.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemQuestion.h)

- `ClInclude` `G-Logic\GLItemRandomBox.h` → [RanSource/Lib_Client/G-Logic/GLItemRandomBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemRandomBox.h)

- `ClInclude` `G-Logic\GLItemRandomOption.h` → [RanSource/Lib_Client/G-Logic/GLItemRandomOption.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemRandomOption.h)

- `ClInclude` `G-Logic\GLItemRVCard.h` → [RanSource/Lib_Client/G-Logic/GLItemRVCard.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemRVCard.h)

- `ClInclude` `G-Logic\GLItemSkillBook.h` → [RanSource/Lib_Client/G-Logic/GLItemSkillBook.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemSkillBook.h)

- `ClInclude` `G-Logic\GLItemSuit.h` → [RanSource/Lib_Client/G-Logic/GLItemSuit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemSuit.h)

- `ClInclude` `G-Logic\GLItemVehicle.h` → [RanSource/Lib_Client/G-Logic/GLItemVehicle.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemVehicle.h)

- `ClInclude` `G-Logic\GLLevelEtcFunction.h` → [RanSource/Lib_Client/G-Logic/GLLevelEtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLevelEtcFunction.h)

- `ClInclude` `G-Logic\GLLevelHead.h` → [RanSource/Lib_Client/G-Logic/GLLevelHead.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLevelHead.h)

- `ClInclude` `G-Logic\GLLevelRequire.h` → [RanSource/Lib_Client/G-Logic/GLLevelRequire.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLevelRequire.h)

- `ClInclude` `G-Logic\GLMapNode.h` → [RanSource/Lib_Client/G-Logic/GLMapNode.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h)

- `ClInclude` `G-Logic\GLNote.h` → [RanSource/Lib_Client/G-Logic/GLNote.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLNote.h)

- `ClInclude` `G-Logic\GLPassenger\GLPassenger.h` → [RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h)

- `ClInclude` `G-Logic\GLPassenger\GLPassengerClient.h` → [RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h)

- `ClInclude` `G-Logic\GLProcessInfo.h` → [RanSource/Lib_Client/G-Logic/GLProcessInfo.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLProcessInfo.h)

- `ClInclude` `G-Logic\GLProductDefine.h` → [RanSource/Lib_Client/G-Logic/GLProductDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLProductDefine.h)

- `ClInclude` `G-Logic\GLPVPCaptureTheFlag.h` → [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h)

- `ClInclude` `G-Logic\GLPVPCaptureTheFlagAgent.h` → [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagAgent.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagAgent.h)

- `ClInclude` `G-Logic\GLPVPCaptureTheFlagClient.h` → [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h)

- `ClInclude` `G-Logic\GLPVPCaptureTheFlagData.h` → [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h)

- `ClInclude` `G-Logic\GLPVPCaptureTheFlagDefine.h` → [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h)

- `ClInclude` `G-Logic\GLPVPCaptureTheFlagField.h` → [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagField.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagField.h)

- `ClInclude` `G-Logic\GLPVPSchoolWars.h` → [RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h)

- `ClInclude` `G-Logic\GLPVPSchoolWarsAgent.h` → [RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h)

- `ClInclude` `G-Logic\GLPVPSchoolWarsClient.h` → [RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsClient.h)

- `ClInclude` `G-Logic\GLPVPSchoolWarsData.h` → [RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h)

- `ClInclude` `G-Logic\GLPVPSchoolWarsDefine.h` → [RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsDefine.h)

- `ClInclude` `G-Logic\GLPVPSchoolWarsField.h` → [RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsField.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsField.h)

- `ClInclude` `G-Logic\GLPVPTyranny.h` → [RanSource/Lib_Client/G-Logic/GLPVPTyranny.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h)

- `ClInclude` `G-Logic\GLPVPTyrannyAgent.h` → [RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h)

- `ClInclude` `G-Logic\GLPVPTyrannyClient.h` → [RanSource/Lib_Client/G-Logic/GLPVPTyrannyClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyClient.h)

- `ClInclude` `G-Logic\GLPVPTyrannyData.h` → [RanSource/Lib_Client/G-Logic/GLPVPTyrannyData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyData.h)

- `ClInclude` `G-Logic\GLPVPTyrannyDefine.h` → [RanSource/Lib_Client/G-Logic/GLPVPTyrannyDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyDefine.h)

- `ClInclude` `G-Logic\GLPVPTyrannyField.h` → [RanSource/Lib_Client/G-Logic/GLPVPTyrannyField.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyField.h)

- `ClInclude` `G-Logic\GLQuestGenItem.h` → [RanSource/Lib_Client/G-Logic/GLQuestGenItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestGenItem.h)

- `ClInclude` `G-Logic\GLQuestStart.h` → [RanSource/Lib_Client/G-Logic/GLQuestStart.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStart.h)

- `ClInclude` `G-Logic\GLQuestStep.h` → [RanSource/Lib_Client/G-Logic/GLQuestStep.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h)

- `ClInclude` `G-Logic\GLSkillApply.h` → [RanSource/Lib_Client/G-Logic/GLSkillApply.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h)

- `ClInclude` `G-Logic\GLSkillBasic.h` → [RanSource/Lib_Client/G-Logic/GLSkillBasic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillBasic.h)

- `ClInclude` `G-Logic\GLSkillDefine.h` → [RanSource/Lib_Client/G-Logic/GLSkillDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillDefine.h)

- `ClInclude` `G-Logic\GLSkillExData.h` → [RanSource/Lib_Client/G-Logic/GLSkillExData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h)

- `ClInclude` `G-Logic\GLSkillLearn.h` → [RanSource/Lib_Client/G-Logic/GLSkillLearn.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillLearn.h)

- `ClInclude` `G-Logic\GLSkillSpecial.h` → [RanSource/Lib_Client/G-Logic/GLSkillSpecial.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillSpecial.h)

- `ClInclude` `G-Logic\GLStrikeSelector.h` → [RanSource/Lib_Client/G-Logic/GLStrikeSelector.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeSelector.h)

- `ClInclude` `G-Logic\GLSummonData.h` → [RanSource/Lib_Client/G-Logic/GLSummonData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummonData.h)

- `ClInclude` `G-Logic\GLSummonDef.h` → [RanSource/Lib_Client/G-Logic/GLSummonDef.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummonDef.h)

- `ClInclude` `G-Logic\GLTaxiData.h` → [RanSource/Lib_Client/G-Logic/GLTaxiData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTaxiData.h)

- `ClInclude` `G-Logic\PKRankData.h` → [RanSource/Lib_Client/G-Logic/PKRankData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h)

- `ClInclude` `LG7DLL.h` → [RanSource/Lib_Client/LG7DLL.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/LG7DLL.h)

- `ClInclude` `NpcTalk\NpcTalkData.h` → [RanSource/Lib_Client/NpcTalk/NpcTalkData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h)

- `ClInclude` `stdafx.h` → [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h)

- `ClInclude` `ClientApex.h` → [RanSource/Lib_Client/ClientApex.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.h)

- `ClInclude` `DbActionLogic.h` → [RanSource/Lib_Client/DbActionLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.h)

- `ClInclude` `DxCharSham.h` → [RanSource/Lib_Client/DxCharSham.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxCharSham.h)

- `ClInclude` `DxGameStage.h` → [RanSource/Lib_Client/DxGameStage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h)

- `ClInclude` `DxGlobalStage.h` → [RanSource/Lib_Client/DxGlobalStage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGlobalStage.h)

- `ClInclude` `dxincommand.h` → [RanSource/Lib_Client/dxincommand.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/dxincommand.h)

- `ClInclude` `DxLobyStage.h` → [RanSource/Lib_Client/DxLobyStage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h)

- `ClInclude` `DxParamSet.h` → [RanSource/Lib_Client/DxParamSet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxParamSet.h)

- `ClInclude` `DxServerInstance.h` → [RanSource/Lib_Client/DxServerInstance.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxServerInstance.h)

- `ClInclude` `DxStage.h` → [RanSource/Lib_Client/DxStage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxStage.h)

- `ClInclude` `G-Logic\GLAnyPet.h` → [RanSource/Lib_Client/G-Logic/GLAnyPet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h)

- `ClInclude` `G-Logic\GLAnySummon.h` → [RanSource/Lib_Client/G-Logic/GLAnySummon.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnySummon.h)

- `ClInclude` `G-Logic\GLCharacter.h` → [RanSource/Lib_Client/G-Logic/GLCharacter.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.h)

- `ClInclude` `G-Logic\GLCharClient.h` → [RanSource/Lib_Client/G-Logic/GLCharClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.h)

- `ClInclude` `G-Logic\GLCOPY.h` → [RanSource/Lib_Client/G-Logic/GLCOPY.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCOPY.h)

- `ClInclude` `G-Logic\GLCrowClient.h` → [RanSource/Lib_Client/G-Logic/GLCrowClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.h)

- `ClInclude` `G-Logic\GLCrowRenList.h` → [RanSource/Lib_Client/G-Logic/GLCrowRenList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowRenList.h)

- `ClInclude` `G-Logic\GLFactEffect.h` → [RanSource/Lib_Client/G-Logic/GLFactEffect.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h)

- `ClInclude` `G-Logic\GLFriendClient.h` → [RanSource/Lib_Client/G-Logic/GLFriendClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFriendClient.h)

- `ClInclude` `G-Logic\GLGaeaClient.h` → [RanSource/Lib_Client/G-Logic/GLGaeaClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.h)

- `ClInclude` `G-Logic\GLLandManClient.h` → [RanSource/Lib_Client/G-Logic/GLLandManClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h)

- `ClInclude` `G-Logic\GLMaterialClient.h` → [RanSource/Lib_Client/G-Logic/GLMaterialClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterialClient.h)

- `ClInclude` `G-Logic\GLPartyClient.h` → [RanSource/Lib_Client/G-Logic/GLPartyClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPartyClient.h)

- `ClInclude` `G-Logic\GLPetClient.h` → [RanSource/Lib_Client/G-Logic/GLPetClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h)

- `ClInclude` `G-Logic\GLSummonClient.h` → [RanSource/Lib_Client/G-Logic/GLSummonClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummonClient.h)

- `ClInclude` `G-Logic\GLTradeClient.h` → [RanSource/Lib_Client/G-Logic/GLTradeClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h)

- `ClInclude` `G-Logic\Emoticon.h` → [RanSource/Lib_Client/G-Logic/Emoticon.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/Emoticon.h)

- `ClInclude` `G-Logic\GLBusData.h` → [RanSource/Lib_Client/G-Logic/GLBusData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBusData.h)

- `ClInclude` `G-Logic\GLBusList.h` → [RanSource/Lib_Client/G-Logic/GLBusList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBusList.h)

- `ClInclude` `G-Logic\GLBusStation.h` → [RanSource/Lib_Client/G-Logic/GLBusStation.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBusStation.h)

- `ClInclude` `G-Logic\GLCDMDefine.h` → [RanSource/Lib_Client/G-Logic/GLCDMDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h)

- `ClInclude` `G-Logic\GLCharData.h` → [RanSource/Lib_Client/G-Logic/GLCharData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharData.h)

- `ClInclude` `G-Logic\GLClubMan.h` → [RanSource/Lib_Client/G-Logic/GLClubMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h)

- `ClInclude` `G-Logic\GLCommentFile.h` → [RanSource/Lib_Client/G-Logic/GLCommentFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCommentFile.h)

- `ClInclude` `G-Logic\GLCrowData.h` → [RanSource/Lib_Client/G-Logic/GLCrowData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowData.h)

- `ClInclude` `G-Logic\GLItem.h` → [RanSource/Lib_Client/G-Logic/GLItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.h)

- `ClInclude` `G-Logic\GLItemDef.h` → [RanSource/Lib_Client/G-Logic/GLItemDef.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemDef.h)

- `ClInclude` `G-Logic\GLItemMan.h` → [RanSource/Lib_Client/G-Logic/GLItemMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMan.h)

- `ClInclude` `G-Logic\GLItemMixMan.h` → [RanSource/Lib_Client/G-Logic/GLItemMixMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h)

- `ClInclude` `G-Logic\GLLevelFile.h` → [RanSource/Lib_Client/G-Logic/GLLevelFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLevelFile.h)

- `ClInclude` `G-Logic\GLMapList.h` → [RanSource/Lib_Client/G-Logic/GLMapList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapList.h)

- `ClInclude` `G-Logic\GLogicData.h` → [RanSource/Lib_Client/G-Logic/GLogicData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h)

- `ClInclude` `G-Logic\GLPrivateMarket.h` → [RanSource/Lib_Client/G-Logic/GLPrivateMarket.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h)

- `ClInclude` `G-Logic\GLSkill.h` → [RanSource/Lib_Client/G-Logic/GLSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkill.h)

- `ClInclude` `G-Logic\GLStringTable.h` → [RanSource/Lib_Client/G-Logic/GLStringTable.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStringTable.h)

- `ClInclude` `G-Logic\GLTaxiStation.h` → [RanSource/Lib_Client/G-Logic/GLTaxiStation.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTaxiStation.h)

- `ClInclude` `G-Logic\GLARoundSlot.h` → [RanSource/Lib_Client/G-Logic/GLARoundSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.h)

- `ClInclude` `G-Logic\GLCharDefine.h` → [RanSource/Lib_Client/G-Logic/GLCharDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharDefine.h)

- `ClInclude` `G-Logic\GLInventory.h` → [RanSource/Lib_Client/G-Logic/GLInventory.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLInventory.h)

- `ClInclude` `G-Logic\GLLandMark.h` → [RanSource/Lib_Client/G-Logic/GLLandMark.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMark.h)

- `ClInclude` `G-Logic\GLMapAxisInfo.h` → [RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h)

- `ClInclude` `G-Logic\GLMobSchedule.h` → [RanSource/Lib_Client/G-Logic/GLMobSchedule.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h)

- `ClInclude` `G-Logic\GLMoney.h` → [RanSource/Lib_Client/G-Logic/GLMoney.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMoney.h)

- `ClInclude` `G-Logic\GLContrlBaseMsg.h` → [RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h)

- `ClInclude` `G-Logic\GLContrlCharJoinMsg.h` → [RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h)

- `ClInclude` `G-Logic\GLContrlClubMsg.h` → [RanSource/Lib_Client/G-Logic/GLContrlClubMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlClubMsg.h)

- `ClInclude` `G-Logic\GLContrlConflictMsg.h` → [RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h)

- `ClInclude` `G-Logic\GLContrlCrowMsg.h` → [RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h)

- `ClInclude` `G-Logic\GLContrlFriendMsg.h` → [RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h)

- `ClInclude` `G-Logic\GLContrlInDunMsg.h` → [RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInDunMsg.h)

- `ClInclude` `G-Logic\GLContrlInvenMsg.h` → [RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlInvenMsg.h)

- `ClInclude` `G-Logic\GLContrlMsg.h` → [RanSource/Lib_Client/G-Logic/GLContrlMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlMsg.h)

- `ClInclude` `G-Logic\GLContrlNpcMsg.h` → [RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlNpcMsg.h)

- `ClInclude` `G-Logic\GLContrlPartyMsg.h` → [RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h)

- `ClInclude` `G-Logic\GLContrlPcMsg.h` → [RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h)

- `ClInclude` `G-Logic\GLContrlPetMsg.h` → [RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h)

- `ClInclude` `G-Logic\GLContrlPrivateMarket.h` → [RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h)

- `ClInclude` `G-Logic\GLContrlQuestMsg.h` → [RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h)

- `ClInclude` `G-Logic\GLContrlServerMsg.h` → [RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlServerMsg.h)

- `ClInclude` `G-Logic\GLContrlSkillMsg.h` → [RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h)

- `ClInclude` `G-Logic\GLContrlSummonMsg.h` → [RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h)

- `ClInclude` `G-Logic\GLContrlTradeMsg.h` → [RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h)

- `ClInclude` `G-Logic\GLogicEx.h` → [RanSource/Lib_Client/G-Logic/GLogicEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h)

- `ClInclude` `G-Logic\GLPet.h` → [RanSource/Lib_Client/G-Logic/GLPet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPet.h)

- `ClInclude` `G-Logic\GLStrikeM.h` → [RanSource/Lib_Client/G-Logic/GLStrikeM.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h)

- `ClInclude` `G-Logic\GLSummon.h` → [RanSource/Lib_Client/G-Logic/GLSummon.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h)

- `ClInclude` `G-Logic\GLVEHICLE.h` → [RanSource/Lib_Client/G-Logic/GLVEHICLE.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h)

- `ClInclude` `NpcTalk\NpcDialogue.h` → [RanSource/Lib_Client/NpcTalk/NpcDialogue.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h)

- `ClInclude` `NpcTalk\NpcDialogueCase.h` → [RanSource/Lib_Client/NpcTalk/NpcDialogueCase.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogueCase.h)

- `ClInclude` `NpcTalk\NpcDialogueSet.h` → [RanSource/Lib_Client/NpcTalk/NpcDialogueSet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogueSet.h)

- `ClInclude` `NpcTalk\NpcTalk.h` → [RanSource/Lib_Client/NpcTalk/NpcTalk.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalk.h)

- `ClInclude` `NpcTalk\NpcTalkCondition.h` → [RanSource/Lib_Client/NpcTalk/NpcTalkCondition.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkCondition.h)

- `ClInclude` `NpcTalk\NpcTalkControl.h` → [RanSource/Lib_Client/NpcTalk/NpcTalkControl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkControl.h)

- `ClInclude` `G-Logic\GLQuest.h` → [RanSource/Lib_Client/G-Logic/GLQuest.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.h)

- `ClInclude` `G-Logic\GLQuestMan.h` → [RanSource/Lib_Client/G-Logic/GLQuestMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestMan.h)

- `ClInclude` `G-Logic\GLQuestPlay.h` → [RanSource/Lib_Client/G-Logic/GLQuestPlay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h)

- `ClInclude` `G-Logic\GLACTOR.h` → [RanSource/Lib_Client/G-Logic/GLACTOR.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLACTOR.h)

- `ClInclude` `G-Logic\GLAgentServer.h` → [RanSource/Lib_Client/G-Logic/GLAgentServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServer.h)

- `ClInclude` `G-Logic\GLAGLandMan.h` → [RanSource/Lib_Client/G-Logic/GLAGLandMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAGLandMan.h)

- `ClInclude` `G-Logic\GLAutoLevel.h` → [RanSource/Lib_Client/G-Logic/GLAutoLevel.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoLevel.h)

- `ClInclude` `G-Logic\GLAutoLevelMan.h` → [RanSource/Lib_Client/G-Logic/GLAutoLevelMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoLevelMan.h)

- `ClInclude` `G-Logic\GLChar.h` → [RanSource/Lib_Client/G-Logic/GLChar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.h)

- `ClInclude` `G-Logic\GLCharAG.h` → [RanSource/Lib_Client/G-Logic/GLCharAG.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h)

- `ClInclude` `G-Logic\GLClubDeathMatch.h` → [RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h)

- `ClInclude` `G-Logic\GLCrow.h` → [RanSource/Lib_Client/G-Logic/GLCrow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.h)

- `ClInclude` `G-Logic\GLEventProc.h` → [RanSource/Lib_Client/G-Logic/GLEventProc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLEventProc.h)

- `ClInclude` `G-Logic\GLFreePK.h` → [RanSource/Lib_Client/G-Logic/GLFreePK.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFreePK.h)

- `ClInclude` `G-Logic\GLGaeaServer.h` → [RanSource/Lib_Client/G-Logic/GLGaeaServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.h)

- `ClInclude` `G-Logic\GLGuidance.h` → [RanSource/Lib_Client/G-Logic/GLGuidance.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h)

- `ClInclude` `G-Logic\GLITEMLMT.h` → [RanSource/Lib_Client/G-Logic/GLITEMLMT.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h)

- `ClInclude` `G-Logic\GLLandMan.h` → [RanSource/Lib_Client/G-Logic/GLLandMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h)

- `ClInclude` `G-Logic\GLMaterial.h` → [RanSource/Lib_Client/G-Logic/GLMaterial.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h)

- `ClInclude` `G-Logic\GLParty.h` → [RanSource/Lib_Client/G-Logic/GLParty.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLParty.h)

- `ClInclude` `G-Logic\GLPartyField.h` → [RanSource/Lib_Client/G-Logic/GLPartyField.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPartyField.h)

- `ClInclude` `G-Logic\GLPartyFieldMan.h` → [RanSource/Lib_Client/G-Logic/GLPartyFieldMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPartyFieldMan.h)

- `ClInclude` `G-Logic\GLPartyMan.h` → [RanSource/Lib_Client/G-Logic/GLPartyMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPartyMan.h)

- `ClInclude` `G-Logic\GLPetField.h` → [RanSource/Lib_Client/G-Logic/GLPetField.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetField.h)

- `ClInclude` `G-Logic\GLSchoolFreePK.h` → [RanSource/Lib_Client/G-Logic/GLSchoolFreePK.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.h)

- `ClInclude` `G-Logic\GLSummonField.h` → [RanSource/Lib_Client/G-Logic/GLSummonField.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummonField.h)

- `ClInclude` `G-Logic\GLTrade.h` → [RanSource/Lib_Client/G-Logic/GLTrade.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTrade.h)

- `ClInclude` `G-Logic\stl_Func.h` → [RanSource/Lib_Client/G-Logic/stl_Func.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/stl_Func.h)

- `ClCompile` `DbActionLogicEquipmentLock.cpp` → [RanSource/Lib_Client/DbActionLogicEquipmentLock.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicEquipmentLock.cpp)

- `ClCompile` `DxLobyStageCreateChar.cpp` → [RanSource/Lib_Client/DxLobyStageCreateChar.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp)

- `ClCompile` `DxLobyStageSelectChar.cpp` → [RanSource/Lib_Client/DxLobyStageSelectChar.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp)

- `ClCompile` `G-Logic\GLActivity.cpp` → [RanSource/Lib_Client/G-Logic/GLActivity.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivity.cpp)

- `ClCompile` `G-Logic\GLActivityData.cpp` → [RanSource/Lib_Client/G-Logic/GLActivityData.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityData.cpp)

- `ClCompile` `G-Logic\GLActivityDefine.cpp` → [RanSource/Lib_Client/G-Logic/GLActivityDefine.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.cpp)

- `ClCompile` `G-Logic\GLAgentServerEx.cpp` → [RanSource/Lib_Client/G-Logic/GLAgentServerEx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerEx.cpp)

- `ClCompile` `G-Logic\GLCharActivity.cpp` → [RanSource/Lib_Client/G-Logic/GLCharActivity.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharActivity.cpp)

- `ClCompile` `G-Logic\GLCharactorReq2.cpp` → [RanSource/Lib_Client/G-Logic/GLCharactorReq2.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq2.cpp)

- `ClCompile` `G-Logic\GLCharDataActivity.cpp` → [RanSource/Lib_Client/G-Logic/GLCharDataActivity.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharDataActivity.cpp)

- `ClCompile` `G-Logic\GLCharInvenMsg2.cpp` → [RanSource/Lib_Client/G-Logic/GLCharInvenMsg2.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharInvenMsg2.cpp)

- `ClCompile` `G-Logic\GLCharPetMsg.cpp` → [RanSource/Lib_Client/G-Logic/GLCharPetMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharPetMsg.cpp)

- `ClCompile` `G-Logic\GLCrowDataAction.cpp` → [RanSource/Lib_Client/G-Logic/GLCrowDataAction.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataAction.cpp)

- `ClCompile` `G-Logic\GLCrowDataAttack.cpp` → [RanSource/Lib_Client/G-Logic/GLCrowDataAttack.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataAttack.cpp)

- `ClCompile` `G-Logic\GLCrowDataBasic.cpp` → [RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp)

- `ClCompile` `G-Logic\GLCrowDataGen.cpp` → [RanSource/Lib_Client/G-Logic/GLCrowDataGen.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataGen.cpp)

- `ClCompile` `G-Logic\GLCrowDataItemExchange.cpp` → [RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.cpp)

- `ClCompile` `G-Logic\GLCrowDataNPCShop.cpp` → [RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.cpp)

- `ClCompile` `G-Logic\GLDescriptionFile.cpp` → [RanSource/Lib_Client/G-Logic/GLDescriptionFile.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLDescriptionFile.cpp)

- `ClCompile` `G-Logic\GLFactData.cpp` → [RanSource/Lib_Client/G-Logic/GLFactData.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.cpp)

- `ClCompile` `G-Logic\GLGaeaServerEx.cpp` → [RanSource/Lib_Client/G-Logic/GLGaeaServerEx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerEx.cpp)

- `ClCompile` `G-Logic\GLItemBasic.cpp` → [RanSource/Lib_Client/G-Logic/GLItemBasic.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemBasic.cpp)

- `ClCompile` `G-Logic\GLItemBox.cpp` → [RanSource/Lib_Client/G-Logic/GLItemBox.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemBox.cpp)

- `ClCompile` `G-Logic\GLItemDef2.cpp` → [RanSource/Lib_Client/G-Logic/GLItemDef2.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemDef2.cpp)

- `ClCompile` `G-Logic\GLItemDrug.cpp` → [RanSource/Lib_Client/G-Logic/GLItemDrug.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemDrug.cpp)

- `ClCompile` `G-Logic\GLItemGenerate.cpp` → [RanSource/Lib_Client/G-Logic/GLItemGenerate.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemGenerate.cpp)

- `ClCompile` `G-Logic\GLItemGrinding.cpp` → [RanSource/Lib_Client/G-Logic/GLItemGrinding.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemGrinding.cpp)

- `ClCompile` `G-Logic\GLItemLink.cpp` → [RanSource/Lib_Client/G-Logic/GLItemLink.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.cpp)

- `ClCompile` `G-Logic\GLItemMix.cpp` → [RanSource/Lib_Client/G-Logic/GLItemMix.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMix.cpp)

- `ClCompile` `G-Logic\GLItemPet.cpp` → [RanSource/Lib_Client/G-Logic/GLItemPet.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemPet.cpp)

- `ClCompile` `G-Logic\GLItemPetSkin.cpp` → [RanSource/Lib_Client/G-Logic/GLItemPetSkin.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemPetSkin.cpp)

- `ClCompile` `G-Logic\GLItemQuestion.cpp` → [RanSource/Lib_Client/G-Logic/GLItemQuestion.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemQuestion.cpp)

- `ClCompile` `G-Logic\GLItemRandomBox.cpp` → [RanSource/Lib_Client/G-Logic/GLItemRandomBox.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemRandomBox.cpp)

- `ClCompile` `G-Logic\GLItemRandomOption.cpp` → [RanSource/Lib_Client/G-Logic/GLItemRandomOption.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemRandomOption.cpp)

- `ClCompile` `G-Logic\GLItemRVCard.cpp` → [RanSource/Lib_Client/G-Logic/GLItemRVCard.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemRVCard.cpp)

- `ClCompile` `G-Logic\GLItemSkillBook.cpp` → [RanSource/Lib_Client/G-Logic/GLItemSkillBook.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemSkillBook.cpp)

- `ClCompile` `G-Logic\GLItemSuit.cpp` → [RanSource/Lib_Client/G-Logic/GLItemSuit.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemSuit.cpp)

- `ClCompile` `G-Logic\GLItemVehicle.cpp` → [RanSource/Lib_Client/G-Logic/GLItemVehicle.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemVehicle.cpp)

- `ClCompile` `G-Logic\GLLevelEtcFunction.cpp` → [RanSource/Lib_Client/G-Logic/GLLevelEtcFunction.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLevelEtcFunction.cpp)

- `ClCompile` `G-Logic\GLLevelFileSaveLoad.cpp` → [RanSource/Lib_Client/G-Logic/GLLevelFileSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLevelFileSaveLoad.cpp)

- `ClCompile` `G-Logic\GLLevelHead.cpp` → [RanSource/Lib_Client/G-Logic/GLLevelHead.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLevelHead.cpp)

- `ClCompile` `G-Logic\GLLevelRequire.cpp` → [RanSource/Lib_Client/G-Logic/GLLevelRequire.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLevelRequire.cpp)

- `ClCompile` `G-Logic\GLMapNode.cpp` → [RanSource/Lib_Client/G-Logic/GLMapNode.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.cpp)

- `ClCompile` `G-Logic\GLMobScheduleSaveLoad.cpp` → [RanSource/Lib_Client/G-Logic/GLMobScheduleSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobScheduleSaveLoad.cpp)

- `ClCompile` `G-Logic\GLNote.cpp` → [RanSource/Lib_Client/G-Logic/GLNote.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLNote.cpp)

- `ClCompile` `G-Logic\GLPassenger\GLPassenger.cpp` → [RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.cpp)

- `ClCompile` `G-Logic\GLPassenger\GLPassengerClient.cpp` → [RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.cpp)

- `ClCompile` `G-Logic\GLPetClientSkill.cpp` → [RanSource/Lib_Client/G-Logic/GLPetClientSkill.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClientSkill.cpp)

- `ClCompile` `G-Logic\GLProductDefine.cpp` → [RanSource/Lib_Client/G-Logic/GLProductDefine.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLProductDefine.cpp)

- `ClCompile` `G-Logic\GLPVPCaptureTheFlag.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.cpp)

- `ClCompile` `G-Logic\GLPVPCaptureTheFlagAgent.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagAgent.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagAgent.cpp)

- `ClCompile` `G-Logic\GLPVPCaptureTheFlagAgentMapMove.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagAgentMapMove.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagAgentMapMove.cpp)

- `ClCompile` `G-Logic\GLPVPCaptureTheFlagAgentMsg.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagAgentMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagAgentMsg.cpp)

- `ClCompile` `G-Logic\GLPVPCaptureTheFlagAgentRegister.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagAgentRegister.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagAgentRegister.cpp)

- `ClCompile` `G-Logic\GLPVPCaptureTheFlagClient.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.cpp)

- `ClCompile` `G-Logic\GLPVPCaptureTheFlagClientFlag.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClientFlag.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClientFlag.cpp)

- `ClCompile` `G-Logic\GLPVPCaptureTheFlagClientMSG.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClientMSG.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClientMSG.cpp)

- `ClCompile` `G-Logic\GLPVPCaptureTheFlagField.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagField.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagField.cpp)

- `ClCompile` `G-Logic\GLPVPCaptureTheFlagFieldFlag.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagFieldFlag.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagFieldFlag.cpp)

- `ClCompile` `G-Logic\GLPVPCaptureTheFlagFieldMSG.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagFieldMSG.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagFieldMSG.cpp)

- `ClCompile` `G-Logic\GLPVPCaptureTheFlagFieldRanking.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagFieldRanking.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagFieldRanking.cpp)

- `ClCompile` `G-Logic\GLPVPSchoolWars.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.cpp)

- `ClCompile` `G-Logic\GLPVPSchoolWarsAgent.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.cpp)

- `ClCompile` `G-Logic\GLPVPSchoolWarsAgentMapMove.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgentMapMove.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgentMapMove.cpp)

- `ClCompile` `G-Logic\GLPVPSchoolWarsAgentMsg.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgentMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgentMsg.cpp)

- `ClCompile` `G-Logic\GLPVPSchoolWarsAgentRegister.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgentRegister.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgentRegister.cpp)

- `ClCompile` `G-Logic\GLPVPSchoolWarsClient.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsClient.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsClient.cpp)

- `ClCompile` `G-Logic\GLPVPSchoolWarsClientMSG.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsClientMSG.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsClientMSG.cpp)

- `ClCompile` `G-Logic\GLPVPSchoolWarsField.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsField.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsField.cpp)

- `ClCompile` `G-Logic\GLPVPSchoolWarsFieldMSG.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsFieldMSG.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsFieldMSG.cpp)

- `ClCompile` `G-Logic\GLPVPSchoolWarsFieldRanking.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsFieldRanking.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsFieldRanking.cpp)

- `ClCompile` `G-Logic\GLPVPTyranny.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPTyranny.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.cpp)

- `ClCompile` `G-Logic\GLPVPTyrannyAgent.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.cpp)

- `ClCompile` `G-Logic\GLPVPTyrannyAgentMapMove.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgentMapMove.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgentMapMove.cpp)

- `ClCompile` `G-Logic\GLPVPTyrannyAgentMSG.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgentMSG.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgentMSG.cpp)

- `ClCompile` `G-Logic\GLPVPTyrannyAgentRegister.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgentRegister.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgentRegister.cpp)

- `ClCompile` `G-Logic\GLPVPTyrannyAgentTower.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgentTower.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgentTower.cpp)

- `ClCompile` `G-Logic\GLPVPTyrannyClient.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPTyrannyClient.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyClient.cpp)

- `ClCompile` `G-Logic\GLPVPTyrannyClientMSG.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPTyrannyClientMSG.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyClientMSG.cpp)

- `ClCompile` `G-Logic\GLPVPTyrannyField.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPTyrannyField.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyField.cpp)

- `ClCompile` `G-Logic\GLPVPTyrannyFieldMSG.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPTyrannyFieldMSG.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyFieldMSG.cpp)

- `ClCompile` `G-Logic\GLPVPTyrannyFieldRanking.cpp` → [RanSource/Lib_Client/G-Logic/GLPVPTyrannyFieldRanking.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyFieldRanking.cpp)

- `ClCompile` `G-Logic\GLQuestGenItem.cpp` → [RanSource/Lib_Client/G-Logic/GLQuestGenItem.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestGenItem.cpp)

- `ClCompile` `G-Logic\GLQuestStart.cpp` → [RanSource/Lib_Client/G-Logic/GLQuestStart.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStart.cpp)

- `ClCompile` `G-Logic\GLQuestStep.cpp` → [RanSource/Lib_Client/G-Logic/GLQuestStep.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.cpp)

- `ClCompile` `G-Logic\GLSkillApply.cpp` → [RanSource/Lib_Client/G-Logic/GLSkillApply.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.cpp)

- `ClCompile` `G-Logic\GLSkillBasic.cpp` → [RanSource/Lib_Client/G-Logic/GLSkillBasic.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillBasic.cpp)

- `ClCompile` `G-Logic\GLSkillDefine.cpp` → [RanSource/Lib_Client/G-Logic/GLSkillDefine.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillDefine.cpp)

- `ClCompile` `G-Logic\GLSkillExData.cpp` → [RanSource/Lib_Client/G-Logic/GLSkillExData.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.cpp)

- `ClCompile` `G-Logic\GLSkillLearn.cpp` → [RanSource/Lib_Client/G-Logic/GLSkillLearn.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillLearn.cpp)

- `ClCompile` `G-Logic\GLSkillSpecial.cpp` → [RanSource/Lib_Client/G-Logic/GLSkillSpecial.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillSpecial.cpp)

- `ClCompile` `G-Logic\GLStrikeSelector.cpp` → [RanSource/Lib_Client/G-Logic/GLStrikeSelector.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeSelector.cpp)

- `ClCompile` `G-Logic\GLSummonData.cpp` → [RanSource/Lib_Client/G-Logic/GLSummonData.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummonData.cpp)

- `ClCompile` `G-Logic\GLSummonDef.cpp` → [RanSource/Lib_Client/G-Logic/GLSummonDef.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummonDef.cpp)

- `ClCompile` `G-Logic\GLTaxiData.cpp` → [RanSource/Lib_Client/G-Logic/GLTaxiData.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTaxiData.cpp)

- `ClCompile` `stdafx.cpp` → [RanSource/Lib_Client/stdafx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.cpp)

- `ClCompile` `ClientApex.cpp` → [RanSource/Lib_Client/ClientApex.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp)

- `ClCompile` `DbActionLogic.cpp` → [RanSource/Lib_Client/DbActionLogic.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp)

- `ClCompile` `DbActionLogicClub.cpp` → [RanSource/Lib_Client/DbActionLogicClub.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp)

- `ClCompile` `DbActionLogicLog.cpp` → [RanSource/Lib_Client/DbActionLogicLog.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp)

- `ClCompile` `DbActionLogicPet.cpp` → [RanSource/Lib_Client/DbActionLogicPet.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp)

- `ClCompile` `DbActionLogicShop.cpp` → [RanSource/Lib_Client/DbActionLogicShop.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicShop.cpp)

- `ClCompile` `DbActionLogicSMS.cpp` → [RanSource/Lib_Client/DbActionLogicSMS.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp)

- `ClCompile` `DbActionLogicVehicle.cpp` → [RanSource/Lib_Client/DbActionLogicVehicle.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp)

- `ClCompile` `DxCharSham.cpp` → [RanSource/Lib_Client/DxCharSham.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxCharSham.cpp)

- `ClCompile` `DxGameStage.cpp` → [RanSource/Lib_Client/DxGameStage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp)

- `ClCompile` `DxGlobalStage.cpp` → [RanSource/Lib_Client/DxGlobalStage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGlobalStage.cpp)

- `ClCompile` `dxincommand.cpp` → [RanSource/Lib_Client/dxincommand.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/dxincommand.cpp)

- `ClCompile` `DxLobyStage.cpp` → [RanSource/Lib_Client/DxLobyStage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.cpp)

- `ClCompile` `DxParamSet.cpp` → [RanSource/Lib_Client/DxParamSet.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxParamSet.cpp)

- `ClCompile` `DxServerInstance.cpp` → [RanSource/Lib_Client/DxServerInstance.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxServerInstance.cpp)

- `ClCompile` `G-Logic\GLAnyPet.cpp` → [RanSource/Lib_Client/G-Logic/GLAnyPet.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp)

- `ClCompile` `G-Logic\GLAnySummon.cpp` → [RanSource/Lib_Client/G-Logic/GLAnySummon.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnySummon.cpp)

- `ClCompile` `G-Logic\GLAnySummonMsg.cpp` → [RanSource/Lib_Client/G-Logic/GLAnySummonMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnySummonMsg.cpp)

- `ClCompile` `G-Logic\GLCharacter.cpp` → [RanSource/Lib_Client/G-Logic/GLCharacter.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp)

- `ClCompile` `G-Logic\GLCharacterAllianceMsg.cpp` → [RanSource/Lib_Client/G-Logic/GLCharacterAllianceMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacterAllianceMsg.cpp)

- `ClCompile` `G-Logic\GLCharacterClubBattleMsg.cpp` → [RanSource/Lib_Client/G-Logic/GLCharacterClubBattleMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacterClubBattleMsg.cpp)

- `ClCompile` `G-Logic\GLCharacterClubMsg.cpp` → [RanSource/Lib_Client/G-Logic/GLCharacterClubMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacterClubMsg.cpp)

- `ClCompile` `G-Logic\GLCharacterConfrontMsg.cpp` → [RanSource/Lib_Client/G-Logic/GLCharacterConfrontMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacterConfrontMsg.cpp)

- `ClCompile` `G-Logic\GLCharacterMiniGameMsg.cpp` → [RanSource/Lib_Client/G-Logic/GLCharacterMiniGameMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacterMiniGameMsg.cpp)

- `ClCompile` `G-Logic\GLCharacterMsg.cpp` → [RanSource/Lib_Client/G-Logic/GLCharacterMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacterMsg.cpp)

- `ClCompile` `G-Logic\GLCharacterQuestMsg.cpp` → [RanSource/Lib_Client/G-Logic/GLCharacterQuestMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacterQuestMsg.cpp)

- `ClCompile` `G-Logic\GLCharacterSkill.cpp` → [RanSource/Lib_Client/G-Logic/GLCharacterSkill.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacterSkill.cpp)

- `ClCompile` `G-Logic\GLCharacterSkillTarget.cpp` → [RanSource/Lib_Client/G-Logic/GLCharacterSkillTarget.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacterSkillTarget.cpp)

- `ClCompile` `G-Logic\GLCharactorReq.cpp` → [RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp)

- `ClCompile` `G-Logic\GLCharClient.cpp` → [RanSource/Lib_Client/G-Logic/GLCharClient.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp)

- `ClCompile` `G-Logic\GLCrowClient.cpp` → [RanSource/Lib_Client/G-Logic/GLCrowClient.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp)

- `ClCompile` `G-Logic\GLCrowRenList.cpp` → [RanSource/Lib_Client/G-Logic/GLCrowRenList.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowRenList.cpp)

- `ClCompile` `G-Logic\GLFactEffect.cpp` → [RanSource/Lib_Client/G-Logic/GLFactEffect.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.cpp)

- `ClCompile` `G-Logic\GLFriendClient.cpp` → [RanSource/Lib_Client/G-Logic/GLFriendClient.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFriendClient.cpp)

- `ClCompile` `G-Logic\GLGaeaClient.cpp` → [RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp)

- `ClCompile` `G-Logic\GLLandManClient.cpp` → [RanSource/Lib_Client/G-Logic/GLLandManClient.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp)

- `ClCompile` `G-Logic\GLMaterialClient.cpp` → [RanSource/Lib_Client/G-Logic/GLMaterialClient.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterialClient.cpp)

- `ClCompile` `G-Logic\GLPartyClient.cpp` → [RanSource/Lib_Client/G-Logic/GLPartyClient.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPartyClient.cpp)

- `ClCompile` `G-Logic\GLPetClient.cpp` → [RanSource/Lib_Client/G-Logic/GLPetClient.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp)

- `ClCompile` `G-Logic\GLPetClientMsg.cpp` → [RanSource/Lib_Client/G-Logic/GLPetClientMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClientMsg.cpp)

- `ClCompile` `G-Logic\GLPetClientReq.cpp` → [RanSource/Lib_Client/G-Logic/GLPetClientReq.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClientReq.cpp)

- `ClCompile` `G-Logic\GLSummonClient.cpp` → [RanSource/Lib_Client/G-Logic/GLSummonClient.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummonClient.cpp)

- `ClCompile` `G-Logic\GLSummonClientMsg.cpp` → [RanSource/Lib_Client/G-Logic/GLSummonClientMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummonClientMsg.cpp)

- `ClCompile` `G-Logic\GLTradeClient.cpp` → [RanSource/Lib_Client/G-Logic/GLTradeClient.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.cpp)

- `ClCompile` `G-Logic\Emoticon.cpp` → [RanSource/Lib_Client/G-Logic/Emoticon.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/Emoticon.cpp)

- `ClCompile` `G-Logic\GLBusData.cpp` → [RanSource/Lib_Client/G-Logic/GLBusData.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBusData.cpp)

- `ClCompile` `G-Logic\GLBusList.cpp` → [RanSource/Lib_Client/G-Logic/GLBusList.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBusList.cpp)

- `ClCompile` `G-Logic\GLBusStation.cpp` → [RanSource/Lib_Client/G-Logic/GLBusStation.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBusStation.cpp)

- `ClCompile` `G-Logic\GLCharData.cpp` → [RanSource/Lib_Client/G-Logic/GLCharData.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharData.cpp)

- `ClCompile` `G-Logic\GLCharDataLoad.cpp` → [RanSource/Lib_Client/G-Logic/GLCharDataLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharDataLoad.cpp)

- `ClCompile` `G-Logic\GLClubMan.cpp` → [RanSource/Lib_Client/G-Logic/GLClubMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp)

- `ClCompile` `G-Logic\GLCommentFile.cpp` → [RanSource/Lib_Client/G-Logic/GLCommentFile.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCommentFile.cpp)

- `ClCompile` `G-Logic\GLCrowData.cpp` → [RanSource/Lib_Client/G-Logic/GLCrowData.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowData.cpp)

- `ClCompile` `G-Logic\GLCrowDataLoad.cpp` → [RanSource/Lib_Client/G-Logic/GLCrowDataLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataLoad.cpp)

- `ClCompile` `G-Logic\GLItem.cpp` → [RanSource/Lib_Client/G-Logic/GLItem.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp)

- `ClCompile` `G-Logic\GLItemDef.cpp` → [RanSource/Lib_Client/G-Logic/GLItemDef.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemDef.cpp)

- `ClCompile` `G-Logic\GLItemMan.cpp` → [RanSource/Lib_Client/G-Logic/GLItemMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMan.cpp)

- `ClCompile` `G-Logic\GLItemMixMan.cpp` → [RanSource/Lib_Client/G-Logic/GLItemMixMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.cpp)

- `ClCompile` `G-Logic\GLLevelFile.cpp` → [RanSource/Lib_Client/G-Logic/GLLevelFile.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLevelFile.cpp)

- `ClCompile` `G-Logic\GLMapList.cpp` → [RanSource/Lib_Client/G-Logic/GLMapList.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapList.cpp)

- `ClCompile` `G-Logic\GLogicData.cpp` → [RanSource/Lib_Client/G-Logic/GLogicData.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.cpp)

- `ClCompile` `G-Logic\GLogicDataLoad.cpp` → [RanSource/Lib_Client/G-Logic/GLogicDataLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicDataLoad.cpp)

- `ClCompile` `G-Logic\GLPrivateMarket.cpp` → [RanSource/Lib_Client/G-Logic/GLPrivateMarket.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.cpp)

- `ClCompile` `G-Logic\GLSkill.cpp` → [RanSource/Lib_Client/G-Logic/GLSkill.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkill.cpp)

- `ClCompile` `G-Logic\GLStringTable.cpp` → [RanSource/Lib_Client/G-Logic/GLStringTable.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStringTable.cpp)

- `ClCompile` `G-Logic\GLTaxiStation.cpp` → [RanSource/Lib_Client/G-Logic/GLTaxiStation.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTaxiStation.cpp)

- `ClCompile` `G-Logic\GLARoundSlot.cpp` → [RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp)

- `ClCompile` `G-Logic\GLCharDefine.cpp` → [RanSource/Lib_Client/G-Logic/GLCharDefine.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharDefine.cpp)

- `ClCompile` `G-Logic\GLInventory.cpp` → [RanSource/Lib_Client/G-Logic/GLInventory.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLInventory.cpp)

- `ClCompile` `G-Logic\GLLandMark.cpp` → [RanSource/Lib_Client/G-Logic/GLLandMark.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMark.cpp)

- `ClCompile` `G-Logic\GLMapAxisInfo.cpp` → [RanSource/Lib_Client/G-Logic/GLMapAxisInfo.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.cpp)

- `ClCompile` `G-Logic\GLMobSchedule.cpp` → [RanSource/Lib_Client/G-Logic/GLMobSchedule.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.cpp)

- `ClCompile` `G-Logic\GLMoney.cpp` → [RanSource/Lib_Client/G-Logic/GLMoney.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMoney.cpp)

- `ClCompile` `G-Logic\GLContrlMsg.cpp` → [RanSource/Lib_Client/G-Logic/GLContrlMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlMsg.cpp)

- `ClCompile` `G-Logic\GLContrlPcMsg.cpp` → [RanSource/Lib_Client/G-Logic/GLContrlPcMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.cpp)

- `ClCompile` `G-Logic\GLogicEx.cpp` → [RanSource/Lib_Client/G-Logic/GLogicEx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.cpp)

- `ClCompile` `G-Logic\GLogicExNPC.cpp` → [RanSource/Lib_Client/G-Logic/GLogicExNPC.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicExNPC.cpp)

- `ClCompile` `G-Logic\GLogixExPC.cpp` → [RanSource/Lib_Client/G-Logic/GLogixExPC.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp)

- `ClCompile` `G-Logic\GLPet.cpp` → [RanSource/Lib_Client/G-Logic/GLPet.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPet.cpp)

- `ClCompile` `G-Logic\GLSummon.cpp` → [RanSource/Lib_Client/G-Logic/GLSummon.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.cpp)

- `ClCompile` `G-Logic\GLVEHICLE.cpp` → [RanSource/Lib_Client/G-Logic/GLVEHICLE.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.cpp)

- `ClCompile` `NpcTalk\NpcDialogue.cpp` → [RanSource/Lib_Client/NpcTalk/NpcDialogue.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.cpp)

- `ClCompile` `NpcTalk\NpcDialogueCase.cpp` → [RanSource/Lib_Client/NpcTalk/NpcDialogueCase.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogueCase.cpp)

- `ClCompile` `NpcTalk\NpcDialogueSet.cpp` → [RanSource/Lib_Client/NpcTalk/NpcDialogueSet.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogueSet.cpp)

- `ClCompile` `NpcTalk\NpcTalk.cpp` → [RanSource/Lib_Client/NpcTalk/NpcTalk.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalk.cpp)

- `ClCompile` `NpcTalk\NpcTalkCondition.cpp` → [RanSource/Lib_Client/NpcTalk/NpcTalkCondition.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkCondition.cpp)

- `ClCompile` `NpcTalk\NpcTalkControl.cpp` → [RanSource/Lib_Client/NpcTalk/NpcTalkControl.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkControl.cpp)

- `ClCompile` `G-Logic\GLQuest.cpp` → [RanSource/Lib_Client/G-Logic/GLQuest.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp)

- `ClCompile` `G-Logic\GLQuestMan.cpp` → [RanSource/Lib_Client/G-Logic/GLQuestMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestMan.cpp)

- `ClCompile` `G-Logic\GLQuestPlay.cpp` → [RanSource/Lib_Client/G-Logic/GLQuestPlay.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.cpp)

- `ClCompile` `G-Logic\GLAgentServer.cpp` → [RanSource/Lib_Client/G-Logic/GLAgentServer.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServer.cpp)

- `ClCompile` `G-Logic\GLAgentServerMsg.cpp` → [RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServerMsg.cpp)

- `ClCompile` `G-Logic\GLAGLandMan.cpp` → [RanSource/Lib_Client/G-Logic/GLAGLandMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAGLandMan.cpp)

- `ClCompile` `G-Logic\GLAutoLevel.cpp` → [RanSource/Lib_Client/G-Logic/GLAutoLevel.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoLevel.cpp)

- `ClCompile` `G-Logic\GLAutoLevelMan.cpp` → [RanSource/Lib_Client/G-Logic/GLAutoLevelMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAutoLevelMan.cpp)

- `ClCompile` `G-Logic\GLChar.cpp` → [RanSource/Lib_Client/G-Logic/GLChar.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.cpp)

- `ClCompile` `G-Logic\GLCharAG.cpp` → [RanSource/Lib_Client/G-Logic/GLCharAG.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp)

- `ClCompile` `G-Logic\GLCharAGClub.cpp` → [RanSource/Lib_Client/G-Logic/GLCharAGClub.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAGClub.cpp)

- `ClCompile` `G-Logic\GLCharClubMsg.cpp` → [RanSource/Lib_Client/G-Logic/GLCharClubMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClubMsg.cpp)

- `ClCompile` `G-Logic\GLCharEx.cpp` → [RanSource/Lib_Client/G-Logic/GLCharEx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp)

- `ClCompile` `G-Logic\GLCharInvenMsg.cpp` → [RanSource/Lib_Client/G-Logic/GLCharInvenMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharInvenMsg.cpp)

- `ClCompile` `G-Logic\GLCharMsg.cpp` → [RanSource/Lib_Client/G-Logic/GLCharMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharMsg.cpp)

- `ClCompile` `G-Logic\GLCharPMarketMsg.cpp` → [RanSource/Lib_Client/G-Logic/GLCharPMarketMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharPMarketMsg.cpp)

- `ClCompile` `G-Logic\GLCharQuest.cpp` → [RanSource/Lib_Client/G-Logic/GLCharQuest.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharQuest.cpp)

- `ClCompile` `G-Logic\GLCharQuestMsg.cpp` → [RanSource/Lib_Client/G-Logic/GLCharQuestMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharQuestMsg.cpp)

- `ClCompile` `G-Logic\GLCharSkillMsg.cpp` → [RanSource/Lib_Client/G-Logic/GLCharSkillMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharSkillMsg.cpp)

- `ClCompile` `G-Logic\GLCharStorageMsg.cpp` → [RanSource/Lib_Client/G-Logic/GLCharStorageMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharStorageMsg.cpp)

- `ClCompile` `G-Logic\GLClubDeathMatch.cpp` → [RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp)

- `ClCompile` `G-Logic\GLCrow.cpp` → [RanSource/Lib_Client/G-Logic/GLCrow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.cpp)

- `ClCompile` `G-Logic\GLCrowGenerateReward.cpp` → [RanSource/Lib_Client/G-Logic/GLCrowGenerateReward.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowGenerateReward.cpp)

- `ClCompile` `G-Logic\GLCrowReAction.cpp` → [RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp)

- `ClCompile` `G-Logic\GLCrowSkill.cpp` → [RanSource/Lib_Client/G-Logic/GLCrowSkill.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowSkill.cpp)

- `ClCompile` `G-Logic\GLCrowSkillTarget.cpp` → [RanSource/Lib_Client/G-Logic/GLCrowSkillTarget.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowSkillTarget.cpp)

- `ClCompile` `G-Logic\GLEventProc.cpp` → [RanSource/Lib_Client/G-Logic/GLEventProc.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLEventProc.cpp)

- `ClCompile` `G-Logic\GLFreePK.cpp` → [RanSource/Lib_Client/G-Logic/GLFreePK.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFreePK.cpp)

- `ClCompile` `G-Logic\GLGaeaServer.cpp` → [RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.cpp)

- `ClCompile` `G-Logic\GLGaeaServerMsg.cpp` → [RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp)

- `ClCompile` `G-Logic\GLGuidance.cpp` → [RanSource/Lib_Client/G-Logic/GLGuidance.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp)

- `ClCompile` `G-Logic\GLITEMLMT.cpp` → [RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp)

- `ClCompile` `G-Logic\GLLandMan.cpp` → [RanSource/Lib_Client/G-Logic/GLLandMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp)

- `ClCompile` `G-Logic\GLLandManSet.cpp` → [RanSource/Lib_Client/G-Logic/GLLandManSet.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManSet.cpp)

- `ClCompile` `G-Logic\GLMaterial.cpp` → [RanSource/Lib_Client/G-Logic/GLMaterial.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.cpp)

- `ClCompile` `G-Logic\GLParty.cpp` → [RanSource/Lib_Client/G-Logic/GLParty.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLParty.cpp)

- `ClCompile` `G-Logic\GLPartyField.cpp` → [RanSource/Lib_Client/G-Logic/GLPartyField.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPartyField.cpp)

- `ClCompile` `G-Logic\GLPartyFieldMan.cpp` → [RanSource/Lib_Client/G-Logic/GLPartyFieldMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPartyFieldMan.cpp)

- `ClCompile` `G-Logic\GLPartyMan.cpp` → [RanSource/Lib_Client/G-Logic/GLPartyMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPartyMan.cpp)

- `ClCompile` `G-Logic\GLPetField.cpp` → [RanSource/Lib_Client/G-Logic/GLPetField.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetField.cpp)

- `ClCompile` `G-Logic\GLPetFieldMsg.cpp` → [RanSource/Lib_Client/G-Logic/GLPetFieldMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetFieldMsg.cpp)

- `ClCompile` `G-Logic\GLSchoolFreePK.cpp` → [RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp)

- `ClCompile` `G-Logic\GLSummonField.cpp` → [RanSource/Lib_Client/G-Logic/GLSummonField.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummonField.cpp)

- `ClCompile` `G-Logic\GLSummonFieldMsg.cpp` → [RanSource/Lib_Client/G-Logic/GLSummonFieldMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummonFieldMsg.cpp)

- `ClCompile` `G-Logic\GLSummonSkill.cpp` → [RanSource/Lib_Client/G-Logic/GLSummonSkill.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummonSkill.cpp)

- `ClCompile` `G-Logic\GLTrade.cpp` → [RanSource/Lib_Client/G-Logic/GLTrade.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTrade.cpp)

- `ClCompile` `G-Logic\stl_Func.cpp` → [RanSource/Lib_Client/G-Logic/stl_Func.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/stl_Func.cpp)
