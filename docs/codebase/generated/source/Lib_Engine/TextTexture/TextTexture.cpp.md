# RanSource/Lib_Engine/TextTexture/TextTexture.cpp

Source: [RanSource/Lib_Engine/TextTexture/TextTexture.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp)

- Encoding: `utf-8-sig`; lines: 318
- Parsed function definitions: 15; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L2) `./TextTexture.h` — relative-exact: [RanSource/Lib_Engine/TextTexture/TextTexture.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L3) `./TextUtil.h` — relative-exact: [RanSource/Lib_Engine/TextTexture/TextUtil.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L4) `./TextObject.h` — relative-exact: [RanSource/Lib_Engine/TextTexture/TextObject.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextObject.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L5) `./TextNode.h` — relative-exact: [RanSource/Lib_Engine/TextTexture/TextNode.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextNode.h)

## Types, fields, declarations, enumerators and macros
- [L8–9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L8-L9) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L7) `#ifdef _DEBUG`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L8) `#define new DEBUG_NEW`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L9) `#endif`

## Function list
- [L11–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L11-L35) `CTextTexture::CTextTexture() : m_pd3dDevice( NULL ) , m_iHeight( 0 ) , m_iTextureSize( 0 ) , m_pTexture( NULL ) , m_pTexData( NULL ) , m_dwTexSize( 0 ) , m_hDC( NULL ) , m_hBitmap( NULL ) , m_hBitmapOld( NULL ) , m_pBits( NULL ) , m_iLine( 0 ) , m_pWidth( NULL ) , m_pWidthTemp( NULL ) , m_iTopWidth( 0 ) , m_pListPart( NULL ) , m_bDelete( FALSE ) , m_bCreate( FALSE ) , m_bCopy( FALSE )` → [`CTextTexture`](../../../symbols/a1.md#sym-a14dd0173253f90399fd0b80e448c14b21578353)
- [L37–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L37-L48) `CTextTexture::~CTextTexture()` → [`~CTextTexture`](../../../symbols/aa.md#sym-aa7aa140dcaaf23efce870b927a0650a9d263fbb)
- [L50–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L50-L90) `BOOL CTextTexture::InitDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice )` → [`InitDeviceObjects`](../../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757)
- [L92–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L92-L95) `VOID CTextTexture::RestoreDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RestoreDeviceObjects`](../../../symbols/0c.md#sym-0cbe0b11e58d5adc58dac616a2570e776fb03c48)
- [L97–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L97-L110) `VOID CTextTexture::FrameMove()` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L112–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L112-L115) `VOID CTextTexture::InvalidateDeviceObjects()` → [`InvalidateDeviceObjects`](../../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb)
- [L117–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L117-L142) `VOID CTextTexture::DeleteDeviceObjects()` → [`DeleteDeviceObjects`](../../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3)
- [L144–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L144-L193) `BOOL CTextTexture::MarkTextPart( CTextObject* pObject )` → [`MarkTextPart`](../../../symbols/ce.md#sym-ce01042ded31e3eafa3808f93bd8f01ee4d41f00)
- [L195–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L195-L209) `VOID CTextTexture::CheckTopLength( BOOL& bSucceed, CTextPart* pPart )` → [`CheckTopLength`](../../../symbols/5e.md#sym-5e9a49e3deec4457d3877880948eb57407ea4576)
- [L211–243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L211-L243) `VOID CTextTexture::MarkLength( BOOL& bSucceed, CTextPart* pPart )` → [`MarkLength`](../../../symbols/c3.md#sym-c35af553a873f93004a6d95332293328169e49a9)
- [L245–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L245-L262) `BOOL CTextTexture::IsEmpty()` → [`IsEmpty`](../../../symbols/00.md#sym-002b9d3672a67b31dde384d5c82b77b20d5c5873)
- [L264–280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L264-L280) `VOID CTextTexture::CalcCreate()` → [`CalcCreate`](../../../symbols/13.md#sym-13c100a903e8be85d8368406053ed99aa4844017)
- [L282–293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L282-L293) `VOID CTextTexture::CopyTexture()` → [`CopyTexture`](../../../symbols/7a.md#sym-7a9e4a6300442d25da285279d93b5d36bdbade62)
- [L295–299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L295-L299) `VOID CTextTexture::SetTexture()` → [`SetTexture`](../../../symbols/96.md#sym-965f6c9ad8b9de1a8fdfda44d9fc75bc6ecd7be0)
- [L301–318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L301-L318) `VOID CTextTexture::SaveTextureToFile( const TCHAR* pszPath, D3DXIMAGE_FILEFORMAT eType )` → [`SaveTextureToFile`](../../../symbols/41.md#sym-41fb22908b10344981e292096630d82d903282ca)

### CTextTexture::CTextTexture — [L11–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L11-L35)

`CTextTexture::CTextTexture() : m_pd3dDevice( NULL ) , m_iHeight( 0 ) , m_iTextureSize( 0 ) , m_pTexture( NULL ) , m_pTexData( NULL ) , m_dwTexSize( 0 ) , m_hDC( NULL ) , m_hBitmap( NULL ) , m_hBitmapOld( NULL ) , m_pBits( NULL ) , m_iLine( 0 ) , m_pWidth( NULL ) , m_pWidthTemp( NULL ) , m_iTopWidth( 0 ) , m_pListPart( NULL ) , m_bDelete( FALSE ) , m_bCreate( FALSE ) , m_bCopy( FALSE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CTextTexture::~CTextTexture — [L37–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L37-L48)

`CTextTexture::~CTextTexture()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L39) **call_expression** `SAFE_DELETE_ARRAY( m_pWidth )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L40) **call_expression** `SAFE_DELETE_ARRAY( m_pWidthTemp )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L42) **binary_expression** `i<m_iLine`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L42) **for_statement** `for( INT i=0; i<m_iLine; ++i )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L42) **init_declarator** `i=0`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L42) **update_expression** `++i`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L43) **call_expression** `m_pListPart[i].clear()`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L44) **call_expression** `SAFE_DELETE_ARRAY( m_pListPart )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L46) **assignment_expression** `m_iLine = 0`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L47) **assignment_expression** `m_iTopWidth = 0`

### CTextTexture::InitDeviceObjects — [L50–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L50-L90)

`BOOL CTextTexture::InitDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L52) **if_statement** `if( !m_pTexData )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L52) **unary_expression** `!m_pTexData`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L53) **return_statement** `return FALSE;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L55) **assignment_expression** `m_pWidth = new INT[ m_iLine ]`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L55) **new_expression** `new INT[ m_iLine ]`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L56) **assignment_expression** `m_pWidthTemp = new INT[ m_iLine ]`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L56) **new_expression** `new INT[ m_iLine ]`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L57) **assignment_expression** `m_pListPart = new PART_LIST[ m_iLine ]`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L57) **new_expression** `new PART_LIST[ m_iLine ]`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L59) **binary_expression** `i<m_iLine`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L59) **for_statement** `for( INT i=0; i<m_iLine; ++i )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L59) **init_declarator** `i=0`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L59) **update_expression** `++i`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L61) **assignment_expression** `m_pWidth[ i ] = m_iTextureSize`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L62) **assignment_expression** `m_pWidthTemp[ i ] = m_iTextureSize`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L63) **call_expression** `m_pListPart[ i ].clear()`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L65) **assignment_expression** `m_iTopWidth = m_iTextureSize`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L68) **call_expression** `SecureZeroMemory( &bmi.bmiHeader, sizeof(BITMAPINFOHEADER) )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L68) **sizeof_expression** `sizeof(BITMAPINFOHEADER)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L69) **assignment_expression** `bmi.bmiHeader.biSize = sizeof(BITMAPINFOHEADER)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L69) **sizeof_expression** `sizeof(BITMAPINFOHEADER)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L70) **assignment_expression** `bmi.bmiHeader.biWidth = m_iTextureSize`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L71) **assignment_expression** `bmi.bmiHeader.biHeight = -m_iTextureSize`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L71) **unary_expression** `-m_iTextureSize`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L72) **assignment_expression** `bmi.bmiHeader.biPlanes = 1`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L73) **assignment_expression** `bmi.bmiHeader.biCompression = BI_RGB`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L74) **assignment_expression** `bmi.bmiHeader.biBitCount = 32`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L75) **assignment_expression** `bmi.bmiHeader.biXPelsPerMeter = 100`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L76) **assignment_expression** `bmi.bmiHeader.biYPelsPerMeter = 100`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L78) **assignment_expression** `m_hDC = CreateCompatibleDC( NULL )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L78) **call_expression** `CreateCompatibleDC( NULL )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L79) **assignment_expression** `m_hBitmap = CreateDIBSection( m_hDC, &bmi, DIB_RGB_COLORS, (VOID**)&m_pBits, NULL, 0 )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L79) **call_expression** `CreateDIBSection( m_hDC, &bmi, DIB_RGB_COLORS, (VOID**)&m_pBits, NULL, 0 )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L79) **cast_expression** `(VOID**)&m_pBits`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L80) **assignment_expression** `m_hBitmapOld = (HBITMAP)SelectObject( m_hDC, m_hBitmap )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L80) **call_expression** `SelectObject( m_hDC, m_hBitmap )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L80) **cast_expression** `(HBITMAP)SelectObject( m_hDC, m_hBitmap )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L81) **call_expression** `SetMapMode( m_hDC, MM_TEXT )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L82) **call_expression** `SetBkMode( m_hDC, TRANSPARENT )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L84) **init_declarator** `rt = { 0, 0, m_iTextureSize, m_iTextureSize }`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L85) **call_expression** `CreateSolidBrush( 0x00000000 )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L85) **init_declarator** `hBrush = CreateSolidBrush( 0x00000000 )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L86) **call_expression** `FillRect( m_hDC, &rt, hBrush )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L87) **call_expression** `DeleteObject( hBrush )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L89) **return_statement** `return TRUE;`

### CTextTexture::RestoreDeviceObjects — [L92–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L92-L95)

`VOID CTextTexture::RestoreDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L94) **assignment_expression** `m_pd3dDevice = pd3dDevice`

### CTextTexture::FrameMove — [L97–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L97-L110)

`VOID CTextTexture::FrameMove()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L99) **if_statement** `if( !m_pd3dDevice )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L99) **unary_expression** `!m_pd3dDevice`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L100) **return_statement** `return;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L102) **if_statement** `if( m_bDelete )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L103) **call_expression** `CalcDelete()`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L105) **if_statement** `if( m_bCreate )`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L106) **call_expression** `CalcCreate()`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L108) **if_statement** `if( m_bCopy )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L109) **call_expression** `CopyTexture()`

### CTextTexture::InvalidateDeviceObjects — [L112–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L112-L115)

`VOID CTextTexture::InvalidateDeviceObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L114) **assignment_expression** `m_pd3dDevice = NULL`

### CTextTexture::DeleteDeviceObjects — [L117–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L117-L142)

`VOID CTextTexture::DeleteDeviceObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L119) **assignment_expression** `m_pd3dDevice = NULL`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L121) **call_expression** `SAFE_RELEASE( m_pTexture )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L122) **assignment_expression** `m_pTexData = NULL`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L123) **assignment_expression** `m_dwTexSize = 0`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L125) **call_expression** `SelectObject( m_hDC, m_hBitmapOld )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L126) **call_expression** `DeleteObject( m_hBitmap )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L127) **call_expression** `DeleteDC( m_hDC )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L129) **call_expression** `SAFE_DELETE_ARRAY( m_pWidth )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L130) **call_expression** `SAFE_DELETE_ARRAY( m_pWidthTemp )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L132) **binary_expression** `i<m_iLine`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L132) **for_statement** `for( INT i=0; i<m_iLine; ++i )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L132) **init_declarator** `i=0`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L132) **update_expression** `++i`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L133) **call_expression** `m_pListPart[ i ].clear()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L134) **call_expression** `SAFE_DELETE_ARRAY( m_pListPart )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L136) **assignment_expression** `m_iLine = 0`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L137) **assignment_expression** `m_iTopWidth = 0`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L139) **assignment_expression** `m_bDelete = FALSE`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L140) **assignment_expression** `m_bCreate = FALSE`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L141) **assignment_expression** `m_bCopy = FALSE`

### CTextTexture::MarkTextPart — [L144–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L144-L193)

`BOOL CTextTexture::MarkTextPart( CTextObject* pObject )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L146) **if_statement** `if( !m_iLine )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L146) **unary_expression** `!m_iLine`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L147) **return_statement** `return FALSE;`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L149) **init_declarator** `bSucceed = TRUE`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L150) **call_expression** `CheckTopLength( bSucceed, pObject->GetTextPart() )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L150) **call_expression** `pObject->GetTextPart()`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L151) **if_statement** `if( !bSucceed )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L151) **unary_expression** `!bSucceed`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L152) **return_statement** `return FALSE;`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L154) **binary_expression** `sizeof( INT ) * m_iLine`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L154) **call_expression** `memcpy( m_pWidthTemp, m_pWidth, sizeof( INT ) * m_iLine )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L154) **sizeof_expression** `sizeof( INT )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L156) **assignment_expression** `bSucceed = TRUE`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L157) **call_expression** `MarkLength( bSucceed, pObject->GetTextPart() )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L157) **call_expression** `pObject->GetTextPart()`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L159) **if_statement** `if( !bSucceed )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L159) **unary_expression** `!bSucceed`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L161) **binary_expression** `sizeof( INT ) * m_iLine`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L161) **call_expression** `memcpy( m_pWidth, m_pWidthTemp, sizeof( INT ) * m_iLine )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L161) **sizeof_expression** `sizeof( INT )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L163) **binary_expression** `i<m_iLine`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L163) **for_statement** `for( INT i=0; i<m_iLine; ++i )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L163) **init_declarator** `i=0`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L163) **update_expression** `++i`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L165) **call_expression** `m_pListPart[ i ].begin()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L165) **init_declarator** `pi = m_pListPart[ i ].begin()`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L166) **binary_expression** `pi != m_pListPart[ i ].end()`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L166) **call_expression** `m_pListPart[ i ].end()`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L166) **while_statement** `while( pi != m_pListPart[ i ].end() )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L168) **if_statement** `if( ( *pi )->m_bTemp )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L170) **assignment_expression** `( *pi )->m_bTemp = FALSE`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L171) **call_expression** `m_pListPart[ i ].erase( pi++ )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L171) **update_expression** `pi++`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L175) **update_expression** `++pi`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L180) **return_statement** `return FALSE;`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L183) **assignment_expression** `m_bCreate = TRUE`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L184) **call_expression** `pObject->SetTexture( this )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L186) **binary_expression** `i<m_iLine`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L186) **for_statement** `for( INT i=0; i<m_iLine; ++i )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L186) **init_declarator** `i=0`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L186) **update_expression** `++i`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L188) **binary_expression** `pi != m_pListPart[ i ].end()`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L188) **call_expression** `m_pListPart[ i ].begin()`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L188) **call_expression** `m_pListPart[ i ].end()`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L188) **for_statement** `for( PART_LIST::iterator pi = m_pListPart[ i ].begin(); pi != m_pListPart[ i ].end(); ++pi )`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L188) **init_declarator** `pi = m_pListPart[ i ].begin()`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L188) **update_expression** `++pi`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L189) **assignment_expression** `( *pi )->m_bTemp = FALSE`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L192) **return_statement** `return TRUE;`

### CTextTexture::CheckTopLength — [L195–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L195-L209)

`VOID CTextTexture::CheckTopLength( BOOL& bSucceed, CTextPart* pPart )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L197) **binary_expression** `!bSucceed \|\| !pPart`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L197) **if_statement** `if( !bSucceed \|\| !pPart )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L197) **unary_expression** `!bSucceed`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L197) **unary_expression** `!pPart`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L198) **return_statement** `return;`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L200) **if_statement** `if( pPart->m_bValid )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L202) **binary_expression** `m_iTopWidth < pPart->m_iWidth`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L202) **if_statement** `if( m_iTopWidth < pPart->m_iWidth )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L203) **assignment_expression** `bSucceed = FALSE`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L204) **return_statement** `return;`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L207) **call_expression** `CheckTopLength( bSucceed, pPart->m_pLeft )`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L208) **call_expression** `CheckTopLength( bSucceed, pPart->m_pRight )`

### CTextTexture::MarkLength — [L211–243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L211-L243)

`VOID CTextTexture::MarkLength( BOOL& bSucceed, CTextPart* pPart )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L213) **binary_expression** `!bSucceed \|\| !pPart`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L213) **if_statement** `if( !bSucceed \|\| !pPart )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L213) **unary_expression** `!bSucceed`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L213) **unary_expression** `!pPart`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L214) **return_statement** `return;`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L216) **if_statement** `if( pPart->m_bValid )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L218) **binary_expression** `i<m_iLine`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L218) **for_statement** `for( INT i=0; i<m_iLine; ++i )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L218) **init_declarator** `i=0`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L218) **update_expression** `++i`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L220) **binary_expression** `m_pWidth[ i ] < pPart->m_iWidth`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L220) **if_statement** `if( m_pWidth[ i ] < pPart->m_iWidth )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L221) **continue_statement** `continue;`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L223) **assignment_expression** `pPart->m_bTemp = TRUE`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L225) **assignment_expression** `pPart->m_rtTBound.left = m_iTextureSize - m_pWidth[ i ]`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L225) **binary_expression** `m_iTextureSize - m_pWidth[ i ]`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L226) **assignment_expression** `pPart->m_rtTBound.top = i * m_iHeight`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L226) **binary_expression** `i * m_iHeight`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L228) **assignment_expression** `m_pWidth[ i ] -= pPart->m_iWidth`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L230) **assignment_expression** `pPart->m_rtTBound.right = m_iTextureSize - m_pWidth[ i ]`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L230) **binary_expression** `m_iTextureSize - m_pWidth[ i ]`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L231) **assignment_expression** `pPart->m_rtTBound.bottom = pPart->m_rtTBound.top + m_iHeight`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L231) **binary_expression** `pPart->m_rtTBound.top + m_iHeight`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L233) **call_expression** `m_pListPart[ i ].push_back( pPart )`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L234) **return_statement** `return;`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L237) **assignment_expression** `bSucceed = FALSE`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L238) **return_statement** `return;`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L241) **call_expression** `MarkLength( bSucceed, pPart->m_pLeft )`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L242) **call_expression** `MarkLength( bSucceed, pPart->m_pRight )`

### CTextTexture::IsEmpty — [L245–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L245-L262)

`BOOL CTextTexture::IsEmpty()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L247) **if_statement** `if( !m_pTexture )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L247) **unary_expression** `!m_pTexture`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L248) **return_statement** `return TRUE;`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L250) **init_declarator** `bEmpty = TRUE`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L252) **binary_expression** `i<m_iLine`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L252) **for_statement** `for( INT i=0; i<m_iLine; ++i )`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L252) **init_declarator** `i=0`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L252) **update_expression** `++i`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L254) **call_expression** `m_pListPart[ i ].empty()`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L254) **if_statement** `if( !m_pListPart[ i ].empty() )`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L254) **unary_expression** `!m_pListPart[ i ].empty()`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L256) **assignment_expression** `bEmpty = FALSE`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L257) **break_statement** `break;`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L261) **return_statement** `return bEmpty;`

### CTextTexture::CalcCreate — [L264–280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L264-L280)

`VOID CTextTexture::CalcCreate()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L266) **assignment_expression** `m_iTopWidth = 0`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L267) **binary_expression** `i<m_iLine`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L267) **for_statement** `for( INT i=0; i<m_iLine; ++i )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L267) **init_declarator** `i=0`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L267) **update_expression** `++i`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L269) **assignment_expression** `m_iTopWidth = max( m_iTopWidth, m_pWidth[ i ] )`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L269) **call_expression** `max( m_iTopWidth, m_pWidth[ i ] )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L271) **binary_expression** `pi != m_pListPart[ i ].end()`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L271) **call_expression** `m_pListPart[ i ].begin()`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L271) **call_expression** `m_pListPart[ i ].end()`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L271) **for_statement** `for( PART_LIST::iterator pi = m_pListPart[ i ].begin(); pi != m_pListPart[ i ].end(); ++pi )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L271) **init_declarator** `pi = m_pListPart[ i ].begin()`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L271) **update_expression** `++pi`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L273) **if_statement** `if( ( *pi )->m_bCreate )`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L274) **call_expression** `CalcTexData( *pi )`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L278) **assignment_expression** `m_bCreate = FALSE`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L279) **assignment_expression** `m_bCopy = TRUE`

### CTextTexture::CopyTexture — [L282–293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L282-L293)

`VOID CTextTexture::CopyTexture()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L285) **call_expression** `SUCCEEDED( m_pTexture->LockRect( 0, &rect, NULL, 0 ) )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L285) **call_expression** `m_pTexture->LockRect( 0, &rect, NULL, 0 )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L285) **if_statement** `if( SUCCEEDED( m_pTexture->LockRect( 0, &rect, NULL, 0 ) ) )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L287) **call_expression** `memcpy( rect.pBits, m_pTexData, m_dwTexSize )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L288) **call_expression** `FAILED( m_pTexture->UnlockRect( 0 ) )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L288) **call_expression** `m_pTexture->UnlockRect( 0 )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L288) **if_statement** `if( FAILED( m_pTexture->UnlockRect( 0 ) ) )`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L289) **return_statement** `return;`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L292) **assignment_expression** `m_bCopy = FALSE`

### CTextTexture::SetTexture — [L295–299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L295-L299)

`VOID CTextTexture::SetTexture()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L297) **if_statement** `if( m_pd3dDevice )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L298) **call_expression** `m_pd3dDevice->SetTexture( 0, m_pTexture )`

### CTextTexture::SaveTextureToFile — [L301–318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L301-L318)

`VOID CTextTexture::SaveTextureToFile( const TCHAR* pszPath, D3DXIMAGE_FILEFORMAT eType )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L303) **if_statement** `if( !m_pTexture )`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L303) **unary_expression** `!m_pTexture`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L304) **return_statement** `return;`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L306) **init_declarator** `bSave = FALSE`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L307) **binary_expression** `i<m_iLine`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L307) **for_statement** `for( INT i=0; i<m_iLine; ++i )`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L307) **init_declarator** `i=0`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L307) **update_expression** `++i`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L309) **call_expression** `m_pListPart[ i ].empty()`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L309) **if_statement** `if( !m_pListPart[ i ].empty() )`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L309) **unary_expression** `!m_pListPart[ i ].empty()`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L311) **assignment_expression** `bSave = TRUE`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L312) **break_statement** `break;`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L316) **if_statement** `if( bSave )`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L317) **call_expression** `D3DXSaveTextureToFile( pszPath, eType, m_pTexture, NULL )`

## Call-name cross-reference candidates
- [`CalcCreate`](../../../symbols/13.md#sym-13c100a903e8be85d8368406053ed99aa4844017): [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L106)
- [`CalcDelete`](../../../symbols/87.md#sym-877138279a3ab49a39ea98cbe7af9d71c42ba0b7): [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L103)
- [`CalcTexData`](../../../symbols/4c.md#sym-4c398b9d17422aed5c68dd2cd8c2ef1345334f28): [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L274)
- [`CheckTopLength`](../../../symbols/5e.md#sym-5e9a49e3deec4457d3877880948eb57407ea4576): [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L150), [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L207), [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L208)
- [`CopyTexture`](../../../symbols/7a.md#sym-7a9e4a6300442d25da285279d93b5d36bdbade62): [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L109)
- [`CreateCompatibleDC`](../../../symbols/23.md#sym-23b5b23ac173fb6124a8d363ab25b0ca8542ccae): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L78)
- [`CreateDIBSection`](../../../symbols/5c.md#sym-5c4ff1613f732f860680fbc41f0eea93117dd9ac): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L79)
- [`CreateSolidBrush`](../../../symbols/2e.md#sym-2ebe55b10b7afdb6cb2a1106955b0468290e048a): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L85)
- [`D3DXSaveTextureToFile`](../../../symbols/7d.md#sym-7dc305ae6a12e36e7a6aa128a26a6ec8a34211eb): [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L317)
- [`DeleteDC`](../../../symbols/28.md#sym-2895fb6921128ce96af4e78751dd856e84a5c9b2): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L127)
- [`DeleteObject`](../../../symbols/a9.md#sym-a91593f68233e0621ab90da126db0c60e234af92): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L87), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L126)
- [`FAILED`](../../../symbols/8d.md#sym-8d33f3064fd0cf2aaa41f82a9b338d50cbbafde5): [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L288)
- [`FillRect`](../../../symbols/3e.md#sym-3e6845a88325da068c43c84b9f0ee34991c25134): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L86)
- [`GetTextPart`](../../../symbols/51.md#sym-51a93f6ce8055c1c478c339fbe7c503a040a0cda): [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L150), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L157)
- [`LockRect`](../../../symbols/d7.md#sym-d74bd67c4f7117641b42b758b26ceb5588ea3987): [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L285)
- [`MarkLength`](../../../symbols/c3.md#sym-c35af553a873f93004a6d95332293328169e49a9): [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L157), [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L241), [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L242)
- [`SAFE_DELETE_ARRAY`](../../../symbols/28.md#sym-286ad9bf6f23a6016914363c7f6478364ab875e9): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L39), [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L40), [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L44), [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L129), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L130), [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L134)
- [`SAFE_RELEASE`](../../../symbols/ff.md#sym-ff783a204496f5618ae07e8275080ee07c779df2): [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L121)
- [`SUCCEEDED`](../../../symbols/d4.md#sym-d47970f29acc534028ed965087f9a9f21ab1f270): [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L285)
- [`SecureZeroMemory`](../../../symbols/ab.md#sym-abde6995c7abb49ad072c8e4659289dbf7dfabb9): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L68)
- [`SelectObject`](../../../symbols/a1.md#sym-a1febeacddc26412a79f1f9ea7f225f5cf2835f9): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L80), [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L125)
- [`SetBkMode`](../../../symbols/84.md#sym-846036ec3ae1584099a09bf7658222743ce78b3d): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L82)
- [`SetMapMode`](../../../symbols/8f.md#sym-8f800a9b479cd2ef5e5a8a3cf7d3b01553647837): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L81)
- [`SetTexture`](../../../symbols/96.md#sym-965f6c9ad8b9de1a8fdfda44d9fc75bc6ecd7be0): [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L184), [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L298)
- [`UnlockRect`](../../../symbols/fc.md#sym-fc5057b86302865d1512ac935dc7eef52e19a514): [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L288)
- [`begin`](../../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6): [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L165), [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L188), [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L271)
- [`clear`](../../../symbols/16.md#sym-168cbb2ea52b9e34d271accecfa7d7951e948a99): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L43), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L63), [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L133)
- [`empty`](../../../symbols/ad.md#sym-ad87109bfff0765f4dd8cf4943b04d16a4070fea): [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L254), [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L309)
- [`end`](../../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f): [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L166), [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L188), [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L271)
- [`erase`](../../../symbols/f9.md#sym-f9423825bbdc0bb8f4adc5b2b82bf13d7b5a9d50): [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L171)
- [`max`](../../../symbols/07.md#sym-0706025b2bbcec1ed8d64822f4eccd96314938d0): [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L269)
- [`memcpy`](../../../symbols/ff.md#sym-ff9275abd177c4905b017e7c30789c6bd0fddff8): [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L154), [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L161), [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L287)
- [`push_back`](../../../symbols/1f.md#sym-1f89f3103b6ade7028ab38d41f8e2ebe6152f8e0): [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L233)

## Lexical fallback (review macro or parser coverage)
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L144) `BOOL CTextTexture::MarkTextPart( CTextObject* pObject )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L173) `else`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L195) `VOID CTextTexture::CheckTopLength( BOOL& bSucceed, CTextPart* pPart )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L211) `VOID CTextTexture::MarkLength( BOOL& bSucceed, CTextPart* pPart )`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp#L301) `VOID CTextTexture::SaveTextureToFile( const TCHAR* pszPath, D3DXIMAGE_FILEFORMAT eType )`
