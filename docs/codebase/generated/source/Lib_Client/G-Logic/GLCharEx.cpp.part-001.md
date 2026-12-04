# RanSource/Lib_Client/G-Logic/GLCharEx.cpp — part 1

[Back to file index](GLCharEx.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L2) `./GLChar.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLChar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L3) `./GLGaeaServer.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLGaeaServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L4) `./GLQUEST.h` — relative-casefold: [RanSource/Lib_Client/G-Logic/GLQuest.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L5) `./GLSchoolFreePK.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLSchoolFreePK.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L6) `./GLPVPTyrannyField.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPVPTyrannyField.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyField.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L9) `./GLPVPSchoolWarsField.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsField.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsField.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L12) `./GLPVPCaptureTheFlagField.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagField.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagField.h)


## Types, fields, declarations, enumerators and macros
- [L17–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L17-L18) **preproc_def** `#define new DEBUG_NEW`


## Conditional compilation and directives
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L16) `#ifdef _DEBUG`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L17) `#define new DEBUG_NEW`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L18) `#endif`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L41) `#if defined(VN_PARAM)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L43) `#endif`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L45) `#if defined(TW_PARAM) \|\| defined(_RELEASED) \|\| defined(HK_PARAM) \|\| defined ( TH_PARAM )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L47) `#endif`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L103) `#if defined(VN_PARAM)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L119) `#endif`
- [L1244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L1244) `#if defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM) \|\| defined(HK_PARAM)`
- [L1260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L1260) `#endif`
- [L1895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L1895) `#if defined(VN_PARAM)`
- [L1912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L1912) `#endif`
- [L1914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L1914) `#ifdef CH_PARAM_USEGAIN`
- [L1925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L1925) `#endif`
- [L1927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L1927) `#ifndef CH_PARAM_USEGAIN`
- [L1937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L1937) `#endif`
- [L1960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L1960) `#if defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM) \|\| defined(HK_PARAM)`
- [L1974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L1974) `#endif`
- [L2185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L2185) `#if defined(TH_PARAM) \|\| defined(MYE_PARAM) \|\| defined(MY_PARAM)`
- [L2209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L2209) `#endif`
- [L2226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L2226) `#if defined(TH_PARAM) \|\| defined(MYE_PARAM ) \|\| defined(MY_PARAM)`
- [L2250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L2250) `#endif`


## Function list
- [L20–440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L20-L440) `HRESULT GLChar::MsgGameJoin ()` → [`MsgGameJoin`](../../../symbols/19.md#sym-19f9b1a1e80cf8603636f4e48ac9c9e25784e07c)
- [L442–495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L442-L495) `HRESULT GLChar::MsgClubInfo ()` → [`MsgClubInfo`](../../../symbols/b8.md#sym-b8f08397f35f5de1986559b5b412080c5a9ea207)
- [L497–659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L497-L659) `NET_MSG_GENERIC* GLChar::ReqNetMsg_Drop ()` → [`ReqNetMsg_Drop`](../../../symbols/1f.md#sym-1fc2a8ec5a024c4f6b6c0eeb45d7cdf7e6fe4032)
- [L661–676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L661-L676) `void GLChar::SETFIELDPET ( PSFIELDCROW pFIELDCROW )` → [`SETFIELDPET`](../../../symbols/39.md#sym-3967546ae06835ca6984884dfe29c91aecfd7780)
- [L678–693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L678-L693) `void GLChar::SETFIELDSUMMON ( PSFIELDCROW pFIELDCROW )` → [`SETFIELDSUMMON`](../../../symbols/fc.md#sym-fc6ea86cf20eb92c69b2a11c9cd129c5dc25f136)
- [L695–706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L695-L706) `void GLChar::SETFIELDPC ( PSFIELDCROW pFIELDCROW )` → [`SETFIELDPC`](../../../symbols/34.md#sym-347ae426566ef59d1ec667185c11d33fbf0a49b3)
- [L708–719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L708-L719) `void GLChar::SETFIELDCROW ( PSFIELDCROW pFIELDCROW )` → [`SETFIELDCROW`](../../../symbols/b2.md#sym-b2b20230539e3766dc0eeb4e9425be5482c1ebbc)
- [L721–732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L721-L732) `void GLChar::SETFIELDMATERIAL ( PSFIELDCROW pFIELDCROW )` → [`SETFIELDMATERIAL`](../../../symbols/8a.md#sym-8af912965688eeb06d1494d258eb9d59ee064a8e)
- [L734–745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L734-L745) `void GLChar::SETFIELDITEM ( PSFIELDCROW pFIELDCROW )` → [`SETFIELDITEM`](../../../symbols/14.md#sym-14a32e733f0fafa2e0014b4383b72047e5afdecd)
- [L747–758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L747-L758) `void GLChar::SETFIELDMONEY ( PSFIELDCROW pFIELDCROW )` → [`SETFIELDMONEY`](../../../symbols/45.md#sym-4570ec201a466475cb73a13e299ffda2a1d723ab)
- [L760–770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L760-L770) `void GLChar::RESETFIELDPET ( DWORD dwID )` → [`RESETFIELDPET`](../../../symbols/f6.md#sym-f6486a12eb853c2b57858984996e8894fc0cab00)
- [L772–782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L772-L782) `void GLChar::RESETFIELDSUMMON ( DWORD dwID )` → [`RESETFIELDSUMMON`](../../../symbols/7d.md#sym-7dd6cbf3fb656f63f20d082dd39858009f690e0b)
- [L784–790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L784-L790) `void GLChar::RESETFIELDPC ( DWORD dwID )` → [`RESETFIELDPC`](../../../symbols/11.md#sym-11c424f1a042e1b5322ba0884eab5f320c380aaa)
- [L792–798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L792-L798) `void GLChar::RESETFIELDCROW ( DWORD dwID )` → [`RESETFIELDCROW`](../../../symbols/77.md#sym-775ecc7a14ca746551adf2766d710ad945cbbd0f)
- [L800–806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L800-L806) `void GLChar::RESETFIELDMATERIAL ( DWORD dwID )` → [`RESETFIELDMATERIAL`](../../../symbols/fd.md#sym-fd3bdbeb79e4dfd1281d83fd553c8a6ff7f3485e)
- [L809–815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L809-L815) `void GLChar::RESETFIELDITEM ( DWORD dwID )` → [`RESETFIELDITEM`](../../../symbols/28.md#sym-289078b7c713f49f44d1abcffb990ce75b56ff44)
- [L817–824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L817-L824) `void GLChar::RESETFIELDMONEY ( DWORD dwID )` → [`RESETFIELDMONEY`](../../../symbols/a7.md#sym-a7255abd0c17285bed4f7c371b75b38417132efd)
- [L830–1209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L830-L1209) `HRESULT GLChar::GetViewAround ()` → [`GetViewAround`](../../../symbols/2f.md#sym-2fea7e4cb866dce3e189760a89b6e853f772e7c3)
- [L1211–1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L1211-L1225) `HRESULT GLChar::MsgFieldMoveReset ()` → [`MsgFieldMoveReset`](../../../symbols/f8.md#sym-f80982ae6f3d82939643df7643aa9ff6eeaa37b0)
- [L1227–1268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L1227-L1268) `HRESULT GLChar::SendMsgViewAround ( NET_MSG_GENERIC* nmg )` → [`SendMsgViewAround`](../../../symbols/0d.md#sym-0d762429c341cbceaae4fef1881bc4c030752012)
- [L1270–1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L1270-L1273) `BOOL GLChar::IsInViewAround ( DWORD dwGAEAID )` → [`IsInViewAround`](../../../symbols/6d.md#sym-6d517d1f2cea35942c4854cb0373eb42a2275e86)
- [L1275–1325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L1275-L1325) `HRESULT GLChar::ResetViewAround ()` → [`ResetViewAround`](../../../symbols/e3.md#sym-e34a07eb2f4753a17d1e3d10503b9245e9a71119)
- [L1327–1762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L1327-L1762) `HRESULT GLChar::UpdateViewAround ()` → [`UpdateViewAround`](../../../symbols/9a.md#sym-9a5d45010be4eb641d5afd839477eabb82f72eb4)
- [L1764–1810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L1764-L1810) `DWORD GLChar::ReceiveDamage ( const EMCROW emACrow, const DWORD dwAID, const DWORD dwDamage, const BOOL bShock )` → [`ReceiveDamage`](../../../symbols/27.md#sym-27a2e97bb754b035827e02db5c50d7be0a03e58c)
- [L1814–1888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L1814-L1888) `void GLChar::ReceivePushPull ( const D3DXVECTOR3 &vMovePos, float fSpeed, bool bSkillMove, bool bReverseDir, bool bSkillDash, WORD wActionAnim )` → [`ReceivePushPull`](../../../symbols/42.md#sym-420b5e3169cf0db15d58b52fdaf5ab13096c34d4)
- [L1891–1940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L1891-L1940) `int GLChar::CalculateReceveExp ( int nGenExp )` → [`CalculateReceveExp`](../../../symbols/01.md#sym-01748768977c39f5c53e69244317e42d92593b38)
- [L1945–1975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L1945-L1975) `void GLChar::ReceiveExp ( int nGenExp, const bool bupdate_msg )` → [`ReceiveExp`](../../../symbols/fb.md#sym-fbefbb3f8c6a372a53d314507fee1384cc677ba1)
- [L1980–1985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L1980-L1985) `void GLChar::ReceivePartyExp ( const int nGenExp )` → [`ReceivePartyExp`](../../../symbols/6b.md#sym-6b5db216a0bb17be703acd00003cced534e2db29)
- [L1990–2106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L1990-L2106) `void GLChar::ReceiveKillExp( const STARGETID &cTargetID, bool bConftSchool/* =false */, bool bSummonReceive/* =false */ )` → [`ReceiveKillExp`](../../../symbols/49.md#sym-49a102f6b05d34e5a876084c17720a6771b8be1e)
- [L2111–2253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L2111-L2253) `void GLChar::ReceiveAttackExp( const STARGETID &cTargetID, DWORD dwDamage, BOOL bPartySkill, bool bConftSchool/* =false */, bool bSummonReceive/* =false */ )` → [`ReceiveAttackExp`](../../../symbols/37.md#sym-37adf4bcb4ea8e9f6c7127fe9dcf3b33ed878b57)
- [L2255–2309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L2255-L2309) `HRESULT GLChar::CheckInstanceItem ()` → [`CheckInstanceItem`](../../../symbols/83.md#sym-837fcaed75104734f6acda97c41ec4034ab947ff)
- [L2311–2324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L2311-L2324) `void GLChar::ReceiveLivingPoint ( int nVerLP )` → [`ReceiveLivingPoint`](../../../symbols/7a.md#sym-7afcc06f75d0e7e76d8de2a4a40511591f1ad352)
- [L2327–2342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L2327-L2342) `BOOL GLChar::RecieveQItemFact ( const SNATIVEID nidITEM, BOOL bMobGen )` → [`RecieveQItemFact`](../../../symbols/05.md#sym-054481248e619b0cb203869b9b3527331d371210)
- [L2344–2370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L2344-L2370) `void GLChar::ReceiveEventEx( const EMGM_EVENT_TYPE emType, const WORD wValue )` → [`ReceiveEventEx`](../../../symbols/36.md#sym-365636ef35b9ed59de67c4ea29d99c285e17a8f0)
- [L2372–2396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L2372-L2396) `void GLChar::ReceiveBeginEvent ( const SEventState emType )` → [`ReceiveBeginEvent`](../../../symbols/7c.md#sym-7ce3e689c07ed4dcde8a36dc18f2822d4b626e64)
- [L2398–2408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L2398-L2408) `void GLChar::ReceiveVietnam( const __time64_t initTime )` → [`ReceiveVietnam`](../../../symbols/d5.md#sym-d5ffa42752a5497a3bf84440f123e2c8632f4a03)
- [L2410–2466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L2410-L2466) `HRESULT GLChar::MsgClubStorage ()` → [`MsgClubStorage`](../../../symbols/4a.md#sym-4abdcf76212d863576a2bb3e76e732680900f393)
- [L2468–2482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L2468-L2482) `bool GLChar::IsCHATBLOCK ()` → [`IsCHATBLOCK`](../../../symbols/cd.md#sym-cd1607a7061e0eec994a4ccaeaf6ac94ceebcb53)
- [L2485–2494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L2485-L2494) `HRESULT GLChar::MsgReplyPing( NET_MSG_GENERIC* nmg )` → [`MsgReplyPing`](../../../symbols/bf.md#sym-bfb545c9704cadddf7ffd7be486e06e7c7861659)
- [L2497–2508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L2497-L2508) `void GLChar::VehicleBoosterStateCharge( bool bStart )` → [`VehicleBoosterStateCharge`](../../../symbols/62.md#sym-62879391353f94f00f8356ae61ee7605888eb22e)
- [L2511–2529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L2511-L2529) `void GLChar::VehicleBoosterStateStart( bool bStart )` → [`VehicleBoosterStateStart`](../../../symbols/7b.md#sym-7bfa27da378b8581dcc3b53b1d90d03c8349869d)
- [L2532–2546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L2532-L2546) `void GLChar::VehicleBoosterStateReset()` → [`VehicleBoosterStateReset`](../../../symbols/20.md#sym-20da6ed1624c85f28714af0504c4b39429504f5f)


### GLChar::MsgGameJoin — [L20–440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L20-L440)

`HRESULT GLChar::MsgGameJoin ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L28) **binary_expression** `USR_ID_LENGTH+1`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L28) **call_expression** `StringCchCopy ( NetCharJoin.szUserID , USR_ID_LENGTH+1, m_szUID )`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L30) **assignment_expression** `NetCharJoin.dwClientID = m_dwClientID`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L31) **assignment_expression** `NetCharJoin.dwGaeaID = m_dwGaeaID`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L32) **assignment_expression** `NetCharJoin.sMapID = m_sMapID`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L33) **assignment_expression** `NetCharJoin.vPos = m_vPos`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L34) **assignment_expression** `NetCharJoin.Data = GETCHARDATA()`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L34) **call_expression** `GETCHARDATA()`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L36) **assignment_expression** `NetCharJoin.wSKILLQUICK_ACT = m_wSKILLQUICK_ACT`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L37) **binary_expression** `sizeof(SNATIVEID)*EMSKILLQUICK_SIZE`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L37) **call_expression** `memcpy ( NetCharJoin.sSKILLQUICK, m_sSKILLQUICK, sizeof(SNATIVEID)*EMSKILLQUICK_SIZE )`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L37) **sizeof_expression** `sizeof(SNATIVEID)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L38) **binary_expression** `sizeof(SACTION_SLOT)*EMACTIONQUICK_SIZE`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L38) **call_expression** `memcpy ( NetCharJoin.sACTIONQUICK, m_sACTIONQUICK, sizeof(SACTION_SLOT)*EMACTIONQUICK_SIZE )`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L38) **sizeof_expression** `sizeof(SACTION_SLOT)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L40) **assignment_expression** `NetCharJoin.dwNumInvenItems = m_cInventory.GetNumItems()`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L40) **call_expression** `m_cInventory.GetNumItems()`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L42) **assignment_expression** `NetCharJoin.dwNumVNInvenItems = m_cVietnamInventory.GetNumItems()`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L42) **call_expression** `m_cVietnamInventory.GetNumItems()`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L45) **binary_expression** `defined(TW_PARAM) \|\| defined(_RELEASED)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L45) **binary_expression** `defined(TW_PARAM) \|\| defined(_RELEASED) \|\| defined(HK_PARAM)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L45) **binary_expression** `defined(TW_PARAM) \|\| defined(_RELEASED) \|\| defined(HK_PARAM) \|\| defined ( TH_PARAM )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L46) **assignment_expression** `NetCharJoin.bTracingChar = m_bTracingUser`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L49) **assignment_expression** `NetCharJoin.dwNumSkill = static_cast<DWORD>(m_ExpSkills.size())`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L49) **call_expression** `m_ExpSkills.size()`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L49) **call_expression** `static_cast<DWORD>(m_ExpSkills.size())`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L51) **assignment_expression** `NetCharJoin.dwNumQuestProc = static_cast<DWORD>(m_cQuestPlay.GetQuestProc().size())`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L51) **call_expression** `m_cQuestPlay.GetQuestProc()`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L51) **call_expression** `m_cQuestPlay.GetQuestProc().size()`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L51) **call_expression** `static_cast<DWORD>(m_cQuestPlay.GetQuestProc().size())`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L52) **assignment_expression** `NetCharJoin.dwNumQuestEnd = static_cast<DWORD>(m_cQuestPlay.GetQuestEnd().size())`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L52) **call_expression** `m_cQuestPlay.GetQuestEnd()`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L52) **call_expression** `m_cQuestPlay.GetQuestEnd().size()`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L52) **call_expression** `static_cast<DWORD>(m_cQuestPlay.GetQuestEnd().size())`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L53) **assignment_expression** `NetCharJoin.dwChargeItem = static_cast<DWORD>(m_mapCharged.size())`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L53) **call_expression** `m_mapCharged.size()`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L53) **call_expression** `static_cast<DWORD>(m_mapCharged.size())`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L54) **assignment_expression** `NetCharJoin.dwItemCoolTime = static_cast<DWORD> ( m_mapCoolTimeID.size() + m_mapCoolTimeType.size() )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L54) **binary_expression** `m_mapCoolTimeID.size() + m_mapCoolTimeType.size()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L54) **call_expression** `m_mapCoolTimeID.size()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L54) **call_expression** `m_mapCoolTimeType.size()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L54) **call_expression** `static_cast<DWORD> ( m_mapCoolTimeID.size() + m_mapCoolTimeType.size() )`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L57) **assignment_expression** `NetCharJoin.dwNumActivityProg = static_cast<DWORD>(m_mapActivityProg.size())`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L57) **call_expression** `m_mapActivityProg.size()`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L57) **call_expression** `static_cast<DWORD>(m_mapActivityProg.size())`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L58) **assignment_expression** `NetCharJoin.dwNumActivityDone = static_cast<DWORD>(m_mapActivityDone.size())`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L58) **call_expression** `m_mapActivityDone.size()`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L58) **call_expression** `static_cast<DWORD>(m_mapActivityDone.size())`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L60) **assignment_expression** `NetCharJoin.bBIGHEAD = m_pGLGaeaServer->m_bBigHead`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L61) **assignment_expression** `NetCharJoin.bBIGHAND = m_pGLGaeaServer->m_bBigHand`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L63) **assignment_expression** `NetCharJoin.sStartMapID = m_sStartMapID`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L64) **assignment_expression** `NetCharJoin.dwStartGate = m_dwStartGate`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L65) **assignment_expression** `NetCharJoin.sLastCallMapID = m_sLastCallMapID`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L66) **assignment_expression** `NetCharJoin.vLastCallPos = m_vLastCallPos`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L67) **assignment_expression** `NetCharJoin.dwThaiCCafeClass = m_dwThaiCCafeClass`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L69) **assignment_expression** `NetCharJoin.nMyCCafeClass = m_nMyCCafeClass`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L71) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &NetCharJoin )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L79) **binary_expression** `i < SLOT_TSIZE`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L79) **for_statement** `for ( int i = 0; i < SLOT_TSIZE; ++i )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L79) **init_declarator** `i = 0`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L79) **update_expression** `++i`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L82) **assignment_expression** `NetMsgCharPutOnEx.PutOnItem = m_PutOnItems[i]`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L83) **assignment_expression** `NetMsgCharPutOnEx.nSlot = i`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L84) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &NetMsgCharPutOnEx )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L90) **call_expression** `m_cInventory.GetItemList()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L90) **call_expression** `m_cInventory.GetItemList()->begin()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L90) **init_declarator** `iter = m_cInventory.GetItemList()->begin()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L91) **call_expression** `m_cInventory.GetItemList()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L91) **call_expression** `m_cInventory.GetItemList()->end()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L91) **init_declarator** `iter_end = m_cInventory.GetItemList()->end()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L92) **binary_expression** `iter!=iter_end`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L92) **for_statement** `for ( ; iter!=iter_end; ++iter )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L92) **update_expression** `++iter`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L94) **init_declarator** `* pInvenItem = (*iter).second`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L97) **assignment_expression** `NetInvenItem.Data = *pInvenItem`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L99) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &NetInvenItem )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L107) **call_expression** `m_cVietnamInventory.GetItemList()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L107) **call_expression** `m_cVietnamInventory.GetItemList()->begin()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L107) **init_declarator** `iter = m_cVietnamInventory.GetItemList()->begin()`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L108) **call_expression** `m_cVietnamInventory.GetItemList()`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L108) **call_expression** `m_cVietnamInventory.GetItemList()->end()`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L108) **init_declarator** `iter_end = m_cVietnamInventory.GetItemList()->end()`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L109) **binary_expression** `iter!=iter_end`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L109) **for_statement** `for ( ; iter!=iter_end; ++iter )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L109) **update_expression** `++iter`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L111) **init_declarator** `* pInvenItem = (*iter).second`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L114) **assignment_expression** `NetInvenItem.Data = *pInvenItem`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L116) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &NetInvenItem )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L126) **call_expression** `m_ExpSkills.begin()`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L126) **init_declarator** `iter = m_ExpSkills.begin()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L127) **call_expression** `m_ExpSkills.end()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L127) **init_declarator** `iter_end = m_ExpSkills.end()`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L128) **binary_expression** `iter!=iter_end`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L128) **for_statement** `for ( ; iter!=iter_end; ++iter )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L128) **update_expression** `++iter`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L130) **init_declarator** `&sSkill = (*iter).second`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L132) **call_expression** `NetSkill.ADD ( sSkill )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L133) **binary_expression** `NetSkill.wNum == EMGLMSG_SKILLMAX`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L133) **if_statement** `if ( NetSkill.wNum == EMGLMSG_SKILLMAX )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L135) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &NetSkill )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L136) **assignment_expression** `NetSkill.wNum = 0`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L140) **binary_expression** `NetSkill.wNum != 0`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L140) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &NetSkill )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L140) **if_statement** `if ( NetSkill.wNum != 0 )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L145) **call_expression** `m_cQuestPlay.GetQuestProc()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L145) **call_expression** `m_cQuestPlay.GetQuestProc().begin()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L145) **init_declarator** `iter = m_cQuestPlay.GetQuestProc().begin()`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L146) **call_expression** `m_cQuestPlay.GetQuestProc()`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L146) **call_expression** `m_cQuestPlay.GetQuestProc().end()`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L146) **init_declarator** `iter_end = m_cQuestPlay.GetQuestProc().end()`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L147) **binary_expression** `iter!=iter_end`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L147) **for_statement** `for ( ; iter!=iter_end; ++iter )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L147) **update_expression** `++iter`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L149) **init_declarator** `*pPROG = (*iter).second`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L152) **call_expression** `pPROG->SET_BYBUFFER ( cByteStream )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L154) **init_declarator** `pBuff(NULL)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L155) **init_declarator** `dwSize(0)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L156) **call_expression** `cByteStream.GetBuffer ( pBuff, dwSize )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L159) **call_expression** `NetMsg.SETSTREAM ( pBuff, dwSize )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L160) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &NetMsg )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L166) **call_expression** `m_cQuestPlay.GetQuestEnd()`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L166) **call_expression** `m_cQuestPlay.GetQuestEnd().begin()`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L166) **init_declarator** `iter = m_cQuestPlay.GetQuestEnd().begin()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L167) **call_expression** `m_cQuestPlay.GetQuestEnd()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L167) **call_expression** `m_cQuestPlay.GetQuestEnd().end()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L167) **init_declarator** `iter_end = m_cQuestPlay.GetQuestEnd().end()`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L168) **binary_expression** `iter!=iter_end`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L168) **for_statement** `for ( ; iter!=iter_end; ++iter )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L168) **update_expression** `++iter`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L170) **init_declarator** `*pPROG = (*iter).second`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L173) **call_expression** `pPROG->SET_BYBUFFER ( cByteStream )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L175) **init_declarator** `pBuff(NULL)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L176) **init_declarator** `dwSize(0)`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L177) **call_expression** `cByteStream.GetBuffer ( pBuff, dwSize )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L180) **call_expression** `NetMsg.SETSTREAM ( pBuff, dwSize )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L181) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &NetMsg )`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L190) **call_expression** `m_mapCoolTimeID.begin()`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L190) **init_declarator** `iter = m_mapCoolTimeID.begin()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L191) **call_expression** `m_mapCoolTimeID.end()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L191) **init_declarator** `iter_end = m_mapCoolTimeID.end()`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L193) **assignment_expression** `NetCoolTime.emCoolType = EMCOOL_ITEMID`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L195) **binary_expression** `iter!=iter_end`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L195) **for_statement** `for ( ; iter!=iter_end; ++iter )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L195) **update_expression** `++iter`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L197) **init_declarator** `&sCoolTime = (*iter).second`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L199) **call_expression** `NetCoolTime.ADD ( sCoolTime )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L200) **binary_expression** `NetCoolTime.dwNum == EMGLMSG_COOLTIMEMAX`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L200) **if_statement** `if ( NetCoolTime.dwNum == EMGLMSG_COOLTIMEMAX )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L202) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &NetCoolTime )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L203) **assignment_expression** `NetCoolTime.dwNum = 0`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L207) **binary_expression** `NetCoolTime.dwNum != 0`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L207) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &NetCoolTime )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L207) **if_statement** `if ( NetCoolTime.dwNum != 0 )`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L209) **assignment_expression** `iter = m_mapCoolTimeType.begin()`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L209) **call_expression** `m_mapCoolTimeType.begin()`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L210) **assignment_expression** `iter_end = m_mapCoolTimeType.end()`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L210) **call_expression** `m_mapCoolTimeType.end()`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L212) **assignment_expression** `NetCoolTime.emCoolType = EMCOOL_ITEMTYPE`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L213) **assignment_expression** `NetCoolTime.dwNum = 0`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L215) **binary_expression** `iter!=iter_end`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L215) **for_statement** `for ( ; iter!=iter_end; ++iter )`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L215) **update_expression** `++iter`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L217) **init_declarator** `&sCoolTime = (*iter).second`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L219) **call_expression** `NetCoolTime.ADD ( sCoolTime )`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L220) **binary_expression** `NetCoolTime.dwNum == EMGLMSG_COOLTIMEMAX`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L220) **if_statement** `if ( NetCoolTime.dwNum == EMGLMSG_COOLTIMEMAX )`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L222) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &NetCoolTime )`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L223) **assignment_expression** `NetCoolTime.dwNum = 0`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L227) **binary_expression** `NetCoolTime.dwNum != 0`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L227) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &NetCoolTime )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L227) **if_statement** `if ( NetCoolTime.dwNum != 0 )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L247) **call_expression** `m_pGLGaeaServer->GetClubMan()`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L247) **init_declarator** `& cClubMan = m_pGLGaeaServer->GetClubMan()`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L248) **call_expression** `cClubMan.GetClub ( m_dwGuild )`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L248) **init_declarator** `*pCLUB = cClubMan.GetClub ( m_dwGuild )`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L251) **assignment_expression** `NetMsgInfo.dwClubID = m_dwGuild`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L253) **if_statement** `if ( pCLUB )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L255) **call_expression** `StringCchCopy ( NetMsgInfo.szClubName, CHAR_SZNAME, pCLUB->m_szName )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L257) **assignment_expression** `NetMsgInfo.dwMasterID = pCLUB->m_dwMasterID`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L258) **call_expression** `StringCchCopy ( NetMsgInfo.szMasterName, CHAR_SZNAME, pCLUB->m_szMasterName )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L259) **assignment_expression** `NetMsgInfo.dwCDCertifior = pCLUB->m_dwCDCertifior`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L261) **assignment_expression** `NetMsgInfo.dwRank = pCLUB->m_dwRank`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L263) **assignment_expression** `NetMsgInfo.dwMarkVER = pCLUB->m_dwMarkVER`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L265) **assignment_expression** `NetMsgInfo.tOrganize = pCLUB->m_tOrganize`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L266) **assignment_expression** `NetMsgInfo.tDissolution = pCLUB->m_tDissolution`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L268) **assignment_expression** `NetMsgInfo.dwAlliance = pCLUB->m_dwAlliance`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L270) **assignment_expression** `NetMsgInfo.dwMEMBER_NUM = pCLUB->GetNemberNum()`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L270) **call_expression** `pCLUB->GetNemberNum()`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L271) **assignment_expression** `NetMsgInfo.dwALLIANCE_NUM = pCLUB->GetAllianceNum()`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L271) **call_expression** `pCLUB->GetAllianceNum()`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L272) **assignment_expression** `NetMsgInfo.dwBATTLE_NUM = pCLUB->GetBattleNum()`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L272) **call_expression** `pCLUB->GetBattleNum()`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L274) **assignment_expression** `NetMsgInfo.dwBattleWin = pCLUB->m_dwBattleWin`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L275) **assignment_expression** `NetMsgInfo.dwBattleLose = pCLUB->m_dwBattleLose`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L276) **assignment_expression** `NetMsgInfo.dwBattleDraw = pCLUB->m_dwBattleDraw`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L278) **binary_expression** `pCLUB->m_dwAlliance!=CLUB_NULL`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L278) **if_statement** `if ( pCLUB->m_dwAlliance!=CLUB_NULL )`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L280) **call_expression** `cClubMan.GetClub ( pCLUB->m_dwAlliance )`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L280) **init_declarator** `*pCLUB_A = cClubMan.GetClub ( pCLUB->m_dwAlliance )`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L281) **if_statement** `if ( pCLUB_A )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L283) **assignment_expression** `NetMsgInfo.dwALLIANCE_NUM = pCLUB_A->GetAllianceNum()`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L283) **call_expression** `pCLUB_A->GetAllianceNum()`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L284) **assignment_expression** `NetMsgInfo.dwAllianceBattleWin = pCLUB_A->m_dwAllianceBattleWin`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L285) **assignment_expression** `NetMsgInfo.dwAllianceBattleLose = pCLUB_A->m_dwAllianceBattleLose`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L286) **assignment_expression** `NetMsgInfo.dwAllianceBattleDraw = pCLUB_A->m_dwAllianceBattleDraw`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L290) **binary_expression** `EMCLUB_NOTICE_LEN+1`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L290) **call_expression** `StringCchCopy ( NetMsgInfo.szNotice, EMCLUB_NOTICE_LEN+1, pCLUB->m_szNotice )`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L293) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &NetMsgInfo )`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L295) **if_statement** `if ( pCLUB )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L299) **call_expression** `pCLUB->m_mapMembers.begin()`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L299) **init_declarator** `pos = pCLUB->m_mapMembers.begin()`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L300) **call_expression** `pCLUB->m_mapMembers.end()`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L300) **init_declarator** `end = pCLUB->m_mapMembers.end()`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L301) **binary_expression** `pos!=end`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L301) **for_statement** `for ( ; pos!=end; ++pos )`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L301) **update_expression** `++pos`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L303) **init_declarator** `&sMEMBER = (*pos).second`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L304) **call_expression** `NetMsgMember.ADDMEMBER ( sMEMBER.dwID, sMEMBER.m_dwFlags, sMEMBER.m_szName )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L304) **init_declarator** `bOK = NetMsgMember.ADDMEMBER ( sMEMBER.dwID, sMEMBER.m_dwFlags, sMEMBER.m_szName )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L305) **if_statement** `if ( !bOK )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L305) **unary_expression** `!bOK`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L308) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &NetMsgMember )`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L309) **call_expression** `NetMsgMember.RESET()`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L311) **call_expression** `NetMsgMember.ADDMEMBER ( sMEMBER.dwID, sMEMBER.m_dwFlags, sMEMBER.m_szName )`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L316) **binary_expression** `NetMsgMember.dwMemberNum > 0`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L316) **if_statement** `if ( NetMsgMember.dwMemberNum > 0 )`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L318) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &NetMsgMember )`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L319) **call_expression** `NetMsgMember.RESET()`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L323) **if_statement** `if ( pCLUB )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L325) **binary_expression** `pCLUB->m_dwAlliance!=CLUB_NULL`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L325) **if_statement** `if ( pCLUB->m_dwAlliance!=CLUB_NULL )`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L327) **call_expression** `m_pGLGaeaServer->GetClubMan()`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L327) **init_declarator** `& cClubMan = m_pGLGaeaServer->GetClubMan()`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L328) **call_expression** `cClubMan.GetClub ( pCLUB->m_dwAlliance )`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L328) **init_declarator** `*pCLUB_A = cClubMan.GetClub ( pCLUB->m_dwAlliance )`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L329) **if_statement** `if ( pCLUB_A )`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L333) **call_expression** `pCLUB_A->m_setAlliance.begin()`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L333) **init_declarator** `pos = pCLUB_A->m_setAlliance.begin()`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L334) **call_expression** `pCLUB_A->m_setAlliance.end()`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L334) **init_declarator** `end = pCLUB_A->m_setAlliance.end()`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L335) **binary_expression** `pos!=end`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L335) **for_statement** `for ( ; pos!=end; ++pos )`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L335) **update_expression** `++pos`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L337) **init_declarator** `&sALLIANCE = (*pos)`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L339) **call_expression** `NetMsgAlliance.ADDALLIANCE ( sALLIANCE.m_dwID, sALLIANCE.m_szName )`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L339) **init_declarator** `bOK = NetMsgAlliance.ADDALLIANCE ( sALLIANCE.m_dwID, sALLIANCE.m_szName )`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L340) **if_statement** `if ( !bOK )`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L340) **unary_expression** `!bOK`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L343) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &NetMsgAlliance )`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L344) **call_expression** `NetMsgAlliance.RESET()`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L346) **call_expression** `NetMsgAlliance.ADDALLIANCE ( sALLIANCE.m_dwID, sALLIANCE.m_szName )`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L351) **binary_expression** `NetMsgAlliance.dwAllianceNum > 0`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L351) **if_statement** `if ( NetMsgAlliance.dwAllianceNum > 0 )`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L353) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &NetMsgAlliance )`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L354) **call_expression** `NetMsgAlliance.RESET()`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L360) **if_statement** `if ( pCLUB )`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L364) **call_expression** `pCLUB->m_mapBattle.begin()`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L364) **init_declarator** `pos = pCLUB->m_mapBattle.begin()`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L365) **call_expression** `pCLUB->m_mapBattle.end()`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L365) **init_declarator** `end = pCLUB->m_mapBattle.end()`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L366) **binary_expression** `pos!=end`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L366) **for_statement** `for ( ; pos!=end; ++pos )`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L366) **update_expression** `++pos`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L368) **init_declarator** `&sBattle = (*pos).second`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L369) **init_declarator** `sBattleLoby = sBattle`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L370) **call_expression** `NetMsgBattle.ADDBATTLE ( sBattleLoby )`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L370) **init_declarator** `bOK = NetMsgBattle.ADDBATTLE ( sBattleLoby )`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L371) **if_statement** `if ( !bOK )`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L371) **unary_expression** `!bOK`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L374) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &NetMsgBattle )`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L375) **call_expression** `NetMsgBattle.RESET()`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L377) **call_expression** `NetMsgBattle.ADDBATTLE ( sBattleLoby )`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L382) **binary_expression** `NetMsgBattle.dwBattleNum > 0`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L382) **if_statement** `if ( NetMsgBattle.dwBattleNum > 0 )`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L384) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &NetMsgBattle )`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L385) **call_expression** `NetMsgBattle.RESET()`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L393) **binary_expression** `i<FITEMFACT_SIZE`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L393) **for_statement** `for( int i=0; i<FITEMFACT_SIZE; ++i )`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L393) **init_declarator** `i=0`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L393) **update_expression** `++i`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L395) **assignment_expression** `NetItemFood.sFITEMFACT[i] = m_sFITEMFACT[i]`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L398) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &NetItemFood )`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L404) **call_expression** `m_mapActivityProg.begin()`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L404) **init_declarator** `iter_start = m_mapActivityProg.begin()`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L405) **call_expression** `m_mapActivityProg.end()`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L405) **init_declarator** `iter_end = m_mapActivityProg.end()`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L406) **binary_expression** `iter_start != iter_end`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L406) **for_statement** `for ( ; iter_start != iter_end; ++iter_start )`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L406) **update_expression** `++iter_start`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L408) **init_declarator** `&sactivity_data = (*iter_start).second`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L409) **call_expression** `net_msg_activity.ADD ( sactivity_data )`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L410) **binary_expression** `net_msg_activity.dwNum == EMGLMSG_ACTIVITY_MAX`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L410) **if_statement** `if ( net_msg_activity.dwNum == EMGLMSG_ACTIVITY_MAX )`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L412) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &net_msg_activity )`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L413) **assignment_expression** `net_msg_activity.dwNum = 0`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L417) **binary_expression** `net_msg_activity.dwNum != 0`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L417) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &net_msg_activity )`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L417) **if_statement** `if ( net_msg_activity.dwNum != 0 )`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L423) **call_expression** `m_mapActivityDone.begin()`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L423) **init_declarator** `iter_start = m_mapActivityDone.begin()`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L424) **call_expression** `m_mapActivityDone.end()`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L424) **init_declarator** `iter_end = m_mapActivityDone.end()`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L425) **binary_expression** `iter_start != iter_end`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L425) **for_statement** `for ( ; iter_start != iter_end; ++iter_start )`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L425) **update_expression** `++iter_start`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L427) **init_declarator** `&sactivity_data = (*iter_start).second`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L428) **call_expression** `net_msg_activity.ADD ( sactivity_data )`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L429) **binary_expression** `net_msg_activity.dwNum == EMGLMSG_ACTIVITY_MAX`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L429) **if_statement** `if ( net_msg_activity.dwNum == EMGLMSG_ACTIVITY_MAX )`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L431) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &net_msg_activity )`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L432) **assignment_expression** `net_msg_activity.dwNum = 0`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L436) **binary_expression** `net_msg_activity.dwNum != 0`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L436) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &net_msg_activity )`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L436) **if_statement** `if ( net_msg_activity.dwNum != 0 )`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L439) **return_statement** `return S_OK;`


### GLChar::MsgClubInfo — [L442–495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L442-L495)

`HRESULT GLChar::MsgClubInfo ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L446) **call_expression** `m_pGLGaeaServer->GetClubMan()`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L446) **init_declarator** `& cClubMan = m_pGLGaeaServer->GetClubMan()`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L447) **call_expression** `cClubMan.GetClub ( m_dwGuild )`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L447) **init_declarator** `*pCLUB = cClubMan.GetClub ( m_dwGuild )`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L448) **if_statement** `if ( !pCLUB )`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L448) **return_statement** `return S_OK;`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L448) **unary_expression** `!pCLUB`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L451) **assignment_expression** `NetMsgInfo.dwClubID = m_dwGuild`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L453) **call_expression** `StringCchCopy ( NetMsgInfo.szClubName, CHAR_SZNAME, pCLUB->m_szName )`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L455) **assignment_expression** `NetMsgInfo.dwMasterID = pCLUB->m_dwMasterID`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L456) **call_expression** `StringCchCopy ( NetMsgInfo.szMasterName, CHAR_SZNAME, pCLUB->m_szMasterName )`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L457) **assignment_expression** `NetMsgInfo.dwCDCertifior = pCLUB->m_dwCDCertifior`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L459) **call_expression** `StringCchCopy ( NetMsgInfo.szNickName, CHAR_SZNAME, m_szNick )`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L461) **assignment_expression** `NetMsgInfo.dwMarkVER = pCLUB->m_dwMarkVER`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L462) **assignment_expression** `NetMsgInfo.dwRank = pCLUB->m_dwRank`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L464) **assignment_expression** `NetMsgInfo.tOrganize = pCLUB->m_tOrganize`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L465) **assignment_expression** `NetMsgInfo.tDissolution = pCLUB->m_tDissolution`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L466) **binary_expression** `EMCLUB_NOTICE_LEN+1`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L466) **call_expression** `StringCchCopy ( NetMsgInfo.szNotice, EMCLUB_NOTICE_LEN+1, pCLUB->m_szNotice )`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L468) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &NetMsgInfo )`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L471) **call_expression** `pCLUB->m_mapMembers.begin()`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L471) **init_declarator** `pos = pCLUB->m_mapMembers.begin()`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L472) **call_expression** `pCLUB->m_mapMembers.end()`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L472) **init_declarator** `end = pCLUB->m_mapMembers.end()`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L473) **binary_expression** `pos!=end`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L473) **for_statement** `for ( ; pos!=end; ++pos )`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L473) **update_expression** `++pos`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L475) **init_declarator** `&sMEMBER = (*pos).second`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L476) **call_expression** `NetMsgMember.ADDMEMBER ( sMEMBER.dwID, sMEMBER.m_dwFlags, sMEMBER.m_szName )`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L476) **init_declarator** `bFULL = NetMsgMember.ADDMEMBER ( sMEMBER.dwID, sMEMBER.m_dwFlags, sMEMBER.m_szName )`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L477) **if_statement** `if ( bFULL )`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L480) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &NetMsgMember )`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L481) **call_expression** `NetMsgMember.RESET()`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L483) **call_expression** `NetMsgMember.ADDMEMBER ( sMEMBER.dwID, sMEMBER.m_dwFlags, sMEMBER.m_szName )`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L488) **binary_expression** `NetMsgMember.dwMemberNum > 0`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L488) **if_statement** `if ( NetMsgMember.dwMemberNum > 0 )`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L490) **call_expression** `m_pGLGaeaServer->SENDTOAGENT ( m_dwClientID, &NetMsgMember )`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L491) **call_expression** `NetMsgMember.RESET()`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L494) **return_statement** `return S_OK;`


### GLChar::ReqNetMsg_Drop — [L497–659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L497-L659)

`NET_MSG_GENERIC* GLChar::ReqNetMsg_Drop ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L500) **assignment_expression** `NetMsg = GLMSG::SNETDROP_PC()`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L500) **call_expression** `GLMSG::SNETDROP_PC()`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L502) **init_declarator** `&dropChar = NetMsg.Data`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L504) **call_expression** `StringCchCopy ( dropChar.szName, CHAR_SZNAME, m_szName )`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L505) **assignment_expression** `dropChar.emTribe = m_emTribe`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L506) **assignment_expression** `dropChar.emClass = m_emClass`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L507) **assignment_expression** `dropChar.wSchool = m_wSchool`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L508) **assignment_expression** `dropChar.wHair = m_wHair`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L509) **assignment_expression** `dropChar.wHairColor = m_wHairColor`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L510) **assignment_expression** `dropChar.wFace = m_wFace`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L511) **assignment_expression** `dropChar.wSex = m_wSex`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L512) **assignment_expression** `dropChar.nBright = m_nBright`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L515) **binary_expression** `i<SKILL_SUMMON_MAX_CLIENT_NUM`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L515) **for_statement** `for ( int i=0; i<SKILL_SUMMON_MAX_CLIENT_NUM; ++i )`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L515) **init_declarator** `i=0`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L515) **update_expression** `++i`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L516) **assignment_expression** `dropChar.dwSummonGUID[i] = m_dwSummonGUID_FLD[i]`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L518) **assignment_expression** `dropChar.dwCharID = m_dwCharID`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L519) **assignment_expression** `dropChar.wLevel = m_wLevel`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L520) **assignment_expression** `dropChar.dwGuild = m_dwGuild`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L522) **assignment_expression** `dropChar.m_bItemShopOpen = m_bItemShopOpen`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L523) **assignment_expression** `dropChar.m_dwANISUBTYPE = m_dwANISUBSELECT`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L525) **binary_expression** `dropChar.dwGuild!=CLUB_NULL`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L525) **if_statement** `if ( dropChar.dwGuild!=CLUB_NULL )`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L527) **call_expression** `m_pGLGaeaServer->GetClubMan()`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L527) **init_declarator** `&cClubMan = m_pGLGaeaServer->GetClubMan()`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L528) **call_expression** `cClubMan.GetClub ( dropChar.dwGuild )`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L528) **init_declarator** `*pCLUB = cClubMan.GetClub ( dropChar.dwGuild )`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L529) **if_statement** `if ( pCLUB )`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L531) **assignment_expression** `dropChar.dwGuildMarkVer = pCLUB->m_dwMarkVER`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L532) **assignment_expression** `dropChar.dwGuildMaster = pCLUB->m_dwMasterID`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L533) **assignment_expression** `dropChar.dwFLAGS \|= SDROP_CHAR::CLUB_CD`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L533) **call_expression** `pCLUB->IsMemberFlgCDCertify ( m_dwCharID )`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L533) **if_statement** `if ( pCLUB->IsMemberFlgCDCertify ( m_dwCharID ) )`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L535) **call_expression** `StringCchCopy ( dropChar.szClubName, CHAR_SZNAME, pCLUB->m_szName )`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L537) **assignment_expression** `dropChar.dwAlliance = pCLUB->m_dwAlliance`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L544) **call_expression** `StringCchCopy ( dropChar.szNick, CHAR_SZNAME, m_szNick )`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L548) **binary_expression** `m_dwPartyID!=GAEAID_NULL`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L548) **if_statement** `if ( m_dwPartyID!=GAEAID_NULL )`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L550) **call_expression** `m_pGLGaeaServer->GetParty(m_dwPartyID)`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L550) **init_declarator** `* pParty = m_pGLGaeaServer->GetParty(m_dwPartyID)`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L551) **if_statement** `if ( pParty )`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L553) **assignment_expression** `dropChar.dwParty = m_dwPartyID`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L554) **assignment_expression** `dropChar.dwPMasterID = pParty->m_dwMASTER`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L558) **assignment_expression** `dropChar.sHP = m_sHP`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L560) **assignment_expression** `dropChar.dwGaeaID = m_dwGaeaID`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L561) **assignment_expression** `dropChar.sMapID = m_sMapID`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L562) **assignment_expression** `dropChar.dwCeID = m_dwCeID`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L563) **assignment_expression** `dropChar.vPos = m_vPos`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L564) **assignment_expression** `dropChar.vDir = m_vDir`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L566) **assignment_expression** `dropChar.Action = m_Action`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L567) **assignment_expression** `dropChar.dwActState = m_dwActState`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L568) **assignment_expression** `dropChar.vTarPos = m_TargetID.vPos`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L570) **assignment_expression** `dropChar.m_fScaleRange = m_fScaleRange`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L573) **assignment_expression** `dropChar.m_bBoosterStart = m_bBoosterStart`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L576) **call_expression** `StringCchCopy ( dropChar.szBadge, CHAR_SZNAME, m_szBadge )`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L579) **assignment_expression** `dropChar.dwUserID = GetUserID()`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L579) **call_expression** `GetUserID()`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L580) **assignment_expression** `dropChar.dwUserLevel = m_dwUserLvl`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L582) **binary_expression** `dropChar.Action==GLAT_MOVE`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L582) **if_statement** `if ( dropChar.Action==GLAT_MOVE )`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L584) **call_expression** `m_actorMove.PathIsActive()`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L584) **if_statement** `if ( m_actorMove.PathIsActive() )`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L586) **assignment_expression** `dropChar.vTarPos = m_actorMove.GetTargetPosition()`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L586) **call_expression** `m_actorMove.GetTargetPosition()`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L590) **assignment_expression** `dropChar.Action = GLAT_IDLE`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L594) **binary_expression** `i<SKILLFACT_SIZE`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L594) **call_expression** `dropChar.sSKILLFACT[i].Assign ( m_sSKILLFACT[i], i )`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L594) **for_statement** `for ( int i=0; i<SKILLFACT_SIZE; ++i )`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L594) **init_declarator** `i=0`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L594) **update_expression** `++i`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L595) **assignment_expression** `dropChar.sSTATEBLOWS[i] = m_sSTATEBLOWS[i]`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L595) **binary_expression** `i<EMBLOW_MULTI`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L595) **for_statement** `for ( int i=0; i<EMBLOW_MULTI; ++i )`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L595) **init_declarator** `i=0`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L595) **update_expression** `++i`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L596) **binary_expression** `i<SLOT_NSIZE_S_2`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L596) **call_expression** `dropChar.m_PutOnItems[i].Assign ( m_PutOnItems[i] )`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L596) **for_statement** `for ( int i=0; i<SLOT_NSIZE_S_2; i++ )`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L596) **init_declarator** `i=0`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L596) **update_expression** `i++`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L599) **binary_expression** `i<FITEMFACT_SIZE`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L599) **for_statement** `for ( int i=0; i<FITEMFACT_SIZE; ++i )`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L599) **init_declarator** `i=0`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L599) **update_expression** `++i`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L600) **call_expression** `dropChar.sFITEMFACT[i].Assign ( m_sFITEMFACT[i], i )`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L603) **binary_expression** `i<SYSTEM_BUFF_SIZE`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L603) **for_statement** `for ( int i=0; i<SYSTEM_BUFF_SIZE; ++i )`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L603) **init_declarator** `i=0`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L603) **update_expression** `++i`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L604) **call_expression** `dropChar.sSYSTEM_BUFF[i].Assign ( m_sSYSTEM_BUFF[i], i )`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L607) **assignment_expression** `iter_EffNum = m_setLandEffectNum.begin()`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L607) **call_expression** `m_setLandEffectNum.begin()`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L608) **init_declarator** `i=0`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L609) **binary_expression** `iter_EffNum != m_setLandEffectNum.end()`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L609) **call_expression** `m_setLandEffectNum.end()`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L609) **for_statement** `for( ; iter_EffNum != m_setLandEffectNum.end(); ++iter_EffNum )`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L609) **update_expression** `++iter_EffNum`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L611) **binary_expression** `i >= EMLANDEFFECT_MULTI`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L611) **break_statement** `break;`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L611) **if_statement** `if( i >= EMLANDEFFECT_MULTI )`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L612) **assignment_expression** `dropChar.nLandEffect[i] = *iter_EffNum`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L613) **update_expression** `i++`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L617) **assignment_expression** `dropChar.m_bUseArmSub = m_bUseArmSub`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L619) **binary_expression** `m_fGenAge < 0.6f`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L619) **if_statement** `if ( m_fGenAge < 0.6f )`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L620) **assignment_expression** `dropChar.dwFLAGS \|= SDROP_CHAR::CHAR_GEN`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L622) **assignment_expression** `dropChar.sPASSIVE_SKILL = m_sSUM_PASSIVE`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L624) **assignment_expression** `dropChar.sQITEMFACT = m_sQITEMFACT`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L625) **assignment_expression** `dropChar.sEVENTFACT = m_pGLGaeaServer->m_sEVENTFACT`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L626) **assignment_expression** `dropChar.sPKCOMBOCOUNT = m_sPKCOMBOCOUNT`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L628) **call_expression** `m_sPassenger.Valid()`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L628) **if_statement** `if ( m_sPassenger.Valid() )`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L630) **assignment_expression** `dropChar.m_bPassenger = m_bPassenger`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L631) **if_statement** `if ( m_bPassenger )`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L633) **assignment_expression** `dropChar.m_sVehicle.m_dwDriverID = m_sPassenger.GetDriver()`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L633) **call_expression** `m_sPassenger.GetDriver()`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L637) **call_expression** `m_sVehicle.IsActiveValue()`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L637) **if_statement** `if ( m_sVehicle.IsActiveValue() )`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L639) **assignment_expression** `dropChar.m_bVehicle = m_bVehicle`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L640) **assignment_expression** `dropChar.m_sVehicle.m_dwGUID = m_sVehicle.m_dwGUID`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L641) **assignment_expression** `dropChar.m_sVehicle.m_emTYPE = m_sVehicle.m_emTYPE`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L642) **assignment_expression** `dropChar.m_sVehicle.m_sVehicleID = m_sVehicle.m_sVehicleID`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L644) **binary_expression** `i < VEHICLE_ACCETYPE_SIZE`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L644) **for_statement** `for ( int i =0; i < VEHICLE_ACCETYPE_SIZE; ++i )`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L644) **init_declarator** `i =0`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L644) **update_expression** `++i`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L646) **call_expression** `dropChar.m_sVehicle.m_PutOnItems[i].Assign( m_sVehicle.m_PutOnItems[i] )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L650) **binary_expression** `i<BIKE_COLOR_SLOT_PART_SIZE`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L650) **for_statement** `for( WORD i=0; i<BIKE_COLOR_SLOT_PART_SIZE; ++i )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L650) **init_declarator** `i=0`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L650) **update_expression** `++i`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L651) **assignment_expression** `dropChar.m_sVehicle.m_wColor[i] = m_sVehicle.m_wColor[i]`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L655) **assignment_expression** `dropChar.m_wCaptureTheFlagTeam = m_wCaptureTheFlagTeam`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L656) **assignment_expression** `dropChar.m_bCaptureTheFlagHoldFlag = m_bCaptureTheFlagHoldFlag`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L658) **cast_expression** `(NET_MSG_GENERIC*) &NetMsg`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L658) **return_statement** `return (NET_MSG_GENERIC*) &NetMsg;`


### GLChar::SETFIELDPET — [L661–676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L661-L676)

`void GLChar::SETFIELDPET ( PSFIELDCROW pFIELDCROW )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L663) **call_expression** `GASSERT(pFIELDCROW)`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L664) **binary_expression** `pFIELDCROW->dwID<m_pGLGaeaServer->GetMaxClient()`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L664) **call_expression** `GASSERT(pFIELDCROW->dwID<m_pGLGaeaServer->GetMaxClient())`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L664) **call_expression** `m_pGLGaeaServer->GetMaxClient()`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L665) **binary_expression** `pFIELDCROW->emCROW==CROW_PET`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L665) **call_expression** `GASSERT(pFIELDCROW->emCROW==CROW_PET)`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L667) **if_statement** `if ( !pFIELDCROW )`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L667) **return_statement** `return;`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L667) **unary_expression** `!pFIELDCROW`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L668) **binary_expression** `pFIELDCROW->dwID>=m_pGLGaeaServer->GetMaxClient()`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L668) **call_expression** `m_pGLGaeaServer->GetMaxClient()`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L668) **if_statement** `if ( pFIELDCROW->dwID>=m_pGLGaeaServer->GetMaxClient() )`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L670) **call_expression** `CDebugSet::ToListView ( "<string>", pFIELDCROW->dwID )`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L671) **return_statement** `return;`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L673) **binary_expression** `pFIELDCROW->emCROW!=CROW_PET`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L673) **if_statement** `if ( pFIELDCROW->emCROW!=CROW_PET )`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L673) **return_statement** `return;`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L675) **assignment_expression** `m_arrayFieldPET[pFIELDCROW->dwID] = pFIELDCROW`


### GLChar::SETFIELDSUMMON — [L678–693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L678-L693)

`void GLChar::SETFIELDSUMMON ( PSFIELDCROW pFIELDCROW )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L680) **call_expression** `GASSERT(pFIELDCROW)`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L681) **binary_expression** `pFIELDCROW->dwID<m_pGLGaeaServer->GetMaxClient()`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L681) **call_expression** `GASSERT(pFIELDCROW->dwID<m_pGLGaeaServer->GetMaxClient())`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L681) **call_expression** `m_pGLGaeaServer->GetMaxClient()`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L682) **binary_expression** `pFIELDCROW->emCROW==CROW_SUMMON`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L682) **call_expression** `GASSERT(pFIELDCROW->emCROW==CROW_SUMMON)`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L684) **if_statement** `if ( !pFIELDCROW )`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L684) **return_statement** `return;`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L684) **unary_expression** `!pFIELDCROW`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L685) **binary_expression** `pFIELDCROW->dwID>=m_pGLGaeaServer->GetMaxClient()`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L685) **call_expression** `m_pGLGaeaServer->GetMaxClient()`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L685) **if_statement** `if ( pFIELDCROW->dwID>=m_pGLGaeaServer->GetMaxClient() )`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L687) **call_expression** `CDebugSet::ToListView ( "<string>", pFIELDCROW->dwID )`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L688) **return_statement** `return;`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L690) **binary_expression** `pFIELDCROW->emCROW!=CROW_SUMMON`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L690) **if_statement** `if ( pFIELDCROW->emCROW!=CROW_SUMMON )`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L690) **return_statement** `return;`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L692) **assignment_expression** `m_arrayFieldSummon[pFIELDCROW->dwID] = pFIELDCROW`


### GLChar::SETFIELDPC — [L695–706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L695-L706)

`void GLChar::SETFIELDPC ( PSFIELDCROW pFIELDCROW )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L697) **call_expression** `GASSERT(pFIELDCROW)`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L698) **binary_expression** `pFIELDCROW->dwID<m_pGLGaeaServer->GetMaxClient()`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L698) **call_expression** `GASSERT(pFIELDCROW->dwID<m_pGLGaeaServer->GetMaxClient())`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L698) **call_expression** `m_pGLGaeaServer->GetMaxClient()`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L699) **binary_expression** `pFIELDCROW->emCROW==CROW_PC`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L699) **call_expression** `GASSERT(pFIELDCROW->emCROW==CROW_PC)`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L701) **if_statement** `if ( !pFIELDCROW )`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L701) **return_statement** `return;`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L701) **unary_expression** `!pFIELDCROW`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L702) **binary_expression** `pFIELDCROW->dwID>=m_pGLGaeaServer->GetMaxClient()`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L702) **call_expression** `m_pGLGaeaServer->GetMaxClient()`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L702) **if_statement** `if ( pFIELDCROW->dwID>=m_pGLGaeaServer->GetMaxClient() )`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L702) **return_statement** `return;`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L703) **binary_expression** `pFIELDCROW->emCROW!=CROW_PC`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L703) **if_statement** `if ( pFIELDCROW->emCROW!=CROW_PC )`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L703) **return_statement** `return;`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L705) **assignment_expression** `m_arrayFieldPC[pFIELDCROW->dwID] = pFIELDCROW`


### GLChar::SETFIELDCROW — [L708–719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L708-L719)

`void GLChar::SETFIELDCROW ( PSFIELDCROW pFIELDCROW )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L710) **call_expression** `GASSERT(pFIELDCROW)`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L711) **binary_expression** `pFIELDCROW->dwID<MAXCROW`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L711) **call_expression** `GASSERT(pFIELDCROW->dwID<MAXCROW)`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L712) **binary_expression** `pFIELDCROW->emCROW==CROW_MOB`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L712) **call_expression** `GASSERT(pFIELDCROW->emCROW==CROW_MOB)`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L714) **if_statement** `if ( !pFIELDCROW )`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L714) **return_statement** `return;`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L714) **unary_expression** `!pFIELDCROW`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L715) **binary_expression** `pFIELDCROW->dwID>=MAXCROW`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L715) **if_statement** `if ( pFIELDCROW->dwID>=MAXCROW )`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L715) **return_statement** `return;`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L716) **binary_expression** `pFIELDCROW->emCROW!=CROW_MOB`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L716) **if_statement** `if ( pFIELDCROW->emCROW!=CROW_MOB )`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L716) **return_statement** `return;`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L718) **assignment_expression** `m_arrayFieldCROW[pFIELDCROW->dwID] = pFIELDCROW`


### GLChar::SETFIELDMATERIAL — [L721–732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L721-L732)

`void GLChar::SETFIELDMATERIAL ( PSFIELDCROW pFIELDCROW )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L723) **call_expression** `GASSERT(pFIELDCROW)`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L724) **binary_expression** `pFIELDCROW->dwID<MAXCROW`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L724) **call_expression** `GASSERT(pFIELDCROW->dwID<MAXCROW)`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L725) **binary_expression** `pFIELDCROW->emCROW==CROW_MATERIAL`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L725) **call_expression** `GASSERT(pFIELDCROW->emCROW==CROW_MATERIAL)`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L727) **if_statement** `if ( !pFIELDCROW )`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L727) **return_statement** `return;`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L727) **unary_expression** `!pFIELDCROW`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L728) **binary_expression** `pFIELDCROW->dwID>=MAXCROW`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L728) **if_statement** `if ( pFIELDCROW->dwID>=MAXCROW )`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L728) **return_statement** `return;`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L729) **binary_expression** `pFIELDCROW->emCROW!=CROW_MATERIAL`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L729) **if_statement** `if ( pFIELDCROW->emCROW!=CROW_MATERIAL )`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L729) **return_statement** `return;`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L731) **assignment_expression** `m_arrayFieldMATERIAL[pFIELDCROW->dwID] = pFIELDCROW`


### GLChar::SETFIELDITEM — [L734–745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L734-L745)

`void GLChar::SETFIELDITEM ( PSFIELDCROW pFIELDCROW )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L736) **call_expression** `GASSERT(pFIELDCROW)`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L737) **binary_expression** `pFIELDCROW->dwID<MAXITEM`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L737) **call_expression** `GASSERT(pFIELDCROW->dwID<MAXITEM)`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L738) **binary_expression** `pFIELDCROW->emCROW==CROW_ITEM`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L738) **call_expression** `GASSERT(pFIELDCROW->emCROW==CROW_ITEM)`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L740) **if_statement** `if ( !pFIELDCROW )`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L740) **return_statement** `return;`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L740) **unary_expression** `!pFIELDCROW`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L741) **binary_expression** `pFIELDCROW->dwID>=MAXITEM`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L741) **if_statement** `if ( pFIELDCROW->dwID>=MAXITEM )`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L741) **return_statement** `return;`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L742) **binary_expression** `pFIELDCROW->emCROW!=CROW_ITEM`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L742) **if_statement** `if ( pFIELDCROW->emCROW!=CROW_ITEM )`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L742) **return_statement** `return;`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L744) **assignment_expression** `m_arrayFieldITEM[pFIELDCROW->dwID] = pFIELDCROW`


### GLChar::SETFIELDMONEY — [L747–758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L747-L758)

`void GLChar::SETFIELDMONEY ( PSFIELDCROW pFIELDCROW )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L749) **call_expression** `GASSERT(pFIELDCROW)`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L750) **binary_expression** `pFIELDCROW->dwID<MAXMONEY`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L750) **call_expression** `GASSERT(pFIELDCROW->dwID<MAXMONEY)`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L751) **binary_expression** `pFIELDCROW->emCROW==CROW_MONEY`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L751) **call_expression** `GASSERT(pFIELDCROW->emCROW==CROW_MONEY)`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L753) **if_statement** `if ( !pFIELDCROW )`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L753) **return_statement** `return;`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L753) **unary_expression** `!pFIELDCROW`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L754) **binary_expression** `pFIELDCROW->dwID>=MAXMONEY`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L754) **if_statement** `if ( pFIELDCROW->dwID>=MAXMONEY )`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L754) **return_statement** `return;`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L755) **binary_expression** `pFIELDCROW->emCROW!=CROW_MONEY`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L755) **if_statement** `if ( pFIELDCROW->emCROW!=CROW_MONEY )`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L755) **return_statement** `return;`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L757) **assignment_expression** `m_arrayFieldMONEY[pFIELDCROW->dwID] = pFIELDCROW`


### GLChar::RESETFIELDPET — [L760–770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L760-L770)

`void GLChar::RESETFIELDPET ( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L762) **binary_expression** `dwID<m_pGLGaeaServer->GetMaxClient()`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L762) **call_expression** `GASSERT(dwID<m_pGLGaeaServer->GetMaxClient())`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L762) **call_expression** `m_pGLGaeaServer->GetMaxClient()`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L763) **binary_expression** `dwID>=m_pGLGaeaServer->GetMaxClient()`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L763) **call_expression** `m_pGLGaeaServer->GetMaxClient()`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L763) **if_statement** `if ( dwID>=m_pGLGaeaServer->GetMaxClient() )`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L765) **call_expression** `CDebugSet::ToListView ( "<string>", dwID )`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L766) **return_statement** `return;`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L769) **assignment_expression** `m_arrayFieldPET[dwID] = NULL`


### GLChar::RESETFIELDSUMMON — [L772–782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L772-L782)

`void GLChar::RESETFIELDSUMMON ( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L774) **binary_expression** `dwID<m_pGLGaeaServer->GetMaxClient()`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L774) **call_expression** `GASSERT(dwID<m_pGLGaeaServer->GetMaxClient())`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L774) **call_expression** `m_pGLGaeaServer->GetMaxClient()`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L775) **binary_expression** `dwID>=m_pGLGaeaServer->GetMaxClient()`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L775) **call_expression** `m_pGLGaeaServer->GetMaxClient()`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L775) **if_statement** `if ( dwID>=m_pGLGaeaServer->GetMaxClient() )`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L777) **call_expression** `CDebugSet::ToListView ( "<string>", dwID )`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L778) **return_statement** `return;`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L781) **assignment_expression** `m_arrayFieldSummon[dwID] = NULL`


### GLChar::RESETFIELDPC — [L784–790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L784-L790)

`void GLChar::RESETFIELDPC ( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L786) **binary_expression** `dwID<m_pGLGaeaServer->GetMaxClient()`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L786) **call_expression** `GASSERT(dwID<m_pGLGaeaServer->GetMaxClient())`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L786) **call_expression** `m_pGLGaeaServer->GetMaxClient()`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L787) **binary_expression** `dwID>=m_pGLGaeaServer->GetMaxClient()`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L787) **call_expression** `m_pGLGaeaServer->GetMaxClient()`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L787) **if_statement** `if ( dwID>=m_pGLGaeaServer->GetMaxClient() )`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L787) **return_statement** `return;`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L789) **assignment_expression** `m_arrayFieldPC[dwID] = NULL`


### GLChar::RESETFIELDCROW — [L792–798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L792-L798)

`void GLChar::RESETFIELDCROW ( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L794) **binary_expression** `dwID<MAXCROW`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L794) **call_expression** `GASSERT(dwID<MAXCROW)`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L795) **binary_expression** `dwID>=MAXCROW`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L795) **if_statement** `if ( dwID>=MAXCROW )`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L795) **return_statement** `return;`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L797) **assignment_expression** `m_arrayFieldCROW[dwID] = NULL`


### GLChar::RESETFIELDMATERIAL — [L800–806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L800-L806)

`void GLChar::RESETFIELDMATERIAL ( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L802) **binary_expression** `dwID<MAXCROW`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L802) **call_expression** `GASSERT(dwID<MAXCROW)`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L803) **binary_expression** `dwID>=MAXCROW`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L803) **if_statement** `if ( dwID>=MAXCROW )`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L803) **return_statement** `return;`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L805) **assignment_expression** `m_arrayFieldMATERIAL[dwID] = NULL`


### GLChar::RESETFIELDITEM — [L809–815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L809-L815)

`void GLChar::RESETFIELDITEM ( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L811) **binary_expression** `dwID<MAXITEM`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L811) **call_expression** `GASSERT(dwID<MAXITEM)`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L812) **binary_expression** `dwID>=MAXITEM`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L812) **if_statement** `if ( dwID>=MAXITEM )`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L812) **return_statement** `return;`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L814) **assignment_expression** `m_arrayFieldITEM[dwID] = NULL`


### GLChar::RESETFIELDMONEY — [L817–824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L817-L824)

`void GLChar::RESETFIELDMONEY ( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L819) **binary_expression** `dwID<MAXMONEY`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L819) **call_expression** `GASSERT(dwID<MAXMONEY)`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L820) **binary_expression** `dwID>=MAXMONEY`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L820) **if_statement** `if ( dwID>=MAXMONEY )`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L820) **return_statement** `return;`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L822) **assignment_expression** `m_arrayFieldMONEY[dwID] = NULL`


### GLChar::GetViewAround — [L830–1209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L830-L1209)

`HRESULT GLChar::GetViewAround ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L834) **call_expression** `m_pGLGaeaServer->GetMsgServer()`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L834) **init_declarator** `*pMsgServer = m_pGLGaeaServer->GetMsgServer()`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L835) **binary_expression** `pMsgServer==NULL`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L835) **if_statement** `if ( pMsgServer==NULL )`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L835) **return_statement** `return E_FAIL;`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L837) **call_expression** `GetPosition()`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L837) **call_expression** `int ( GetPosition().x )`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L837) **init_declarator** `nX = int ( GetPosition().x )`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L838) **call_expression** `GetPosition()`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L838) **call_expression** `int ( GetPosition().z )`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L838) **init_declarator** `nZ = int ( GetPosition().z )`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L840) **call_expression** `m_pLandMan->GetLandTree()`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L840) **init_declarator** `* pLandTree = m_pLandMan->GetLandTree()`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L841) **init_declarator** `* pQuadNode = NULL`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L842) **binary_expression** `nX+MAX_VIEWRANGE`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L842) **binary_expression** `nX-MAX_VIEWRANGE`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L842) **binary_expression** `nZ+MAX_VIEWRANGE`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L842) **binary_expression** `nZ-MAX_VIEWRANGE`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L842) **init_declarator** `bRect(nX+MAX_VIEWRANGE,nZ+MAX_VIEWRANGE,nX-MAX_VIEWRANGE,nZ-MAX_VIEWRANGE)`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L843) **call_expression** `pLandTree->FindNodes ( bRect, pLandTree->GetRootNode(), &pQuadNode )`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L843) **call_expression** `pLandTree->GetRootNode()`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L848) **assignment_expression** `pQuadNode = pQuadNode->pFindNext`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L848) **for_statement** `for ( ; pQuadNode; pQuadNode = pQuadNode->pFindNext )`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L850) **init_declarator** `*pLandNode = pQuadNode->pData`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L852) **binary_expression** `pLandTree->GetCellNum()>pQuadNode->dwCID`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L852) **binary_expression** `pLandTree->GetCellNum()>pQuadNode->dwCID&&"<string>"`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L852) **call_expression** `GASSERT(pLandTree->GetCellNum()>pQuadNode->dwCID&&"<string>")`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L852) **call_expression** `pLandTree->GetCellNum()`
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L854) **init_declarator** `* pSummonNode = pLandNode->m_SummonList.m_pHead`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L855) **assignment_expression** `pSummonNode = pSummonNode->pNext`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L855) **for_statement** `for ( ; pSummonNode; pSummonNode = pSummonNode->pNext )`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L857) **init_declarator** `pSummon = pSummonNode->Data`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L859) **binary_expression** `pSummon->m_dwGUID>=m_pGLGaeaServer->GetMaxClient()`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L859) **call_expression** `m_pGLGaeaServer->GetMaxClient()`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L859) **continue_statement** `continue;`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L859) **if_statement** `if ( pSummon->m_dwGUID>=m_pGLGaeaServer->GetMaxClient() )`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L863) **assignment_expression** `nmg.Data = pSummon->ReqNetMsg_Drop ()`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L863) **call_expression** `pSummon->ReqNetMsg_Drop ()`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L864) **call_expression** `m_pGLGaeaServer->SENDTOCLIENT ( m_dwClientID, ( NET_MSG_GENERIC* )&nmg )`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L864) **cast_expression** `( NET_MSG_GENERIC* )&nmg`
- [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L866) **call_expression** `m_pGLGaeaServer->NEW_FIELDCROW()`
- [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L866) **init_declarator** `pFIELDCROW = m_pGLGaeaServer->NEW_FIELDCROW()`
- [L869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L869) **call_expression** `m_arrayFIELDLIST.ADDTAIL ( pFIELDCROW )`
- [L869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L869) **init_declarator** `* pNODE = m_arrayFIELDLIST.ADDTAIL ( pFIELDCROW )`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L872) **assignment_expression** `pFIELDCROW->emCROW = CROW_SUMMON`
- [L873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L873) **assignment_expression** `pFIELDCROW->dwID = pSummon->m_dwGUID`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L874) **assignment_expression** `pFIELDCROW->dwFRAME = m_dwViewFrame`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L875) **assignment_expression** `pFIELDCROW->pNODE = pNODE`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L878) **call_expression** `SETFIELDSUMMON(pFIELDCROW)`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L881) **init_declarator** `* pPetNode = pLandNode->m_PETList.m_pHead`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L882) **assignment_expression** `pPetNode = pPetNode->pNext`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L882) **for_statement** `for ( ; pPetNode; pPetNode = pPetNode->pNext )`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L884) **init_declarator** `pPet = pPetNode->Data`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L886) **binary_expression** `pPet->m_dwGUID>=m_pGLGaeaServer->GetMaxClient()`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L886) **call_expression** `m_pGLGaeaServer->GetMaxClient()`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L886) **continue_statement** `continue;`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L886) **if_statement** `if ( pPet->m_dwGUID>=m_pGLGaeaServer->GetMaxClient() )`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L889) **call_expression** `pPet->ReqNetMsg_Drop ()`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharEx.cpp#L889) **init_declarator** `* nmg = pPet->ReqNetMsg_Drop ()`
