# RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp

Source: [RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp)

- Encoding: `cp949`; lines: 164
- Parsed function definitions: 9; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L1) `StdAfx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L2) `algorithm` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L4) `GLSchoolFreePK.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLSchoolFreePK.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L7) `GLOGIC.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLogic.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L9) `GLPeriod.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLPeriod.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLPeriod.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L10) `GLogicData.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLogicData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L11) `GLAgentServer.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLAgentServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServer.h)

## Types, fields, declarations, enumerators and macros
- [L14–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L14-L15) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L13) `#ifdef _DEBUG`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L14) `#define new DEBUG_NEW`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L15) `#endif`

## Function list
- [L17–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L17-L21) `GLSchoolFreePK& GLSchoolFreePK::GetInstance ()` → [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9)
- [L23–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L23-L28) `GLSchoolFreePK::GLSchoolFreePK () : m_bON(false), m_dwLAST_DAY(0), m_fTIMER(0)` → [`GLSchoolFreePK`](../../../symbols/61.md#sym-6151333047f1cc8b98f3ef4d9e2d94d0e7889af8)
- [L30–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L30-L32) `GLSchoolFreePK::~GLSchoolFreePK()` → [`~GLSchoolFreePK`](../../../symbols/84.md#sym-843d726579e396427ba683eae0b1d5e5df83cdf6)
- [L34–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L34-L39) `bool GLSchoolFreePK::IsON ()` → [`IsON`](../../../symbols/ba.md#sym-ba00435b1d15af11869e67ee3f259249a0162eb4)
- [L41–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L41-L63) `bool GLSchoolFreePK::DoProgress ( float fElaps )` → [`DoProgress`](../../../symbols/a3.md#sym-a3e0f2f359f0bf510b520bd253dd1c213d41b600)
- [L65–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L65-L83) `bool GLSchoolFreePK::DoBegin ()` → [`DoBegin`](../../../symbols/22.md#sym-22107de38c93c0bdf85e47e45ac63c42ab736e59)
- [L85–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L85-L103) `bool GLSchoolFreePK::DoEnd ()` → [`DoEnd`](../../../symbols/7e.md#sym-7ea2729abe0e3f03b4e653b7fd1a3c22b4a69deb)
- [L105–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L105-L149) `bool GLSchoolFreePK::CheckBegin ()` → [`CheckBegin`](../../../symbols/2b.md#sym-2b703eb0ab6756011a9d7445214320e10edb010e)
- [L151–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L151-L163) `void GLSchoolFreePK::FrameMove ( float fElaps )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)

### GLSchoolFreePK::GetInstance — [L17–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L17-L21)

`GLSchoolFreePK& GLSchoolFreePK::GetInstance ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L20) **return_statement** `return cInstance;`

### GLSchoolFreePK::GLSchoolFreePK — [L23–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L23-L28)

`GLSchoolFreePK::GLSchoolFreePK () : m_bON(false), m_dwLAST_DAY(0), m_fTIMER(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GLSchoolFreePK::~GLSchoolFreePK — [L30–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L30-L32)

`GLSchoolFreePK::~GLSchoolFreePK()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GLSchoolFreePK::IsON — [L34–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L34-L39)

`bool GLSchoolFreePK::IsON ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L36) **if_statement** `if ( GLCONST_CHAR::bSCHOOL_FREE_PK_ALWAYS )`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L36) **return_statement** `return true;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L38) **return_statement** `return m_bON;`

### GLSchoolFreePK::DoProgress — [L41–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L41-L63)

`bool GLSchoolFreePK::DoProgress ( float fElaps )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L43) **assignment_expression** `m_fTIMER += fElaps`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L45) **if_statement** `if ( !GLCONST_CHAR::bSCHOOL_FREE_PK_TIME_REAL )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L45) **unary_expression** `!GLCONST_CHAR::bSCHOOL_FREE_PK_TIME_REAL`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L47) **binary_expression** `GLCONST_CHAR::dwSCHOOL_FREE_PK_TIME_TERM*3600.0f`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L47) **binary_expression** `GLCONST_CHAR::dwSCHOOL_FREE_PK_TIME_TERM*3600.0f/GLPeriod::REALTIME_TO_VBR`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L47) **binary_expression** `m_fTIMER > GLCONST_CHAR::dwSCHOOL_FREE_PK_TIME_TERM*3600.0f/GLPeriod::REALTIME_TO_VBR`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L47) **if_statement** `if ( m_fTIMER > GLCONST_CHAR::dwSCHOOL_FREE_PK_TIME_TERM*3600.0f/GLPeriod::REALTIME_TO_VBR )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L49) **call_expression** `DoEnd ()`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L50) **return_statement** `return true;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L55) **binary_expression** `GLCONST_CHAR::dwSCHOOL_FREE_PK_TIME_TERM*3600.0f`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L55) **binary_expression** `m_fTIMER > GLCONST_CHAR::dwSCHOOL_FREE_PK_TIME_TERM*3600.0f`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L55) **if_statement** `if ( m_fTIMER > GLCONST_CHAR::dwSCHOOL_FREE_PK_TIME_TERM*3600.0f )`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L57) **call_expression** `DoEnd ()`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L58) **return_statement** `return true;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L62) **return_statement** `return false;`

### GLSchoolFreePK::DoBegin — [L65–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L65-L83)

`bool GLSchoolFreePK::DoBegin ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L67) **assignment_expression** `m_bON = true`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L68) **assignment_expression** `m_fTIMER = 0`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L79) **assignment_expression** `NetMsgFld.bSCHOOL_FREEPK = m_bON`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L80) **call_expression** `GLAgentServer::GetInstance()`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L80) **call_expression** `GLAgentServer::GetInstance().SENDTOALLCHANNEL ( &NetMsgFld )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L82) **return_statement** `return true;`

### GLSchoolFreePK::DoEnd — [L85–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L85-L103)

`bool GLSchoolFreePK::DoEnd ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L87) **assignment_expression** `m_bON = false`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L88) **assignment_expression** `m_fTIMER = 0`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L99) **assignment_expression** `NetMsgFld.bSCHOOL_FREEPK = m_bON`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L100) **call_expression** `GLAgentServer::GetInstance()`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L100) **call_expression** `GLAgentServer::GetInstance().SENDTOALLCHANNEL ( &NetMsgFld )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L102) **return_statement** `return true;`

### GLSchoolFreePK::CheckBegin — [L105–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L105-L149)

`bool GLSchoolFreePK::CheckBegin ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L107) **if_statement** `if ( !GLCONST_CHAR::bSCHOOL_FREE_PK )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L107) **return_statement** `return true;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L107) **unary_expression** `!GLCONST_CHAR::bSCHOOL_FREE_PK`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L109) **if_statement** `if ( !GLCONST_CHAR::bSCHOOL_FREE_PK_TIME_REAL )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L109) **unary_expression** `!GLCONST_CHAR::bSCHOOL_FREE_PK_TIME_REAL`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L111) **call_expression** `GLPeriod::GetInstance()`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L111) **call_expression** `GLPeriod::GetInstance().GetYearToday()`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L111) **init_declarator** `dwYearToday = GLPeriod::GetInstance().GetYearToday()`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L112) **call_expression** `GLPeriod::GetInstance()`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L112) **call_expression** `GLPeriod::GetInstance().GetHour()`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L112) **init_declarator** `dwHour = GLPeriod::GetInstance().GetHour()`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L115) **binary_expression** `m_dwLAST_DAY!=dwYearToday`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L115) **if_statement** `if ( m_dwLAST_DAY!=dwYearToday )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L118) **binary_expression** `GLCONST_CHAR::dwSCHOOL_FREE_PK_TIME_START == dwHour`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L118) **if_statement** `if ( GLCONST_CHAR::dwSCHOOL_FREE_PK_TIME_START == dwHour )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L120) **assignment_expression** `m_dwLAST_DAY = dwYearToday`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L123) **call_expression** `DoBegin ()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L129) **call_expression** `CTime::GetCurrentTime()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L129) **init_declarator** `cTIME = CTime::GetCurrentTime()`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L131) **call_expression** `cTIME.GetDay()`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L131) **cast_expression** `(DWORD) cTIME.GetDay()`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L131) **init_declarator** `dwYearToday = (DWORD) cTIME.GetDay()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L132) **call_expression** `cTIME.GetHour()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L132) **cast_expression** `(DWORD) cTIME.GetHour()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L132) **init_declarator** `dwHour = (DWORD) cTIME.GetHour()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L135) **binary_expression** `m_dwLAST_DAY!=dwYearToday`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L135) **if_statement** `if ( m_dwLAST_DAY!=dwYearToday )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L138) **binary_expression** `GLCONST_CHAR::dwSCHOOL_FREE_PK_TIME_START == dwHour`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L138) **if_statement** `if ( GLCONST_CHAR::dwSCHOOL_FREE_PK_TIME_START == dwHour )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L140) **assignment_expression** `m_dwLAST_DAY = dwYearToday`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L143) **call_expression** `DoBegin ()`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L148) **return_statement** `return true;`

### GLSchoolFreePK::FrameMove — [L151–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L151-L163)

`void GLSchoolFreePK::FrameMove ( float fElaps )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L153) **if_statement** `if ( m_bON )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L156) **call_expression** `DoProgress ( fElaps )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L161) **call_expression** `CheckBegin ()`

## Call-name cross-reference candidates
- [`CheckBegin`](../../../symbols/2b.md#sym-2b703eb0ab6756011a9d7445214320e10edb010e): [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L161)
- [`DoBegin`](../../../symbols/22.md#sym-22107de38c93c0bdf85e47e45ac63c42ab736e59): [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L123), [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L143)
- [`DoEnd`](../../../symbols/7e.md#sym-7ea2729abe0e3f03b4e653b7fd1a3c22b4a69deb): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L49), [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L57)
- [`DoProgress`](../../../symbols/a3.md#sym-a3e0f2f359f0bf510b520bd253dd1c213d41b600): [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L156)
- [`GetCurrentTime`](../../../symbols/16.md#sym-16b39430f26563609bf8c1638441c269b636340d): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L129)
- [`GetDay`](../../../symbols/5d.md#sym-5d31621c5fbd4db9066caabd502e7f486ee3e5b1): [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L131)
- [`GetHour`](../../../symbols/3b.md#sym-3b156f58cad62688611629fcdf71abc53cfef5f1): [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L112), [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L132)
- [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L80), [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L100), [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L111), [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L112)
- [`GetYearToday`](../../../symbols/83.md#sym-83930efb2542d2e93a24b9d17c8130cc01b845b2): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L111)
- [`SENDTOALLCHANNEL`](../../../symbols/d4.md#sym-d4551271231b9bc723321b724150f6d9e6338962): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L80), [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L100)

## Lexical fallback (review macro or parser coverage)
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L53) `else`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L127) `else`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSchoolFreePK.cpp#L158) `else`
