# RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp

Source: [RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp)

- Encoding: `cp949`; lines: 463
- Parsed function definitions: 16; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L2) `./GLItemLMT.h` — relative-casefold: [RanSource/Lib_Client/G-Logic/GLITEMLMT.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L3) `./GLGaeaServer.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLGaeaServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L4) `./GLChar.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLChar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L5) `../DbActionLogic.h` — relative-exact: [RanSource/Lib_Client/DbActionLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L6) `../../Lib_Engine/G-Logic/GLogic.h` — relative-exact: [RanSource/Lib_Engine/G-Logic/GLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLogic.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L8) `../../Lib_Engine/Common/StringFile.h` — relative-exact: [RanSource/Lib_Engine/Common/StringFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringFile.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L9) `../../Lib_Engine/Common/GLTexFile.h` — relative-casefold: [RanSource/Lib_Engine/Common/gltexfile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/gltexfile.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L10) `../../Lib_Engine/Common/StringUTILs.h` — relative-casefold: [RanSource/Lib_Engine/Common/StringUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.h)

## Types, fields, declarations, enumerators and macros
- [L13–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L13-L14) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L12) `#ifdef _DEBUG`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L13) `#define new DEBUG_NEW`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L14) `#endif`

## Function list
- [L16–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L16-L20) `GLITEMLMT& GLITEMLMT::GetInstance()` → [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9)
- [L22–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L22-L30) `GLITEMLMT::GLITEMLMT(void) : m_nSGNum(0), m_nSvrNum(0), m_dwFieldID(0), m_pDBMan(NULL), m_pMsgServer(NULL)` → [`GLITEMLMT`](../../../symbols/e9.md#sym-e9962cfab0f4bf03a390f11f08b071b675adced5)
- [L32–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L32-L34) `GLITEMLMT::~GLITEMLMT(void)` → [`~GLITEMLMT`](../../../symbols/b9.md#sym-b9c448bd4bf1b7f1cf65d725a53e5749a93ceffd)
- [L36–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L36-L87) `void GLITEMLMT::ReadMaxKey ()` → [`ReadMaxKey`](../../../symbols/af.md#sym-afe223b8a58e281f819f2dd394a38cc1984252dd)
- [L89–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L89-L114) `void GLITEMLMT::SetItemGenNum ( const SNATIVEID &sNID, EMITEMGEN emTYPE, LONGLONG lnMax )` → [`SetItemGenNum`](../../../symbols/a5.md#sym-a51ad37bec458979a49d0173e0d8ff1d0982fc07)
- [L116–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L116-L141) `LONGLONG GLITEMLMT::GetItemGenNum ( const SNATIVEID &sNID, EMITEMGEN emTYPE )` → [`GetItemGenNum`](../../../symbols/58.md#sym-586d7260e42ce54160a68bc238a7a3482340a424)
- [L145–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L145-L156) `bool GLITEMLMT::DoCheckItemGen ( const SNATIVEID &sNID, EMITEMGEN emTYPE /*=EMGEN_DEFAULT*/ )` → [`DoCheckItemGen`](../../../symbols/fb.md#sym-fb85c38e4c683ea7041720b81792d0b102746584)
- [L158–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L158-L220) `LONGLONG GLITEMLMT::RegItemGen ( const SNATIVEID &sNID, EMITEMGEN emTYPE /*=EMGEN_DEFAULT*/ )` → [`RegItemGen`](../../../symbols/7e.md#sym-7e950dbbc763ecb714135e21f5283929884fb229)
- [L222–258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L222-L258) `inline bool IsLOG_PILE_ITEM ( EMITEM_TYPE emTYPE )` → [`IsLOG_PILE_ITEM`](../../../symbols/44.md#sym-44ea5f97bdc94f5887b04c9ddd5b53d963be2c16)
- [L260–315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L260-L315) `void GLITEMLMT::ReqItemRoute ( const SITEMCUSTOM &sITEM, EMIDTYPE emFROME, DWORD dwFROMID, EMIDTYPE emTO, DWORD dwTOID, EMITEM_ROUTE emROUTE, int nNum )` → [`ReqItemRoute`](../../../symbols/be.md#sym-be2983ac99a25f6ae5112658965bc4da0b9884e9)
- [L317–344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L317-L344) `void GLITEMLMT::ReqMoneyExc( EMIDTYPE emFROM, DWORD dwFrom, EMIDTYPE emTO, DWORD dwTo, LONGLONG lnPrice, DWORD nFlag )` → [`ReqMoneyExc`](../../../symbols/a6.md#sym-a6782903fec229419ddabd0b28e138b33ddeb980)
- [L346–379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L346-L379) `void GLITEMLMT::ReqItemConversion ( const SITEMCUSTOM &sITEM, EMIDTYPE emFROM, DWORD dwFrom )` → [`ReqItemConversion`](../../../symbols/58.md#sym-585eab6fd4c1960a0fb3e04bad2f2d634992cf3d)
- [L381–400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L381-L400) `void GLITEMLMT::ReqAction ( DWORD dwCI, EMLOGACTION emACT, EMIDTYPE emTAR, DWORD dwTAR, __int64 nEXP, int nBRIGHT, int nLIFE, int nMONEY )` → [`ReqAction`](../../../symbols/32.md#sym-3230b92e5bb3d3742584c55e7c0ba5c524516aca)
- [L402–429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L402-L429) `void GLITEMLMT::ReqRandomItem ( const SITEMCUSTOM &sITEM )` → [`ReqRandomItem`](../../../symbols/f4.md#sym-f4bbb4ea6838d97c418c6a6c60716ce77e6283b8)
- [L431–446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L431-L446) `void GLITEMLMT::ReqPetAction( int nPetNum, SNATIVEID nItemID, EMPET_ACTION emAction, int nPetFull )` → [`ReqPetAction`](../../../symbols/c4.md#sym-c4d4f6651ade375c8c41fbc8d01e6fdb15514d5c)
- [L448–463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L448-L463) `void GLITEMLMT::ReqVehicleAction( int nVehicleNum, SNATIVEID nItemID, EMVEHICLE_ACTION emAction, int nVehicleFull)` → [`ReqVehicleAction`](../../../symbols/17.md#sym-17b4e7858a3b62655488eab01a44d7de6c37aead)

### GLITEMLMT::GetInstance — [L16–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L16-L20)

`GLITEMLMT& GLITEMLMT::GetInstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L19) **return_statement** `return Instance;`

### GLITEMLMT::GLITEMLMT — [L22–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L22-L30)

`GLITEMLMT::GLITEMLMT(void) : m_nSGNum(0), m_nSvrNum(0), m_dwFieldID(0), m_pDBMan(NULL), m_pMsgServer(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GLITEMLMT::~GLITEMLMT — [L32–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L32-L34)

`GLITEMLMT::~GLITEMLMT(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GLITEMLMT::ReadMaxKey — [L36–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L36-L87)

`void GLITEMLMT::ReadMaxKey ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L38) **if_statement** `if ( m_pMsgServer )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L40) **assignment_expression** `m_nSGNum = m_pMsgServer->GetServerGroup()`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L40) **call_expression** `m_pMsgServer->GetServerGroup()`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L41) **assignment_expression** `m_nSvrNum = m_pMsgServer->GetServerNum()`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L41) **call_expression** `m_pMsgServer->GetServerNum()`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L44) **if_statement** `if ( !m_pDBMan )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L44) **return_statement** `return;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L44) **unary_expression** `!m_pDBMan`
- [L46–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L46-L59) **init_declarator** `nTYPE[] = { EMGEN_DEFAULT, EMGEN_INIT, EMGEN_SHOP, EMGEN_NPC, EMGEN_QUEST, EMGEN_MOB, EMGEN_GMEDIT, EMGEN_OLD, EMGEN_BILLING, EMGEN_GATHERING, EMGEN_SYSTEM }`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L60) **binary_expression** `sizeof(nTYPE)/sizeof(int)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L60) **init_declarator** `nNUM = sizeof(nTYPE)/sizeof(int)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L60) **sizeof_expression** `sizeof(int)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L60) **sizeof_expression** `sizeof(nTYPE)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L63) **call_expression** `m_pDBMan->GetItemMaxNum ( m_nSGNum, m_nSvrNum, m_dwFieldID, vecMAX )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L64) **call_expression** `vecMAX.size()`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L64) **cast_expression** `(DWORD) vecMAX.size()`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L64) **init_declarator** `dwSIZE = (DWORD) vecMAX.size()`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L65) **binary_expression** `i<dwSIZE`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L65) **for_statement** `for ( DWORD i=0; i<dwSIZE; ++i )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L65) **init_declarator** `i=0`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L65) **update_expression** `++i`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L67) **init_declarator** `&sMAX = vecMAX[i]`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L68) **call_expression** `SNATIVEID(sMAX.wItemMain,sMAX.wItemSub)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L68) **call_expression** `SetItemGenNum ( SNATIVEID(sMAX.wItemMain,sMAX.wItemSub), (EMITEMGEN)sMAX.nMakeType, sMAX.llMaxNum )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L68) **cast_expression** `(EMITEMGEN)sMAX.nMakeType`

### GLITEMLMT::SetItemGenNum — [L89–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L89-L114)

`void GLITEMLMT::SetItemGenNum ( const SNATIVEID &sNID, EMITEMGEN emTYPE, LONGLONG lnMax )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L92) **call_expression** `m_mapGENITEM.find ( sNID.dwID )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L92) **init_declarator** `iter = m_mapGENITEM.find ( sNID.dwID )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L93) **binary_expression** `iter!=m_mapGENITEM.end()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L93) **call_expression** `m_mapGENITEM.end()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L93) **if_statement** `if ( iter!=m_mapGENITEM.end() )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L95) **assignment_expression** `sLMT = (*iter).second`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L98) **switch_statement** `switch ( emTYPE )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L100) **assignment_expression** `sLMT.lnDEFAULT = lnMax`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L100) **case_statement** `case EMGEN_DEFAULT`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L101) **assignment_expression** `sLMT.lnINIT = lnMax`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L101) **case_statement** `case EMGEN_INIT`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L102) **assignment_expression** `sLMT.lnSHOP = lnMax`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L102) **case_statement** `case EMGEN_SHOP`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L103) **assignment_expression** `sLMT.lnNPC = lnMax`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L103) **case_statement** `case EMGEN_NPC`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L104) **assignment_expression** `sLMT.lnQUEST = lnMax`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L104) **case_statement** `case EMGEN_QUEST`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L105) **assignment_expression** `sLMT.lnMOB = lnMax`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L105) **case_statement** `case EMGEN_MOB`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L106) **assignment_expression** `sLMT.lnGM = lnMax`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L106) **case_statement** `case EMGEN_GMEDIT`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L107) **assignment_expression** `sLMT.lnOLD = lnMax`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L107) **case_statement** `case EMGEN_OLD`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L108) **assignment_expression** `sLMT.lnBILLING = lnMax`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L108) **case_statement** `case EMGEN_BILLING`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L109) **assignment_expression** `sLMT.lnGather = lnMax`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L109) **case_statement** `case EMGEN_GATHERING`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L110) **assignment_expression** `sLMT.lnSystem = lnMax`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L110) **case_statement** `case EMGEN_SYSTEM`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L113) **assignment_expression** `m_mapGENITEM[sNID.dwID] = sLMT`

### GLITEMLMT::GetItemGenNum — [L116–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L116-L141)

`LONGLONG GLITEMLMT::GetItemGenNum ( const SNATIVEID &sNID, EMITEMGEN emTYPE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L118) **call_expression** `m_mapGENITEM.find ( sNID.dwID )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L118) **init_declarator** `iter = m_mapGENITEM.find ( sNID.dwID )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L119) **binary_expression** `iter!=m_mapGENITEM.end()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L119) **call_expression** `m_mapGENITEM.end()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L119) **if_statement** `if ( iter!=m_mapGENITEM.end() )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L121) **init_declarator** `&sLMT = (*iter).second`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L123) **switch_statement** `switch ( emTYPE )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L125) **case_statement** `case EMGEN_DEFAULT`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L125) **return_statement** `return sLMT.lnDEFAULT;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L126) **case_statement** `case EMGEN_INIT`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L126) **return_statement** `return sLMT.lnINIT;`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L127) **case_statement** `case EMGEN_SHOP`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L127) **return_statement** `return sLMT.lnSHOP;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L128) **case_statement** `case EMGEN_NPC`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L128) **return_statement** `return sLMT.lnNPC;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L129) **case_statement** `case EMGEN_QUEST`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L129) **return_statement** `return sLMT.lnQUEST;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L130) **case_statement** `case EMGEN_MOB`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L130) **return_statement** `return sLMT.lnMOB;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L131) **case_statement** `case EMGEN_GMEDIT`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L131) **return_statement** `return sLMT.lnGM;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L132) **case_statement** `case EMGEN_OLD`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L132) **return_statement** `return sLMT.lnOLD;`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L133) **case_statement** `case EMGEN_BILLING`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L133) **return_statement** `return sLMT.lnBILLING;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L134) **call_expression** `sLMT.GETTOTAL()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L134) **case_statement** `case EMGEN_ALL`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L134) **return_statement** `return sLMT.GETTOTAL();`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L135) **case_statement** `case EMGEN_GATHERING`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L135) **return_statement** `return sLMT.lnGather;`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L136) **case_statement** `case EMGEN_SYSTEM`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L136) **return_statement** `return sLMT.lnSystem;`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L140) **return_statement** `return 0;`

### GLITEMLMT::DoCheckItemGen — [L145–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L145-L156)

`bool GLITEMLMT::DoCheckItemGen ( const SNATIVEID &sNID, EMITEMGEN emTYPE /*=EMGEN_DEFAULT*/ )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L147) **call_expression** `GLItemMan::GetInstance()`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L147) **call_expression** `GLItemMan::GetInstance().GetItem ( sNID )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L147) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem ( sNID )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L148) **if_statement** `if ( !pITEM )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L148) **return_statement** `return false;`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L148) **unary_expression** `!pITEM`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L151) **call_expression** `pITEM->sBasicOp.IsEVENT()`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L151) **if_statement** `if ( !pITEM->sBasicOp.IsEVENT() )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L151) **return_statement** `return true;`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L151) **unary_expression** `!pITEM->sBasicOp.IsEVENT()`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L153) **call_expression** `GetItemGenNum ( sNID, emTYPE )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L153) **init_declarator** `lnNum = GetItemGenNum ( sNID, emTYPE )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L155) **binary_expression** `lnNum < pITEM->sGenerateOp.dwLimitTimeGen`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L155) **return_statement** `return ( lnNum < pITEM->sGenerateOp.dwLimitTimeGen );`

### GLITEMLMT::RegItemGen — [L158–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L158-L220)

`LONGLONG GLITEMLMT::RegItemGen ( const SNATIVEID &sNID, EMITEMGEN emTYPE /*=EMGEN_DEFAULT*/ )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L160) **call_expression** `GLItemMan::GetInstance()`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L160) **call_expression** `GLItemMan::GetInstance().GetItem ( sNID )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L160) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem ( sNID )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L161) **if_statement** `if ( !pITEM )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L161) **return_statement** `return 0;`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L161) **unary_expression** `!pITEM`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L164) **call_expression** `m_mapGENITEM.find ( sNID.dwID )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L164) **init_declarator** `iter = m_mapGENITEM.find ( sNID.dwID )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L165) **binary_expression** `iter!=m_mapGENITEM.end()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L165) **call_expression** `m_mapGENITEM.end()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L165) **if_statement** `if ( iter!=m_mapGENITEM.end() )`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L167) **assignment_expression** `sLMT = (*iter).second`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L170) **init_declarator** `lnCOUNT(0)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L171) **switch_statement** `switch ( emTYPE )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L173) **case_statement** `case EMGEN_DEFAULT`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L174) **assignment_expression** `lnCOUNT = ++sLMT.lnDEFAULT`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L174) **update_expression** `++sLMT.lnDEFAULT`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L175) **break_statement** `break;`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L177) **case_statement** `case EMGEN_INIT`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L178) **assignment_expression** `lnCOUNT = ++sLMT.lnINIT`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L178) **update_expression** `++sLMT.lnINIT`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L179) **break_statement** `break;`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L181) **case_statement** `case EMGEN_SHOP`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L182) **assignment_expression** `lnCOUNT = ++sLMT.lnSHOP`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L182) **update_expression** `++sLMT.lnSHOP`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L183) **break_statement** `break;`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L185) **case_statement** `case EMGEN_NPC`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L186) **assignment_expression** `lnCOUNT = ++sLMT.lnNPC`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L186) **update_expression** `++sLMT.lnNPC`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L187) **break_statement** `break;`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L189) **case_statement** `case EMGEN_QUEST`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L190) **assignment_expression** `lnCOUNT = ++sLMT.lnQUEST`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L190) **update_expression** `++sLMT.lnQUEST`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L191) **break_statement** `break;`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L193) **case_statement** `case EMGEN_MOB`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L194) **assignment_expression** `lnCOUNT = ++sLMT.lnMOB`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L194) **update_expression** `++sLMT.lnMOB`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L195) **break_statement** `break;`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L197) **case_statement** `case EMGEN_GMEDIT`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L198) **assignment_expression** `lnCOUNT = ++sLMT.lnGM`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L198) **update_expression** `++sLMT.lnGM`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L199) **break_statement** `break;`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L201) **case_statement** `case EMGEN_OLD`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L202) **assignment_expression** `lnCOUNT = ++sLMT.lnOLD`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L202) **update_expression** `++sLMT.lnOLD`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L203) **break_statement** `break;`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L205) **case_statement** `case EMGEN_BILLING`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L206) **assignment_expression** `lnCOUNT = ++sLMT.lnBILLING`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L206) **update_expression** `++sLMT.lnBILLING`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L207) **break_statement** `break;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L209) **case_statement** `case EMGEN_GATHERING`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L210) **assignment_expression** `lnCOUNT = ++sLMT.lnGather`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L210) **update_expression** `++sLMT.lnGather`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L211) **break_statement** `break;`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L212) **case_statement** `case EMGEN_SYSTEM`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L213) **assignment_expression** `lnCOUNT = ++sLMT.lnSystem`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L213) **update_expression** `++sLMT.lnSystem`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L214) **break_statement** `break;`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L217) **assignment_expression** `m_mapGENITEM[sNID.dwID] = sLMT`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L219) **return_statement** `return lnCOUNT;`

### IsLOG_PILE_ITEM — [L222–258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L222-L258)

`inline bool IsLOG_PILE_ITEM ( EMITEM_TYPE emTYPE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L224) **switch_statement** `switch ( emTYPE )`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L226) **case_statement** `case ITEM_TICKET`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L227) **case_statement** `case ITEM_RECALL`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L228) **case_statement** `case ITEM_KEY`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L229) **case_statement** `case ITEM_LOUDSPEAKER`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L230) **case_statement** `case ITEM_FIRECRACKER`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L231) **case_statement** `case ITEM_DISJUNCTION`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L232) **case_statement** `case ITEM_GRINDING`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L234) **case_statement** `case ITEM_CHARACTER_CARD`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L235) **case_statement** `case ITEM_INVEN_CARD`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L236) **case_statement** `case ITEM_STORAGE_CARD`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L237) **case_statement** `case ITEM_STORAGE_CONNECT`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L238) **case_statement** `case ITEM_PREMIUMSET`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L239) **case_statement** `case ITEM_PRIVATEMARKET`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L240) **case_statement** `case ITEM_HAIR`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L241) **case_statement** `case ITEM_FACE`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L242) **case_statement** `case ITEM_CD`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L243) **case_statement** `case ITEM_2FRIEND`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L244) **case_statement** `case ITEM_CLUBCALL`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L245) **case_statement** `case ITEM_HAIRSHOP`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L246) **case_statement** `case ITEM_REVIVE`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L247) **case_statement** `case ITEM_ANTI_DISAPPEAR`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L248) **case_statement** `case ITEM_REMODEL`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L249) **case_statement** `case ITEM_GARBAGE_CARD`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L250) **case_statement** `case ITEM_TELEPORT_CARD`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L251) **return_statement** `return true;`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L253) **case_statement** `default`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L254) **return_statement** `return false;`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L257) **return_statement** `return false;`

### GLITEMLMT::ReqItemRoute — [L260–315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L260-L315)

`void GLITEMLMT::ReqItemRoute ( const SITEMCUSTOM &sITEM, EMIDTYPE emFROME, DWORD dwFROMID, EMIDTYPE emTO, DWORD dwTOID, EMITEM_ROUTE emROUTE, int nNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L263) **binary_expression** `sITEM.cGenType == EMGEN_INIT`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L263) **if_statement** `if ( sITEM.cGenType == EMGEN_INIT )`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L263) **return_statement** `return;`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L266) **call_expression** `GLItemMan::GetInstance()`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L266) **call_expression** `GLItemMan::GetInstance().GetItem ( sITEM.sNativeID )`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L266) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem ( sITEM.sNativeID )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L267) **if_statement** `if ( !pITEM )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L267) **return_statement** `return;`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L267) **unary_expression** `!pITEM`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L269) **init_declarator** `lnGenNum = sITEM.lnGenNum`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L271) **call_expression** `IsLOG_PILE_ITEM(pITEM->sBasicOp.emItemType)`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L271) **if_statement** `if ( !IsLOG_PILE_ITEM(pITEM->sBasicOp.emItemType) )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L271) **unary_expression** `!IsLOG_PILE_ITEM(pITEM->sBasicOp.emItemType)`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L274) **call_expression** `pITEM->ISPILE()`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L274) **if_statement** `if ( pITEM->ISPILE() )`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L274) **return_statement** `return;`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L276) **assignment_expression** `lnGenNum = sITEM.lnGenNum`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L279) **if_statement** `if ( m_pDBMan )`
- [L282–310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L282-L310) **init_declarator** `sEXCHANGE ( sITEM.sNativeID.wMainID, sITEM.sNativeID.wSubID, m_nSGNum, sITEM.cChnID, sITEM.cFieldID, sITEM.cGenType, lnGenNum, emFROME, dwFROMID, emTO, dwTOID, emROUTE, nNum, sITEM.nidDISGUISE.wMainID, sITEM.nidDISGUISE.wSubID, sITEM.grade_damage(), sITEM.grade_defense(), sITEM.grade_elec(), sITEM.grade_fire(), sITEM.grade_ice(), sITEM.grade_poison(), sITEM.grade_spirit() )`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L302) **call_expression** `sITEM.grade_damage()`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L303) **call_expression** `sITEM.grade_defense()`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L305) **call_expression** `sITEM.grade_elec()`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L306) **call_expression** `sITEM.grade_fire()`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L307) **call_expression** `sITEM.grade_ice()`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L308) **call_expression** `sITEM.grade_poison()`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L309) **call_expression** `sITEM.grade_spirit()`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L312) **init_declarator** `*pDbAction = new CLogItemExchange ( sEXCHANGE )`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L312) **new_expression** `new CLogItemExchange ( sEXCHANGE )`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L313) **call_expression** `m_pDBMan->AddLogJob ( pDbAction )`

### GLITEMLMT::ReqMoneyExc — [L317–344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L317-L344)

`void GLITEMLMT::ReqMoneyExc( EMIDTYPE emFROM, DWORD dwFrom, EMIDTYPE emTO, DWORD dwTo, LONGLONG lnPrice, DWORD nFlag )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L325) **if_statement** `if ( m_pDBMan )`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L328) **assignment_expression** `sLOG.m_nSGNum = m_nSGNum`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L329) **assignment_expression** `sLOG.m_nSvrNum = m_nSvrNum`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L330) **assignment_expression** `sLOG.m_nFldNum = m_dwFieldID`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L332) **assignment_expression** `sLOG.m_nFromType = emFROM`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L333) **assignment_expression** `sLOG.m_nItemFrom = dwFrom`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L335) **assignment_expression** `sLOG.m_nToType = emTO`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L336) **assignment_expression** `sLOG.m_nItemTo = dwTo`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L338) **assignment_expression** `sLOG.m_lnPrice = lnPrice`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L339) **assignment_expression** `sLOG.m_nExchangeFlag = nFlag`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L341) **init_declarator** `*pDbAction = new CLogMoneyExchange( sLOG )`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L341) **new_expression** `new CLogMoneyExchange( sLOG )`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L342) **call_expression** `m_pDBMan->AddLogJob( pDbAction )`

### GLITEMLMT::ReqItemConversion — [L346–379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L346-L379)

`void GLITEMLMT::ReqItemConversion ( const SITEMCUSTOM &sITEM, EMIDTYPE emFROM, DWORD dwFrom )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L348) **if_statement** `if ( m_pDBMan )`
- [L350–374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L350-L374) **init_declarator** `sLOG ( sITEM.sNativeID.wMainID, sITEM.sNativeID.wSubID, m_nSGNum, sITEM.cChnID, sITEM.cFieldID, sITEM.cGenType, sITEM.lnGenNum, emFROM, dwFrom, sITEM.nidDISGUISE.wMainID, sITEM.nidDISGUISE.wSubID, sITEM.grade_damage(), sITEM.grade_defense(), sITEM.grade_elec(), sITEM.grade_fire(), sITEM.grade_ice(), sITEM.grade_poison(), sITEM.grade_spirit() )`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L366) **call_expression** `sITEM.grade_damage()`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L367) **call_expression** `sITEM.grade_defense()`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L369) **call_expression** `sITEM.grade_elec()`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L370) **call_expression** `sITEM.grade_fire()`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L371) **call_expression** `sITEM.grade_ice()`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L372) **call_expression** `sITEM.grade_poison()`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L373) **call_expression** `sITEM.grade_spirit()`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L376) **init_declarator** `*pDbAction = new CLogItemConversion( sLOG )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L376) **new_expression** `new CLogItemConversion( sLOG )`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L377) **call_expression** `m_pDBMan->AddLogJob( pDbAction )`

### GLITEMLMT::ReqAction — [L381–400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L381-L400)

`void GLITEMLMT::ReqAction ( DWORD dwCI, EMLOGACTION emACT, EMIDTYPE emTAR, DWORD dwTAR, __int64 nEXP, int nBRIGHT, int nLIFE, int nMONEY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L383) **if_statement** `if ( m_pDBMan )`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L386) **assignment_expression** `sACTION.m_nCHARID = dwCI`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L387) **assignment_expression** `sACTION.m_nTYPE = emACT`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L389) **assignment_expression** `sACTION.m_nTARTYPE = emTAR`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L390) **assignment_expression** `sACTION.m_nTARID = dwTAR`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L392) **assignment_expression** `sACTION.m_nEXP = nEXP`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L393) **assignment_expression** `sACTION.m_nBRIGHT_POINT = nBRIGHT`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L394) **assignment_expression** `sACTION.m_nLIFE_POINT = nLIFE`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L395) **assignment_expression** `sACTION.m_nMONEY = nMONEY`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L397) **init_declarator** `*pDbAction = new CLogAction ( sACTION )`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L397) **new_expression** `new CLogAction ( sACTION )`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L398) **call_expression** `m_pDBMan->AddLogJob ( pDbAction )`

### GLITEMLMT::ReqRandomItem — [L402–429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L402-L429)

`void GLITEMLMT::ReqRandomItem ( const SITEMCUSTOM &sITEM )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L404) **if_statement** `if( m_pDBMan )`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L408) **assignment_expression** `sRANDOMOPTION.nNIDMain = sITEM.sNativeID.wMainID`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L409) **assignment_expression** `sRANDOMOPTION.nNIDSub = sITEM.sNativeID.wSubID`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L410) **assignment_expression** `sRANDOMOPTION.nSGNum = m_nSGNum`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L411) **assignment_expression** `sRANDOMOPTION.nSvrNum = sITEM.cChnID`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L412) **assignment_expression** `sRANDOMOPTION.nFldNum = sITEM.cFieldID`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L413) **assignment_expression** `sRANDOMOPTION.nMakeType = sITEM.cGenType`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L414) **assignment_expression** `sRANDOMOPTION.lnMakeNum = sITEM.lnGenNum`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L416) **assignment_expression** `sRANDOMOPTION.cOptTYPE1 = sITEM.cOptTYPE1`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L417) **assignment_expression** `sRANDOMOPTION.cOptTYPE2 = sITEM.cOptTYPE2`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L418) **assignment_expression** `sRANDOMOPTION.cOptTYPE3 = sITEM.cOptTYPE3`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L419) **assignment_expression** `sRANDOMOPTION.cOptTYPE4 = sITEM.cOptTYPE4`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L421) **assignment_expression** `sRANDOMOPTION.nOptVALUE1 = sITEM.nOptVALUE1`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L422) **assignment_expression** `sRANDOMOPTION.nOptVALUE2 = sITEM.nOptVALUE2`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L423) **assignment_expression** `sRANDOMOPTION.nOptVALUE3 = sITEM.nOptVALUE3`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L424) **assignment_expression** `sRANDOMOPTION.nOptVALUE4 = sITEM.nOptVALUE4`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L426) **init_declarator** `*pDbAction = new CLogRandomItem( sRANDOMOPTION )`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L426) **new_expression** `new CLogRandomItem( sRANDOMOPTION )`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L427) **call_expression** `m_pDBMan->AddLogJob ( pDbAction )`

### GLITEMLMT::ReqPetAction — [L431–446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L431-L446)

`void GLITEMLMT::ReqPetAction( int nPetNum, SNATIVEID nItemID, EMPET_ACTION emAction, int nPetFull )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L433) **if_statement** `if( m_pDBMan )`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L437) **assignment_expression** `sPETACTION.nPetNum = nPetNum`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L438) **assignment_expression** `sPETACTION.nItemMID = nItemID.wMainID`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L439) **assignment_expression** `sPETACTION.nItemSID = nItemID.wSubID`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L440) **assignment_expression** `sPETACTION.nActionType = emAction`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L441) **assignment_expression** `sPETACTION.nPetFull = nPetFull`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L443) **init_declarator** `*pDbAction = new CLogPetAction( sPETACTION )`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L443) **new_expression** `new CLogPetAction( sPETACTION )`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L444) **call_expression** `m_pDBMan->AddLogJob ( pDbAction )`

### GLITEMLMT::ReqVehicleAction — [L448–463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L448-L463)

`void GLITEMLMT::ReqVehicleAction( int nVehicleNum, SNATIVEID nItemID, EMVEHICLE_ACTION emAction, int nVehicleFull)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L450) **if_statement** `if( m_pDBMan )`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L454) **assignment_expression** `sVEHICLEACTION.nVehicleNum = nVehicleNum`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L455) **assignment_expression** `sVEHICLEACTION.nItemMID = nItemID.wMainID`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L456) **assignment_expression** `sVEHICLEACTION.nItemSID = nItemID.wSubID`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L457) **assignment_expression** `sVEHICLEACTION.nActionType = emAction`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L458) **assignment_expression** `sVEHICLEACTION.nVehicleFull = nVehicleFull`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L460) **init_declarator** `*pDbAction = new CLogVehicleAction( sVEHICLEACTION )`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L460) **new_expression** `new CLogVehicleAction( sVEHICLEACTION )`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L461) **call_expression** `m_pDBMan->AddLogJob ( pDbAction )`

## Call-name cross-reference candidates
- [`AddLogJob`](../../../symbols/0b.md#sym-0ba0d59ee3a67bb223c6bda3d090fa5d4238476a): [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L313), [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L342), [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L377), [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L398), [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L427), [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L444), [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L461)
- [`GETTOTAL`](../../../symbols/dd.md#sym-dde7f6d15abe638fa8684a8d51760c2d17994cd8): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L134)
- [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L147), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L160), [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L266)
- [`GetItem`](../../../symbols/46.md#sym-4690905761195075f97442f0ff6760ce2a90fe99): [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L147), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L160), [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L266)
- [`GetItemGenNum`](../../../symbols/58.md#sym-586d7260e42ce54160a68bc238a7a3482340a424): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L153)
- [`GetItemMaxNum`](../../../symbols/b4.md#sym-b4db3240dd55603d02e4ca05f833c13983cb581d): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L63)
- [`GetServerGroup`](../../../symbols/75.md#sym-75ff3b603db574e413f2df79c7f63527493d9fe8): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L40)
- [`GetServerNum`](../../../symbols/0b.md#sym-0b710f3b837f4d350bd1f0aab49c3a227205d0e4): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L41)
- [`ISPILE`](../../../symbols/48.md#sym-485876bf54445a657eaccbc4c3b4a149098c37ce): [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L274)
- [`IsEVENT`](../../../symbols/ed.md#sym-ed5845d0de7833ecbf406e137136e667a5c2fd50): [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L151)
- [`IsLOG_PILE_ITEM`](../../../symbols/44.md#sym-44ea5f97bdc94f5887b04c9ddd5b53d963be2c16): [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L271)
- [`SNATIVEID`](../../../symbols/19.md#sym-1992071419831cac80fa22cc914bc36c8585bc12): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L68)
- [`SetItemGenNum`](../../../symbols/a5.md#sym-a51ad37bec458979a49d0173e0d8ff1d0982fc07): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L68)
- [`end`](../../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L93), [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L119), [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L165)
- [`find`](../../../symbols/de.md#sym-ded8dae5786fb0e9e6ffb657401fd861ba2efe11): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L92), [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L118), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L164)
- [`grade_damage`](../../../symbols/11.md#sym-11924424373f2aca8a9b46a387aebfcd86340ea9): [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L302), [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L366)
- [`grade_defense`](../../../symbols/b1.md#sym-b17d77fbb1d9418d6b9f0aafdf6b9e266a121d67): [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L303), [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L367)
- [`grade_elec`](../../../symbols/2c.md#sym-2cefb66ef6ff26aef57e7cd7038c556a3d438e20): [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L305), [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L369)
- [`grade_fire`](../../../symbols/13.md#sym-136a3469a5b1d37e96de57f8bd2cd3c54cfbfbe0): [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L306), [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L370)
- [`grade_ice`](../../../symbols/7f.md#sym-7f09eca1e98c70851bc754684913fa32cc4d0096): [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L307), [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L371)
- [`grade_poison`](../../../symbols/e2.md#sym-e23e489eba192920699be4cd79c712127d46e294): [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L308), [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L372)
- [`grade_spirit`](../../../symbols/ff.md#sym-ff20ecae0405d026e395330da1ae83d1ea2e2bf6): [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L309), [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L373)
- [`size`](../../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.cpp#L64)
