# RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp

Source: [RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp)

- Encoding: `cp949`; lines: 282
- Parsed function definitions: 13; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L2) `./GLSummonField.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLSummonField.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummonField.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L3) `./GLARoundSlot.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLARoundSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L4) `./GLGaeaServer.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLGaeaServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L5) `./GLChar.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLChar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L6) `./GLCrow.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCrow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.h)

## Types, fields, declarations, enumerators and macros
- [L9–10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L9-L10) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L8) `#ifdef _DEBUG`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L9) `#define new DEBUG_NEW`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L10) `#endif`

## Function list
- [L12–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L12-L19) `GLARoundSlot::GLARoundSlot(void) : m_pThisChar(NULL), m_pThisSummon(NULL), m_dwAmount(0), m_bUseSummon(FALSE)` → [`GLARoundSlot`](../../../symbols/cf.md#sym-cf87bde981de8e9118a4497acc9006aeb6c98a47)
- [L21–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L21-L23) `GLARoundSlot::~GLARoundSlot(void)` → [`~GLARoundSlot`](../../../symbols/d2.md#sym-d25833abcbcd64f7847b1cf6b239651a810391d5)
- [L25–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L25-L29) `void GLARoundSlot::Reset()` → [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)
- [L31–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L31-L35) `void GLARoundSlot::SetChar ( PGLCHAR pThisChar )` → [`SetChar`](../../../symbols/d1.md#sym-d1369c5cb1e83abf1ab470674fa79f51885a8afc)
- [L37–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L37-L41) `void GLARoundSlot::SetSummon ( PGLSUMMONFIELD pThisSummon )` → [`SetSummon`](../../../symbols/79.md#sym-79e2202207f96aa9d3840fdfc6e86ade56692553)
- [L43–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L43-L57) `D3DXVECTOR3 GLARoundSlot::CalculateTracePos ( const int nDegree, const D3DXVECTOR3 vThisPos, const float fRange )` → [`CalculateTracePos`](../../../symbols/d1.md#sym-d171e7a0486b1125a589ef2c170be7a3c5380e64)
- [L59–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L59-L63) `void GLARoundSlot::SetTargetOptSlot ( const DWORD dwAttID, const DWORD dwSlot )` → [`SetTargetOptSlot`](../../../symbols/12.md#sym-12a315662b25eda40e3fa013612c59158234173b)
- [L65–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L65-L79) `void GLARoundSlot::ResetTargetOptSlot ( const DWORD dwAttID, const DWORD dwSlot )` → [`ResetTargetOptSlot`](../../../symbols/60.md#sym-6042fd728d81373831536504deed74efdb3f7cbe)
- [L81–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L81-L97) `BOOL GLARoundSlot::ValidPosition ( NavigationMesh* pNaviMesh, const D3DXVECTOR3 &vTarPos, const DWORD dwTarCell, const D3DXVECTOR3 &vTracePos )` → [`ValidPosition`](../../../symbols/c6.md#sym-c68a892a92842095da1525893ef54672aadd83d8)
- [L99–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L99-L154) `DWORD GLARoundSlot::TestOptimumSlot ( PGLCROW pCrowAttackor, float fRange, NavigationMesh* pNaviMesh, D3DXVECTOR3 &vTracePos )` → [`TestOptimumSlot`](../../../symbols/de.md#sym-de126fa528aacd551a66ec3cdfc4f6921e3c7cf9)
- [L156–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L156-L171) `BOOL GLARoundSlot::ValidOptimumSlot ( NavigationMesh* pNaviMesh, const D3DXVECTOR3 &vTracePos )` → [`ValidOptimumSlot`](../../../symbols/99.md#sym-9989788186009afcca7a4fd94472d927d93fb216)
- [L173–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L173-L236) `DWORD GLARoundSlot::ReqOptimumSlot ( PGLCROW pCrowAttackor, float fRange, NavigationMesh* pNaviMesh, D3DXVECTOR3 &vTracePos )` → [`ReqOptimumSlot`](../../../symbols/74.md#sym-74a7c7866ad6821de778a07f4bc95e9fee06d8d6)
- [L238–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L238-L277) `void GLARoundSlot::Update ( GLLandMan* pLandMan )` → [`Update`](../../../symbols/fb.md#sym-fb91e24fa52d8d2b32937bf04d843f730319a902)

### GLARoundSlot::GLARoundSlot — [L12–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L12-L19)

`GLARoundSlot::GLARoundSlot(void) : m_pThisChar(NULL), m_pThisSummon(NULL), m_dwAmount(0), m_bUseSummon(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L18) **assignment_expression** `m_ARoundSlot[i] = EMTARGET_NULL`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L18) **binary_expression** `i<SLOT_SIZE`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L18) **for_statement** `for ( int i=0; i<SLOT_SIZE; i++ )`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L18) **init_declarator** `i=0`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L18) **update_expression** `i++`

### GLARoundSlot::~GLARoundSlot — [L21–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L21-L23)

`GLARoundSlot::~GLARoundSlot(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GLARoundSlot::Reset — [L25–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L25-L29)

`void GLARoundSlot::Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L27) **assignment_expression** `m_dwAmount = 0`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L28) **assignment_expression** `m_ARoundSlot[i] = EMTARGET_NULL`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L28) **binary_expression** `i<SLOT_SIZE`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L28) **for_statement** `for ( int i=0; i<SLOT_SIZE; i++ )`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L28) **init_declarator** `i=0`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L28) **update_expression** `i++`

### GLARoundSlot::SetChar — [L31–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L31-L35)

`void GLARoundSlot::SetChar ( PGLCHAR pThisChar )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L33) **call_expression** `SetUseSummon( FALSE )`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L34) **assignment_expression** `m_pThisChar = pThisChar`

### GLARoundSlot::SetSummon — [L37–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L37-L41)

`void GLARoundSlot::SetSummon ( PGLSUMMONFIELD pThisSummon )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L39) **call_expression** `SetUseSummon( TRUE )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L40) **assignment_expression** `m_pThisSummon = pThisSummon`

### GLARoundSlot::CalculateTracePos — [L43–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L43-L57)

`D3DXVECTOR3 GLARoundSlot::CalculateTracePos ( const int nDegree, const D3DXVECTOR3 vThisPos, const float fRange )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L47) **binary_expression** `(D3DX_PI*2.0f) / 8.0f`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L47) **binary_expression** `(D3DX_PI*2.0f) / 8.0f * nDegree`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L47) **binary_expression** `D3DX_PI*2.0f`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L47) **init_declarator** `fThetaY = (D3DX_PI*2.0f) / 8.0f * nDegree`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L50) **call_expression** `D3DXMatrixRotationY ( &matYRot, fThetaY )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L52) **init_declarator** `vDir = vDIRORIG`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L53) **call_expression** `D3DXVec3TransformCoord ( &vDir, &vDir, &matYRot )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L55) **assignment_expression** `vTracePos = vThisPos - vDir*fRange`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L55) **binary_expression** `vDir*fRange`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L55) **binary_expression** `vThisPos - vDir*fRange`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L56) **return_statement** `return vTracePos;`

### GLARoundSlot::SetTargetOptSlot — [L59–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L59-L63)

`void GLARoundSlot::SetTargetOptSlot ( const DWORD dwAttID, const DWORD dwSlot )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L61) **binary_expression** `dwSlot>=SLOT_SIZE`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L61) **if_statement** `if ( dwSlot>=SLOT_SIZE )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L61) **return_statement** `return;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L62) **assignment_expression** `m_ARoundSlot[dwSlot] = dwAttID`

### GLARoundSlot::ResetTargetOptSlot — [L65–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L65-L79)

`void GLARoundSlot::ResetTargetOptSlot ( const DWORD dwAttID, const DWORD dwSlot )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L67) **binary_expression** `dwSlot>=SLOT_SIZE`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L67) **if_statement** `if ( dwSlot>=SLOT_SIZE )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L67) **return_statement** `return;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L69) **binary_expression** `m_ARoundSlot[dwSlot]==dwAttID`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L69) **if_statement** `if ( m_ARoundSlot[dwSlot]==dwAttID )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L71) **assignment_expression** `m_ARoundSlot[dwSlot] = EMTARGET_NULL`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L72) **return_statement** `return;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L75) **binary_expression** `i<SLOT_SIZE`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L75) **for_statement** `for ( DWORD i=0; i<SLOT_SIZE; i++ )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L75) **init_declarator** `i=0`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L75) **update_expression** `i++`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L77) **assignment_expression** `m_ARoundSlot[i] = EMTARGET_NULL`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L77) **binary_expression** `m_ARoundSlot[i]==dwAttID`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L77) **if_statement** `if ( m_ARoundSlot[i]==dwAttID )`

### GLARoundSlot::ValidPosition — [L81–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L81-L97)

`BOOL GLARoundSlot::ValidPosition ( NavigationMesh* pNaviMesh, const D3DXVECTOR3 &vTarPos, const DWORD dwTarCell, const D3DXVECTOR3 &vTracePos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L86) **init_declarator** `bCollision=FALSE`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L89) **assignment_expression** `vPos1.y += 5.0f`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L89) **init_declarator** `vPos1 = vTracePos`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L90) **assignment_expression** `vPos2.y -= 5.0f`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L90) **init_declarator** `vPos2 = vTracePos`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L92) **call_expression** `pNaviMesh->IsCollision ( vPos1, vPos2, vCollision, dwCollisionID, bCollision )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L93) **if_statement** `if ( !bCollision )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L93) **return_statement** `return FALSE;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L93) **unary_expression** `!bCollision`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L95) **assignment_expression** `bCollision = pNaviMesh->LineOfSightTest ( dwCollisionID, vCollision, dwTarCell, vTarPos )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L95) **call_expression** `pNaviMesh->LineOfSightTest ( dwCollisionID, vCollision, dwTarCell, vTarPos )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L96) **return_statement** `return bCollision;`

### GLARoundSlot::TestOptimumSlot — [L99–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L99-L154)

`DWORD GLARoundSlot::TestOptimumSlot ( PGLCROW pCrowAttackor, float fRange, NavigationMesh* pNaviMesh, D3DXVECTOR3 &vTracePos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L101) **init_declarator** `dwTarCell = 0`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L103) **binary_expression** `m_bUseSummon == FALSE`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L103) **if_statement** `if( m_bUseSummon == FALSE )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L105) **assignment_expression** `dwTarCell = m_pThisChar->m_actorMove.CurrentCellID()`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L105) **call_expression** `m_pThisChar->m_actorMove.CurrentCellID()`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L106) **assignment_expression** `vTarPos = m_pThisChar->GetPosition()`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L106) **call_expression** `m_pThisChar->GetPosition()`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L108) **assignment_expression** `dwTarCell = m_pThisSummon->m_actorMove.CurrentCellID()`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L108) **call_expression** `m_pThisSummon->m_actorMove.CurrentCellID()`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L109) **assignment_expression** `vTarPos = m_pThisSummon->GetPosition()`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L109) **call_expression** `m_pThisSummon->GetPosition()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L114) **call_expression** `pCrowAttackor->GetPosition()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L114) **init_declarator** `&vAttPos = pCrowAttackor->GetPosition()`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L116) **binary_expression** `vAttPos - vTarPos`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L116) **init_declarator** `vDir = vAttPos - vTarPos`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L117) **binary_expression** `DXGetThetaYFromDirection ( vDir, vDIRORIG ) + D3DX_PI`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L117) **call_expression** `DXGetThetaYFromDirection ( vDir, vDIRORIG )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L117) **init_declarator** `fThetaY = DXGetThetaYFromDirection ( vDir, vDIRORIG ) + D3DX_PI`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L118) **binary_expression** `D3DX_PI*2.0f`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L118) **binary_expression** `fThetaY * SLOT_SIZE`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L118) **binary_expression** `fThetaY * SLOT_SIZE / (D3DX_PI*2.0f)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L118) **call_expression** `int ( fThetaY * SLOT_SIZE / (D3DX_PI*2.0f) )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L118) **init_declarator** `nDegree = int ( fThetaY * SLOT_SIZE / (D3DX_PI*2.0f) )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L119) **assignment_expression** `nDegree = 0`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L119) **binary_expression** `nDegree<0`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L119) **if_statement** `if ( nDegree<0 )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L120) **assignment_expression** `nDegree = SLOT_SIZE-1`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L120) **binary_expression** `SLOT_SIZE-1`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L120) **binary_expression** `nDegree >= SLOT_SIZE`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L120) **if_statement** `if ( nDegree >= SLOT_SIZE )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L122) **binary_expression** `(m_ARoundSlot[nDegree]==EMTARGET_NULL) \|\| (m_ARoundSlot[nDegree]==pCrowAttackor->m_dwGlobID)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L122) **binary_expression** `m_ARoundSlot[nDegree]==EMTARGET_NULL`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L122) **binary_expression** `m_ARoundSlot[nDegree]==pCrowAttackor->m_dwGlobID`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L122) **if_statement** `if ( (m_ARoundSlot[nDegree]==EMTARGET_NULL) \|\| (m_ARoundSlot[nDegree]==pCrowAttackor->m_dwGlobID) )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L124) **assignment_expression** `vTracePos = CalculateTracePos ( nDegree, vTarPos, fRange )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L124) **call_expression** `CalculateTracePos ( nDegree, vTarPos, fRange )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L125) **return_statement** `return nDegree;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L128) **init_declarator** `nDeg = 0`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L129) **binary_expression** `i<SLOT_SIZE`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L129) **for_statement** `for ( int i=0; i<SLOT_SIZE; ++i )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L129) **init_declarator** `i=0`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L129) **update_expression** `++i`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L131) **assignment_expression** `nDeg = nDegree+i`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L131) **binary_expression** `nDegree+i`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L132) **binary_expression** `nDeg<SLOT_SIZE`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L132) **if_statement** `if ( nDeg<SLOT_SIZE )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L134) **binary_expression** `(m_ARoundSlot[nDeg]==EMTARGET_NULL) \|\| (m_ARoundSlot[nDeg]==pCrowAttackor->m_dwGlobID)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L134) **binary_expression** `m_ARoundSlot[nDeg]==EMTARGET_NULL`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L134) **binary_expression** `m_ARoundSlot[nDeg]==pCrowAttackor->m_dwGlobID`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L134) **if_statement** `if ( (m_ARoundSlot[nDeg]==EMTARGET_NULL) \|\| (m_ARoundSlot[nDeg]==pCrowAttackor->m_dwGlobID) )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L136) **assignment_expression** `vTracePos = CalculateTracePos ( nDeg, vTarPos, fRange )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L136) **call_expression** `CalculateTracePos ( nDeg, vTarPos, fRange )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L137) **return_statement** `return nDeg;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L141) **assignment_expression** `nDeg = nDegree-i`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L141) **binary_expression** `nDegree-i`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L142) **binary_expression** `nDeg<SLOT_SIZE`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L142) **if_statement** `if ( nDeg<SLOT_SIZE )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L144) **binary_expression** `(m_ARoundSlot[nDeg]==EMTARGET_NULL) \|\| (m_ARoundSlot[nDeg]==pCrowAttackor->m_dwGlobID)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L144) **binary_expression** `m_ARoundSlot[nDeg]==EMTARGET_NULL`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L144) **binary_expression** `m_ARoundSlot[nDeg]==pCrowAttackor->m_dwGlobID`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L144) **if_statement** `if ( (m_ARoundSlot[nDeg]==EMTARGET_NULL) \|\| (m_ARoundSlot[nDeg]==pCrowAttackor->m_dwGlobID) )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L146) **assignment_expression** `vTracePos = CalculateTracePos ( nDeg, vTarPos, fRange )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L146) **call_expression** `CalculateTracePos ( nDeg, vTarPos, fRange )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L147) **return_statement** `return nDeg;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L153) **return_statement** `return SLOT_SIZE;`

### GLARoundSlot::ValidOptimumSlot — [L156–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L156-L171)

`BOOL GLARoundSlot::ValidOptimumSlot ( NavigationMesh* pNaviMesh, const D3DXVECTOR3 &vTracePos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L158) **init_declarator** `dwTarCell = 0`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L160) **binary_expression** `m_bUseSummon == FALSE`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L160) **if_statement** `if( m_bUseSummon == FALSE )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L162) **assignment_expression** `dwTarCell = m_pThisChar->m_actorMove.CurrentCellID()`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L162) **call_expression** `m_pThisChar->m_actorMove.CurrentCellID()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L163) **assignment_expression** `vTarPos = m_pThisChar->GetPosition()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L163) **call_expression** `m_pThisChar->GetPosition()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L165) **assignment_expression** `dwTarCell = m_pThisSummon->m_actorMove.CurrentCellID()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L165) **call_expression** `m_pThisSummon->m_actorMove.CurrentCellID()`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L166) **assignment_expression** `vTarPos = m_pThisSummon->GetPosition()`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L166) **call_expression** `m_pThisSummon->GetPosition()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L170) **call_expression** `ValidPosition ( pNaviMesh, vTarPos, dwTarCell, vTracePos )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L170) **return_statement** `return ValidPosition ( pNaviMesh, vTarPos, dwTarCell, vTracePos );`

### GLARoundSlot::ReqOptimumSlot — [L173–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L173-L236)

`DWORD GLARoundSlot::ReqOptimumSlot ( PGLCROW pCrowAttackor, float fRange, NavigationMesh* pNaviMesh, D3DXVECTOR3 &vTracePos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L176) **init_declarator** `dwTarCell = 0`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L178) **binary_expression** `m_bUseSummon == FALSE`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L178) **if_statement** `if( m_bUseSummon == FALSE )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L180) **assignment_expression** `dwTarCell = m_pThisChar->m_actorMove.CurrentCellID()`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L180) **call_expression** `m_pThisChar->m_actorMove.CurrentCellID()`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L181) **assignment_expression** `vTarPos = m_pThisChar->GetPosition()`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L181) **call_expression** `m_pThisChar->GetPosition()`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L183) **assignment_expression** `dwTarCell = m_pThisSummon->m_actorMove.CurrentCellID()`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L183) **call_expression** `m_pThisSummon->m_actorMove.CurrentCellID()`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L184) **assignment_expression** `vTarPos = m_pThisSummon->GetPosition()`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L184) **call_expression** `m_pThisSummon->GetPosition()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L187) **call_expression** `pCrowAttackor->GetPosition()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L187) **init_declarator** `&vAttPos = pCrowAttackor->GetPosition()`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L189) **binary_expression** `vAttPos - vTarPos`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L189) **init_declarator** `vDir = vAttPos - vTarPos`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L190) **binary_expression** `DXGetThetaYFromDirection ( vDir, vDIRORIG ) + D3DX_PI`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L190) **call_expression** `DXGetThetaYFromDirection ( vDir, vDIRORIG )`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L190) **init_declarator** `fThetaY = DXGetThetaYFromDirection ( vDir, vDIRORIG ) + D3DX_PI`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L191) **binary_expression** `D3DX_PI*2.0f`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L191) **binary_expression** `fThetaY * SLOT_SIZE`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L191) **binary_expression** `fThetaY * SLOT_SIZE / (D3DX_PI*2.0f)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L191) **call_expression** `int ( fThetaY * SLOT_SIZE / (D3DX_PI*2.0f) )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L191) **init_declarator** `nDegree = int ( fThetaY * SLOT_SIZE / (D3DX_PI*2.0f) )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L192) **assignment_expression** `nDegree = 0`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L192) **binary_expression** `nDegree<0`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L192) **if_statement** `if ( nDegree<0 )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L193) **assignment_expression** `nDegree = SLOT_SIZE-1`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L193) **binary_expression** `SLOT_SIZE-1`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L193) **binary_expression** `nDegree >= SLOT_SIZE`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L193) **if_statement** `if ( nDegree >= SLOT_SIZE )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L195) **binary_expression** `m_ARoundSlot[nDegree] == EMTARGET_NULL`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L195) **if_statement** `if ( m_ARoundSlot[nDegree] == EMTARGET_NULL )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L197) **assignment_expression** `vTracePos = CalculateTracePos ( nDegree, vTarPos, fRange )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L197) **call_expression** `CalculateTracePos ( nDegree, vTarPos, fRange )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L198) **call_expression** `ValidPosition ( pNaviMesh, vTarPos, dwTarCell, vTracePos )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L198) **if_statement** `if ( ValidPosition ( pNaviMesh, vTarPos, dwTarCell, vTracePos ) )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L200) **update_expression** `m_dwAmount++`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L201) **assignment_expression** `m_ARoundSlot[nDegree] = pCrowAttackor->m_dwGlobID`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L202) **return_statement** `return nDegree;`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L206) **init_declarator** `nDeg = 0`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L207) **binary_expression** `i<SLOT_SIZE`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L207) **for_statement** `for ( int i=0; i<SLOT_SIZE; i++ )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L207) **init_declarator** `i=0`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L207) **update_expression** `i++`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L209) **assignment_expression** `nDeg = nDegree+i`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L209) **binary_expression** `nDegree+i`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L210) **binary_expression** `(nDeg<SLOT_SIZE) && (m_ARoundSlot[nDeg]==EMTARGET_NULL)`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L210) **binary_expression** `m_ARoundSlot[nDeg]==EMTARGET_NULL`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L210) **binary_expression** `nDeg<SLOT_SIZE`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L210) **if_statement** `if ( (nDeg<SLOT_SIZE) && (m_ARoundSlot[nDeg]==EMTARGET_NULL) )`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L212) **assignment_expression** `vTracePos = CalculateTracePos ( nDeg, vTarPos, fRange )`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L212) **call_expression** `CalculateTracePos ( nDeg, vTarPos, fRange )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L213) **call_expression** `ValidPosition ( pNaviMesh, vTarPos, dwTarCell, vTracePos )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L213) **if_statement** `if ( ValidPosition ( pNaviMesh, vTarPos, dwTarCell, vTracePos ) )`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L215) **update_expression** `m_dwAmount++`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L216) **assignment_expression** `m_ARoundSlot[nDeg] = pCrowAttackor->m_dwGlobID`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L217) **return_statement** `return nDeg;`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L221) **assignment_expression** `nDeg = nDegree-i`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L221) **binary_expression** `nDegree-i`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L222) **binary_expression** `(nDeg>=0) && (m_ARoundSlot[nDeg]==EMTARGET_NULL)`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L222) **binary_expression** `m_ARoundSlot[nDeg]==EMTARGET_NULL`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L222) **binary_expression** `nDeg>=0`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L222) **if_statement** `if ( (nDeg>=0) && (m_ARoundSlot[nDeg]==EMTARGET_NULL) )`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L224) **assignment_expression** `vTracePos = CalculateTracePos ( nDeg, vTarPos, fRange )`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L224) **call_expression** `CalculateTracePos ( nDeg, vTarPos, fRange )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L225) **call_expression** `ValidPosition ( pNaviMesh, vTarPos, dwTarCell, vTracePos )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L225) **if_statement** `if ( ValidPosition ( pNaviMesh, vTarPos, dwTarCell, vTracePos ) )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L227) **update_expression** `m_dwAmount++`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L228) **assignment_expression** `m_ARoundSlot[nDeg] = pCrowAttackor->m_dwGlobID`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L229) **return_statement** `return nDeg;`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L235) **return_statement** `return SLOT_SIZE;`

### GLARoundSlot::Update — [L238–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L238-L277)

`void GLARoundSlot::Update ( GLLandMan* pLandMan )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L242) **assignment_expression** `m_dwAmount = 0`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L243) **init_declarator** `dwTargetID = 0`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L244) **binary_expression** `m_bUseSummon == FALSE`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L244) **if_statement** `if( m_bUseSummon == FALSE )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L246) **assignment_expression** `dwTargetID = m_pThisChar->m_dwGaeaID`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L248) **assignment_expression** `dwTargetID = m_pThisSummon->m_dwGUID`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L251) **binary_expression** `i<SLOT_SIZE`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L251) **for_statement** `for ( int i=0; i<SLOT_SIZE; i++ )`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L251) **init_declarator** `i=0`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L251) **update_expression** `i++`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L253) **init_declarator** `&dwSlot = m_ARoundSlot[i]`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L255) **binary_expression** `dwSlot != EMTARGET_NULL`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L255) **if_statement** `if ( dwSlot != EMTARGET_NULL )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L257) **call_expression** `pLandMan->GetCrow ( dwSlot )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L257) **init_declarator** `pCrow = pLandMan->GetCrow ( dwSlot )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L258) **if_statement** `if ( !pCrow )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L258) **unary_expression** `!pCrow`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L260) **assignment_expression** `dwSlot = EMTARGET_NULL`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L264) **call_expression** `pCrow->GetTargetID()`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L264) **init_declarator** `&sTarID = pCrow->GetTargetID()`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L266) **binary_expression** `dwTargetID!=sTarID.dwID`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L266) **binary_expression** `dwTargetID!=sTarID.dwID \|\| !pCrow->IsFLAG(GLCrow::EMTARGET)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L266) **call_expression** `pCrow->IsFLAG(GLCrow::EMTARGET)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L266) **if_statement** `if ( dwTargetID!=sTarID.dwID \|\| !pCrow->IsFLAG(GLCrow::EMTARGET) )`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L266) **unary_expression** `!pCrow->IsFLAG(GLCrow::EMTARGET)`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L268) **assignment_expression** `dwSlot = EMTARGET_NULL`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L272) **update_expression** `m_dwAmount++`

## Call-name cross-reference candidates
- [`CalculateTracePos`](../../../symbols/d1.md#sym-d171e7a0486b1125a589ef2c170be7a3c5380e64): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L124), [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L136), [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L146), [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L197), [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L212), [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L224)
- [`CurrentCellID`](../../../symbols/37.md#sym-372d0a778dec8817d606d7d2959ea74dbb176824): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L105), [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L108), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L162), [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L165), [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L180), [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L183)
- [`D3DXMatrixRotationY`](../../../symbols/85.md#sym-85ea85ca4ea35a7c6a8c94fbce8c0c527cace533): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L50)
- [`D3DXVec3TransformCoord`](../../../symbols/dd.md#sym-dd068d78ad8c20d02997315585552bb0467d9c0c): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L53)
- [`DXGetThetaYFromDirection`](../../../symbols/d1.md#sym-d159ac66a83533cb93ca3edf4d9c66f818addc3d): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L117), [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L190)
- [`GetCrow`](../../../symbols/53.md#sym-533cca72b2f9296820aaf7f2c82d5f1459da7de5): [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L257)
- [`GetPosition`](../../../symbols/2e.md#sym-2e5b7ed23375f6dd2f716f60dcb89e1ef6ef9214): [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L106), [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L109), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L114), [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L163), [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L166), [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L181), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L184), [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L187)
- [`GetTargetID`](../../../symbols/d3.md#sym-d3acb6b78acad5aa542b8631cc751f32874f2bc0): [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L264)
- [`IsCollision`](../../../symbols/30.md#sym-30e7f5d06f4c94e4baac34a6c6e27f716b9d321c): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L92)
- [`IsFLAG`](../../../symbols/21.md#sym-215eeac448b2b87fbaa0b57a5fdae8c60ff8a75f): [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L266)
- [`LineOfSightTest`](../../../symbols/d2.md#sym-d24c1cff5fe8e5d71c867d3b22849823f2104690): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L95)
- [`SetUseSummon`](../../../symbols/87.md#sym-870555904603fa498161ff45f77da11f35c1e27e): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L33), [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L39)
- [`ValidPosition`](../../../symbols/c6.md#sym-c68a892a92842095da1525893ef54672aadd83d8): [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L170), [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L198), [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L213), [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L225)
- [`int`](../../../symbols/46.md#sym-46f8ab7c0cff9df7cd124852e26022a6bf89e315): [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L118), [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L191)

## Lexical fallback (review macro or parser coverage)
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L81) `BOOL GLARoundSlot::ValidPosition ( NavigationMesh* pNaviMesh,`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L99) `DWORD GLARoundSlot::TestOptimumSlot ( PGLCROW pCrowAttackor, float fRange, NavigationMesh* pNaviMesh, D3DXVECTOR3 &vTracePos )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L107) `}else{`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L156) `BOOL GLARoundSlot::ValidOptimumSlot ( NavigationMesh* pNaviMesh, const D3DXVECTOR3 &vTracePos )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L164) `}else{`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L173) `DWORD GLARoundSlot::ReqOptimumSlot ( PGLCROW pCrowAttackor, float fRange, NavigationMesh* pNaviMesh,`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L182) `}else{`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L238) `void GLARoundSlot::Update ( GLLandMan* pLandMan )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L247) `}else{`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L262) `else`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLARoundSlot.cpp#L270) `else`
