# RanSource/Lib_Network/Lib_Network.vcxproj

Source: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)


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
- `TargetName`: `Lib_Network`

### PropertyGroup `"<string>"=="<string>"`
- `OutDir`: `..\_Bin\Data`
- `IntDir`: `$(SolutionDir)_Build\$(Configuration)\$(ProjectName)\`
- `TargetName`: `NetServerD`

### ItemDefinitionGroup `"<string>"=="<string>"`
- `PrecompiledHeader`: `Use`
- `Optimization`: `MaxSpeed`
- `PreprocessorDefinitions`: `WIN32;NDEBUG;_LIB;_WINSOCK_DEPRECATED_NO_WARNINGS;%(PreprocessorDefinitions)`
- `PrecompiledHeaderFile`: `stdafx.h`
- `AdditionalIncludeDirectories`: `./;../Lib_Engine;../Lib_Engine/Common;../Lib_Engine/DxCommon;../Lib_Engine/DxCommon9;../Lib_Engine/DxEffect;../Lib_Engine/DxEffect/Char;../Lib_Engine/DxEffect/EffAni;../Lib_Engine/DxEffect/EffKeep;../Lib_Engine/DxEffect/EffProj;../Lib_Engine/DxEffect/Single;../Lib_Engine/DxFrame;../Lib_Engine/DxOctree;../Lib_Engine/Meshs;../Lib_Engine/DxSound;../Lib_Engine/G-Logic;../Lib_Engine/GUInterface;../Lib_Engine/Utils;../Lib_Helper;../Lib_Client;../Lib_Client/G-Logic;../Lib_Client/NpcTalk;../Lib_ClientUI;../Lib_ClientUI/Interface;../Tik/DXInclude;../Tik/DXLib;../Tik/Include;../Tik/Library;../Tik/TbbLib`
- `LanguageStandard`: `Default`
- `SubSystem`: `Windows`

### ItemDefinitionGroup `"<string>"=="<string>"`
- `PrecompiledHeader`: `Use`
- `Optimization`: `Disabled`
- `PreprocessorDefinitions`: `WIN32;_DEBUG;_LIB;_WINSOCK_DEPRECATED_NO_WARNINGS;%(PreprocessorDefinitions)`
- `PrecompiledHeaderFile`: `stdafx.h`
- `AdditionalIncludeDirectories`: `./;./Sources;../Lib_Engine;../Lib_Engine/Sources/Common;../Lib_Engine/Sources/DxCommon;../Lib_Engine/Sources/DxCommon9;../Lib_Engine/Sources/DxEffect;../Lib_Engine/Sources/DxLand;../Lib_Engine/Sources/DxMeshs;../Lib_Engine/Sources/DxTools;../Lib_Engine/Sources/G-Logic;../Lib_Helper/Sources;../Lib_Helper/Sources/ExLibs;../[Lib]__NetClient/Sources;../Lib_Client;../Lib_Client/Sources;../Lib_Client/Sources/DbAction;../Lib_Client/Sources/G-Logic;../Lib_Client/Sources/G-Logic/Client;../Lib_Client/Sources/G-Logic/Data;../Lib_Client/Sources/G-Logic/GLMsg;../Lib_Client/Sources/G-Logic/Npc;../Lib_Client/Sources/G-Logic/Quest;../Lib_Client/Sources/G-Logic/Server;../Dependency/common;../Dependency/directx;../Dependency/lzo;../Dependency/NetGlobal;../Dependency/tbblib/Include`
- `SubSystem`: `Windows`

### ItemGroup `(all)`
- `PrecompiledHeader`: `Create`
- `PrecompiledHeader`: `Create`


## Project membership and references


- `ProjectConfiguration` `Debug\|Win32`

- `ProjectConfiguration` `Release\|Win32`

- `ClInclude` `ApexClient.h` → [RanSource/Lib_Network/ApexClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ApexClient.h)

- `ClInclude` `china_md5.h` → [RanSource/Lib_Network/china_md5.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h)

- `ClInclude` `des.h` → [RanSource/Lib_Network/des.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h)

- `ClInclude` `dhkey.h` → [RanSource/Lib_Network/dhkey.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/dhkey.h)

- `ClInclude` `gamecode.h` → [RanSource/Lib_Network/gamecode.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.h)

- `ClInclude` `MinLzo.h` → [RanSource/Lib_Network/MinLzo.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.h)

- `ClInclude` `minTea.h` → [RanSource/Lib_Network/minTea.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minTea.h)

- `ClInclude` `minUuid.h` → [RanSource/Lib_Network/minUuid.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.h)

- `ClInclude` `NETCOMMENTS.h` → [RanSource/Lib_Network/NETCOMMENTS.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NETCOMMENTS.h)

- `ClInclude` `NSPCID.h` → [RanSource/Lib_Network/NSPCID.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.h)

- `ClInclude` `RcvMsgBuffer.h` → [RanSource/Lib_Network/RcvMsgBuffer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h)

- `ClInclude` `ServerControllerMsgDefine.h` → [RanSource/Lib_Network/ServerControllerMsgDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h)

- `ClInclude` `stdafx.h` → [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)

- `ClInclude` `ApexCloseList.h` → [RanSource/Lib_Network/ApexCloseList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ApexCloseList.h)

- `ClInclude` `ApexProxy.h` → [RanSource/Lib_Network/ApexProxy.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ApexProxy.h)

- `ClInclude` `DaumGameAuth.h` → [RanSource/Lib_Network/DaumGameAuth.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.h)

- `ClInclude` `DaumGameCrypt.h` → [RanSource/Lib_Network/DaumGameCrypt.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h)

- `ClInclude` `ggsrv.h` → [RanSource/Lib_Network/ggsrv.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h)

- `ClInclude` `SendMsgBuffer.h` → [RanSource/Lib_Network/SendMsgBuffer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.h)

- `ClInclude` `s_CAddressChecker.h` → [RanSource/Lib_Network/s_CAddressChecker.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h)

- `ClInclude` `s_CAgentServer.h` → [RanSource/Lib_Network/s_CAgentServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServer.h)

- `ClInclude` `s_CAgentServerApex.h` → [RanSource/Lib_Network/s_CAgentServerApex.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerApex.h)

- `ClInclude` `s_CBit.h` → [RanSource/Lib_Network/s_CBit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CBit.h)

- `ClInclude` `s_CCfg.h` → [RanSource/Lib_Network/s_CCfg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CCfg.h)

- `ClInclude` `s_CClientAgent.h` → [RanSource/Lib_Network/s_CClientAgent.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.h)

- `ClInclude` `s_CClientConsoleMsg.h` → [RanSource/Lib_Network/s_CClientConsoleMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.h)

- `ClInclude` `s_CClientField.h` → [RanSource/Lib_Network/s_CClientField.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientField.h)

- `ClInclude` `s_CClientLock.h` → [RanSource/Lib_Network/s_CClientLock.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLock.h)

- `ClInclude` `s_CClientLogin.h` → [RanSource/Lib_Network/s_CClientLogin.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogin.h)

- `ClInclude` `s_CClientLogSystem.h` → [RanSource/Lib_Network/s_CClientLogSystem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.h)

- `ClInclude` `s_CClientManager.h` → [RanSource/Lib_Network/s_CClientManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.h)

- `ClInclude` `s_CClientSession.h` → [RanSource/Lib_Network/s_CClientSession.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.h)

- `ClInclude` `s_CConsoleMessage.h` → [RanSource/Lib_Network/s_CConsoleMessage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CConsoleMessage.h)

- `ClInclude` `s_CCsvFile.h` → [RanSource/Lib_Network/s_CCsvFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CCsvFile.h)

- `ClInclude` `s_CDbAction.h` → [RanSource/Lib_Network/s_CDbAction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h)

- `ClInclude` `s_CFieldServer.h` → [RanSource/Lib_Network/s_CFieldServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServer.h)

- `ClInclude` `s_CHttpPatch.h` → [RanSource/Lib_Network/s_CHttpPatch.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CHttpPatch.h)

- `ClInclude` `s_CIPFilter.h` → [RanSource/Lib_Network/s_CIPFilter.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CIPFilter.h)

- `ClInclude` `s_CLock.h` → [RanSource/Lib_Network/s_CLock.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CLock.h)

- `ClInclude` `s_CLoginServer.h` → [RanSource/Lib_Network/s_CLoginServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CLoginServer.h)

- `ClInclude` `s_CLogSystem.h` → [RanSource/Lib_Network/s_CLogSystem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CLogSystem.h)

- `ClInclude` `s_CMemPooler.h` → [RanSource/Lib_Network/s_CMemPooler.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h)

- `ClInclude` `s_CMinMd5.h` → [RanSource/Lib_Network/s_CMinMd5.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.h)

- `ClInclude` `s_CNetUser.h` → [RanSource/Lib_Network/s_CNetUser.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.h)

- `ClInclude` `s_COdbcEnv.h` → [RanSource/Lib_Network/s_COdbcEnv.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcEnv.h)

- `ClInclude` `s_COdbcManager.h` → [RanSource/Lib_Network/s_COdbcManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcManager.h)

- `ClInclude` `s_COdbcSupervisor.h` → [RanSource/Lib_Network/s_COdbcSupervisor.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.h)

- `ClInclude` `s_COverlapped.h` → [RanSource/Lib_Network/s_COverlapped.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.h)

- `ClInclude` `s_CPatch.h` → [RanSource/Lib_Network/s_CPatch.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.h)

- `ClInclude` `s_CRandomNumber.h` → [RanSource/Lib_Network/s_CRandomNumber.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CRandomNumber.h)

- `ClInclude` `s_CServer.h` → [RanSource/Lib_Network/s_CServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h)

- `ClInclude` `s_CSessionServer.h` → [RanSource/Lib_Network/s_CSessionServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.h)

- `ClInclude` `s_CSMsgList.h` → [RanSource/Lib_Network/s_CSMsgList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.h)

- `ClInclude` `s_CSystemInfo.h` → [RanSource/Lib_Network/s_CSystemInfo.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.h)

- `ClInclude` `s_CUserChecker.h` → [RanSource/Lib_Network/s_CUserChecker.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CUserChecker.h)

- `ClInclude` `s_CWhiteRock.h` → [RanSource/Lib_Network/s_CWhiteRock.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.h)

- `ClInclude` `s_CWhiteRockXML.h` → [RanSource/Lib_Network/s_CWhiteRockXML.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h)

- `ClInclude` `s_DbBase.h` → [RanSource/Lib_Network/s_DbBase.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_DbBase.h)

- `ClInclude` `s_NetClient.h` → [RanSource/Lib_Network/s_NetClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClient.h)

- `ClInclude` `s_NetGlobal.h` → [RanSource/Lib_Network/s_NetGlobal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h)

- `ClInclude` `s_Util.h` → [RanSource/Lib_Network/s_Util.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_Util.h)

- `ClCompile` `des.cpp` → [RanSource/Lib_Network/des.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp)

- `ClCompile` `dhkey.cpp` → [RanSource/Lib_Network/dhkey.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/dhkey.cpp)

- `ClCompile` `gamecode.cpp` → [RanSource/Lib_Network/gamecode.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp)

- `ClCompile` `MinLzo.cpp` → [RanSource/Lib_Network/MinLzo.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp)

- `ClCompile` `minTea.cpp` → [RanSource/Lib_Network/minTea.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minTea.cpp)

- `ClCompile` `minUuid.cpp` → [RanSource/Lib_Network/minUuid.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp)

- `ClCompile` `NETCOMMENTS.cpp` → [RanSource/Lib_Network/NETCOMMENTS.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NETCOMMENTS.cpp)

- `ClCompile` `NSPCID.cpp` → [RanSource/Lib_Network/NSPCID.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp)

- `ClCompile` `RcvMsgBuffer.cpp` → [RanSource/Lib_Network/RcvMsgBuffer.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp)

- `ClCompile` `stdafx.cpp` → [RanSource/Lib_Network/stdafx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.cpp)

- `ClCompile` `ApexCloseList.cpp` → [RanSource/Lib_Network/ApexCloseList.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ApexCloseList.cpp)

- `ClCompile` `ApexProxy.cpp` → [RanSource/Lib_Network/ApexProxy.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ApexProxy.cpp)

- `ClCompile` `DaumGameAuth.cpp` → [RanSource/Lib_Network/DaumGameAuth.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp)

- `ClCompile` `DaumGameCrypt.cpp` → [RanSource/Lib_Network/DaumGameCrypt.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp)

- `ClCompile` `ggsrv.cpp` → [RanSource/Lib_Network/ggsrv.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp)

- `ClCompile` `SendMsgBuffer.cpp` → [RanSource/Lib_Network/SendMsgBuffer.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp)

- `ClCompile` `s_CAddressChecker.cpp` → [RanSource/Lib_Network/s_CAddressChecker.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.cpp)

- `ClCompile` `s_CAgentServer.cpp` → [RanSource/Lib_Network/s_CAgentServer.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServer.cpp)

- `ClCompile` `s_CAgentServerApex.cpp` → [RanSource/Lib_Network/s_CAgentServerApex.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerApex.cpp)

- `ClCompile` `s_CAgentServerChannel.cpp` → [RanSource/Lib_Network/s_CAgentServerChannel.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerChannel.cpp)

- `ClCompile` `s_CAgentServerMsg.cpp` → [RanSource/Lib_Network/s_CAgentServerMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp)

- `ClCompile` `s_CAgentServerMsgCharacterDelete.cpp` → [RanSource/Lib_Network/s_CAgentServerMsgCharacterDelete.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgCharacterDelete.cpp)

- `ClCompile` `s_CAgentServerMsgLogin.cpp` → [RanSource/Lib_Network/s_CAgentServerMsgLogin.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgLogin.cpp)

- `ClCompile` `s_CAgentServerMsgNPROTECT.cpp` → [RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp)

- `ClCompile` `s_CAgentServerMsgRegister.cpp` → [RanSource/Lib_Network/s_CAgentServerMsgRegister.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgRegister.cpp)

- `ClCompile` `s_CAgentServerSession.cpp` → [RanSource/Lib_Network/s_CAgentServerSession.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerSession.cpp)

- `ClCompile` `s_CAgentServerThread.cpp` → [RanSource/Lib_Network/s_CAgentServerThread.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerThread.cpp)

- `ClCompile` `s_CBit.cpp` → [RanSource/Lib_Network/s_CBit.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CBit.cpp)

- `ClCompile` `s_CCfg.cpp` → [RanSource/Lib_Network/s_CCfg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CCfg.cpp)

- `ClCompile` `s_CClientAgent.cpp` → [RanSource/Lib_Network/s_CClientAgent.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp)

- `ClCompile` `s_CClientAgentNProtect.cpp` → [RanSource/Lib_Network/s_CClientAgentNProtect.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgentNProtect.cpp)

- `ClCompile` `s_CClientConsoleMsg.cpp` → [RanSource/Lib_Network/s_CClientConsoleMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.cpp)

- `ClCompile` `s_CClientField.cpp` → [RanSource/Lib_Network/s_CClientField.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientField.cpp)

- `ClCompile` `s_CClientLock.cpp` → [RanSource/Lib_Network/s_CClientLock.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLock.cpp)

- `ClCompile` `s_CClientLogin.cpp` → [RanSource/Lib_Network/s_CClientLogin.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogin.cpp)

- `ClCompile` `s_CClientLogSystem.cpp` → [RanSource/Lib_Network/s_CClientLogSystem.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp)

- `ClCompile` `s_CClientManager.cpp` → [RanSource/Lib_Network/s_CClientManager.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp)

- `ClCompile` `s_CClientSession.cpp` → [RanSource/Lib_Network/s_CClientSession.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp)

- `ClCompile` `s_CConsoleMessage.cpp` → [RanSource/Lib_Network/s_CConsoleMessage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CConsoleMessage.cpp)

- `ClCompile` `s_CCsvFile.cpp` → [RanSource/Lib_Network/s_CCsvFile.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CCsvFile.cpp)

- `ClCompile` `s_CDbAction.cpp` → [RanSource/Lib_Network/s_CDbAction.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.cpp)

- `ClCompile` `s_CDbActionGame.cpp` → [RanSource/Lib_Network/s_CDbActionGame.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp)

- `ClCompile` `s_CDbActionLog.cpp` → [RanSource/Lib_Network/s_CDbActionLog.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionLog.cpp)

- `ClCompile` `s_CDbActionUser.cpp` → [RanSource/Lib_Network/s_CDbActionUser.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp)

- `ClCompile` `s_CDbActionUserRegister.cpp` → [RanSource/Lib_Network/s_CDbActionUserRegister.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUserRegister.cpp)

- `ClCompile` `s_CFieldServer.cpp` → [RanSource/Lib_Network/s_CFieldServer.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServer.cpp)

- `ClCompile` `s_CFieldServerMsg.cpp` → [RanSource/Lib_Network/s_CFieldServerMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsg.cpp)

- `ClCompile` `s_CFieldServerMsgNPROTECT.cpp` → [RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp)

- `ClCompile` `s_CFieldServerSession.cpp` → [RanSource/Lib_Network/s_CFieldServerSession.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerSession.cpp)

- `ClCompile` `s_CFieldServerThread.cpp` → [RanSource/Lib_Network/s_CFieldServerThread.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerThread.cpp)

- `ClCompile` `s_CGetFileSize.cpp` → [RanSource/Lib_Network/s_CGetFileSize.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CGetFileSize.cpp)

- `ClCompile` `s_CHttpPatch.cpp` → [RanSource/Lib_Network/s_CHttpPatch.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CHttpPatch.cpp)

- `ClCompile` `s_CIPFilter.cpp` → [RanSource/Lib_Network/s_CIPFilter.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CIPFilter.cpp)

- `ClCompile` `s_CLock.cpp` → [RanSource/Lib_Network/s_CLock.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CLock.cpp)

- `ClCompile` `s_CLoginServer.cpp` → [RanSource/Lib_Network/s_CLoginServer.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CLoginServer.cpp)

- `ClCompile` `s_CLoginServerMsg.cpp` → [RanSource/Lib_Network/s_CLoginServerMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CLoginServerMsg.cpp)

- `ClCompile` `s_CLoginServerSession.cpp` → [RanSource/Lib_Network/s_CLoginServerSession.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CLoginServerSession.cpp)

- `ClCompile` `s_CLogSystem.cpp` → [RanSource/Lib_Network/s_CLogSystem.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CLogSystem.cpp)

- `ClCompile` `s_CMemPooler.cpp` → [RanSource/Lib_Network/s_CMemPooler.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.cpp)

- `ClCompile` `s_CMinMd5.cpp` → [RanSource/Lib_Network/s_CMinMd5.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp)

- `ClCompile` `s_CNetUser.cpp` → [RanSource/Lib_Network/s_CNetUser.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp)

- `ClCompile` `s_CNetUserNProtect.cpp` → [RanSource/Lib_Network/s_CNetUserNProtect.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUserNProtect.cpp)

- `ClCompile` `s_COdbcEnv.cpp` → [RanSource/Lib_Network/s_COdbcEnv.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcEnv.cpp)

- `ClCompile` `s_COdbcGame.cpp` → [RanSource/Lib_Network/s_COdbcGame.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGame.cpp)

- `ClCompile` `s_COdbcGameChaCreate.cpp` → [RanSource/Lib_Network/s_COdbcGameChaCreate.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaCreate.cpp)

- `ClCompile` `s_COdbcGameChaDelete.cpp` → [RanSource/Lib_Network/s_COdbcGameChaDelete.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp)

- `ClCompile` `s_COdbcGameChaEquipmentLock.cpp` → [RanSource/Lib_Network/s_COdbcGameChaEquipmentLock.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaEquipmentLock.cpp)

- `ClCompile` `s_COdbcGameChaGet.cpp` → [RanSource/Lib_Network/s_COdbcGameChaGet.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaGet.cpp)

- `ClCompile` `s_COdbcGameChaHair.cpp` → [RanSource/Lib_Network/s_COdbcGameChaHair.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaHair.cpp)

- `ClCompile` `s_COdbcGameChaRename.cpp` → [RanSource/Lib_Network/s_COdbcGameChaRename.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaRename.cpp)

- `ClCompile` `s_COdbcGameChaSave.cpp` → [RanSource/Lib_Network/s_COdbcGameChaSave.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaSave.cpp)

- `ClCompile` `s_COdbcGameClub.cpp` → [RanSource/Lib_Network/s_COdbcGameClub.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp)

- `ClCompile` `s_COdbcGameFriend.cpp` → [RanSource/Lib_Network/s_COdbcGameFriend.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameFriend.cpp)

- `ClCompile` `s_COdbcGameInven.cpp` → [RanSource/Lib_Network/s_COdbcGameInven.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameInven.cpp)

- `ClCompile` `s_COdbcGamePet.cpp` → [RanSource/Lib_Network/s_COdbcGamePet.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGamePet.cpp)

- `ClCompile` `s_COdbcLog.cpp` → [RanSource/Lib_Network/s_COdbcLog.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp)

- `ClCompile` `s_COdbcLogEvent.cpp` → [RanSource/Lib_Network/s_COdbcLogEvent.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp)

- `ClCompile` `s_COdbcLogItem.cpp` → [RanSource/Lib_Network/s_COdbcLogItem.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp)

- `ClCompile` `s_COdbcManager.cpp` → [RanSource/Lib_Network/s_COdbcManager.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcManager.cpp)

- `ClCompile` `s_COdbcShop.cpp` → [RanSource/Lib_Network/s_COdbcShop.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcShop.cpp)

- `ClCompile` `s_COdbcSMS.cpp` → [RanSource/Lib_Network/s_COdbcSMS.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSMS.cpp)

- `ClCompile` `s_COdbcSupervisor.cpp` → [RanSource/Lib_Network/s_COdbcSupervisor.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp)

- `ClCompile` `s_COdbcUser.cpp` → [RanSource/Lib_Network/s_COdbcUser.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcUser.cpp)

- `ClCompile` `s_COdbcUserCheck.cpp` → [RanSource/Lib_Network/s_COdbcUserCheck.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcUserCheck.cpp)

- `ClCompile` `s_COdbcUserGetUserInfo.cpp` → [RanSource/Lib_Network/s_COdbcUserGetUserInfo.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcUserGetUserInfo.cpp)

- `ClCompile` `s_COdbcUserRegister.cpp` → [RanSource/Lib_Network/s_COdbcUserRegister.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcUserRegister.cpp)

- `ClCompile` `s_COverlapped.cpp` → [RanSource/Lib_Network/s_COverlapped.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp)

- `ClCompile` `s_CPatch.cpp` → [RanSource/Lib_Network/s_CPatch.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CPatch.cpp)

- `ClCompile` `s_CRandomNumber.cpp` → [RanSource/Lib_Network/s_CRandomNumber.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CRandomNumber.cpp)

- `ClCompile` `s_CServer.cpp` → [RanSource/Lib_Network/s_CServer.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.cpp)

- `ClCompile` `s_CSessionServer.cpp` → [RanSource/Lib_Network/s_CSessionServer.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp)

- `ClCompile` `s_CSessionServerMsg.cpp` → [RanSource/Lib_Network/s_CSessionServerMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp)

- `ClCompile` `s_CSessionServerThread.cpp` → [RanSource/Lib_Network/s_CSessionServerThread.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerThread.cpp)

- `ClCompile` `s_CSMsgList.cpp` → [RanSource/Lib_Network/s_CSMsgList.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp)

- `ClCompile` `s_CSystemInfo.cpp` → [RanSource/Lib_Network/s_CSystemInfo.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.cpp)

- `ClCompile` `s_CUserChecker.cpp` → [RanSource/Lib_Network/s_CUserChecker.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CUserChecker.cpp)

- `ClCompile` `s_CWhiteRock.cpp` → [RanSource/Lib_Network/s_CWhiteRock.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp)

- `ClCompile` `s_CWhiteRockXML.cpp` → [RanSource/Lib_Network/s_CWhiteRockXML.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp)

- `ClCompile` `s_NetClient.cpp` → [RanSource/Lib_Network/s_NetClient.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClient.cpp)

- `ClCompile` `s_NetClientMsg.cpp` → [RanSource/Lib_Network/s_NetClientMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp)

- `ClCompile` `s_NetClientMsgDelCharacter.cpp` → [RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp)

- `ClCompile` `s_NetClientMsgLogin.cpp` → [RanSource/Lib_Network/s_NetClientMsgLogin.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp)

- `ClCompile` `s_NetClientMsgRegister.cpp` → [RanSource/Lib_Network/s_NetClientMsgRegister.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgRegister.cpp)

- `ClCompile` `s_NetGlobal.cpp` → [RanSource/Lib_Network/s_NetGlobal.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.cpp)

- `ClCompile` `s_OdbcGameVehicle.cpp` → [RanSource/Lib_Network/s_OdbcGameVehicle.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp)

- `ClCompile` `s_Util.cpp` → [RanSource/Lib_Network/s_Util.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_Util.cpp)
