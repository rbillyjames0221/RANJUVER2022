# RanSource/Lib_Engine/DxCommon/D3DFontX.cpp

Source: [RanSource/Lib_Engine/DxCommon/D3DFontX.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp)

- Encoding: `cp949`; lines: 639
- Parsed function definitions: 20; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L2) `./D3DFont.h` — relative-casefold: [RanSource/Lib_Engine/DxCommon/d3dfont.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/d3dfont.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L3) `./D3DFontX.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/D3DFontX.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L4) `../TextTexture/TextUtil.h` — relative-exact: [RanSource/Lib_Engine/TextTexture/TextUtil.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L5) `GetWinVer.h` — basename-candidate: [RanSource/Lib_Engine/Utils/GetWinVer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/GetWinVer.h)

## Types, fields, declarations, enumerators and macros
- [L9–10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L9-L10) **preproc_def** `#define new DEBUG_NEW`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L14) **declaration** `const DWORD g_dwExtentFlags = DT_SINGLELINE \| DT_EXPANDTABS \| DT_CALCRECT;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L15) **declaration** `const DWORD g_dwDrawFlags = DT_SINGLELINE \| DT_EXPANDTABS \| DT_NOCLIP;`
- [L17–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L17-L20) **declaration** `const POINT g_ptOffset[ 2 ] = { { 1, 0 }, { 1, 1 } };`
- [L22–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L22-L25) **declaration** `const DWORD g_colorFontDX[ 2 ] = { D3DCOLOR_ARGB( 255, 50, 50, 50 ), D3DCOLOR_ARGB( 255, 10, 10, 10 ) };`
- [L27–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L27-L30) **declaration** `const COLORREF g_colorFontDC[ 3 ] = { RGB( 50, 50, 50 ), RGB( 10, 10, 10 ), RGB( 255, 255, 255 ) };`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L32) **declaration** `const TCHAR g_szNull[ 2 ] = _T( "<string>" );`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L34) **declaration** `const LONG g_lfWeight = FW_NORMAL;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L35) **declaration** `const BYTE g_lfQuality = ANTIALIASED_QUALITY;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L41) **declaration** `const int g_nSungjo = 5;`
- [L42–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L42-L45) **declaration** `static const TCHAR g_szSungjo[ g_nSungjo ] = { 0xcc, 0xd2, 0xde, 0xec, 0xf2 };`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L48) **declaration** `const int g_nExAlphabet = 17;`
- [L49–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L49-L54) **declaration** `static const TCHAR g_szExAlphabet[ g_nExAlphabet ] = { 0xc3, 0xe3, 0xc2, 0xe2, 0xca, 0xea, 0xd4, 0xf4, 0xd5, 0xf5, 0xdd, 0xfd, 0xd0, 0xf0, 0x91, 0x92, 0x85 };`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L57) **declaration** `const int g_nMoum = 24;`
- [L58–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L58-L63) **declaration** `static const TCHAR g_szMoum[ g_nMoum ] = { 0x41, 0x61, 0xc3, 0xe3, 0xc2, 0xe2, 0x45, 0x65, 0xca, 0xea, 0x49, 0x69, 0x4f, 0x6f, 0xd4, 0xf4, 0xd5, 0xf5, 0x55, 0x75, 0xdd, 0xfd, 0x59, 0x79 };`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L66) **declaration** `BOOL CD3DFontX::m_bWindows98 = TRUE;`

## Conditional compilation and directives
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L8) `#ifdef _DEBUG`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L9) `#define new DEBUG_NEW`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L10) `#endif`

## Function list
- [L68–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L68-L85) `CD3DFontX::CD3DFontX( TCHAR* strFontName, DWORD dwHeight, DWORD dwFlags, LANGFLAG emLang ) : m_pd3dDevice( NULL ) , m_iHeightScreen( 0 ) , m_iOutLine( 1 ) , m_pd3dxFont( NULL ) , m_hd3dxDC( NULL ) , m_hDC( NULL ) , m_hFont( NULL ) , m_hFontOld( NULL )` → [`CD3DFontX`](../../../symbols/f0.md#sym-f02bfd005c22e4f7e45eb11503d47c115334056b)
- [L87–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L87-L89) `CD3DFontX::~CD3DFontX()` → [`~CD3DFontX`](../../../symbols/2e.md#sym-2ec273c2c830be18f462f0c649a04570a8a6f970)
- [L91–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L91-L99) `HRESULT CD3DFontX::Create( LPDIRECT3DDEVICEQ pd3dDevice )` → [`Create`](../../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064)
- [L101–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L101-L132) `HRESULT CD3DFontX::InitDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice )` → [`InitDeviceObjects`](../../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757)
- [L134–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L134-L153) `HRESULT CD3DFontX::RestoreDeviceObjects()` → [`RestoreDeviceObjects`](../../../symbols/0c.md#sym-0cbe0b11e58d5adc58dac616a2570e776fb03c48)
- [L155–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L155-L161) `HRESULT CD3DFontX::InvalidateDeviceObjects()` → [`InvalidateDeviceObjects`](../../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb)
- [L163–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L163-L173) `HRESULT CD3DFontX::DeleteDeviceObjects()` → [`DeleteDeviceObjects`](../../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3)
- [L175–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L175-L181) `HRESULT CD3DFontX::CleanUp()` → [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059)
- [L183–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L183-L192) `HRESULT CD3DFontX::DrawText( FLOAT x, FLOAT y, DWORD dwColor, const TCHAR* strText, DWORD dwFlags, BOOL bImmediately )` → [`DrawText`](../../../symbols/a4.md#sym-a477d229f26d02c9303be98474e64b188ad86163)
- [L194–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L194-L245) `HRESULT CD3DFontX::GetTextExtent( const TCHAR* strText, SIZE &Size )` → [`GetTextExtent`](../../../symbols/24.md#sym-24f2749b017ef231c0576d1471a9721784003849)
- [L247–266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L247-L266) `VOID CD3DFontX::ConvWideAndTextExtent( const TCHAR* strText, INT iText, WCHAR* wstrText, INT &iWText, SIZE &Size, BOOL bConv )` → [`ConvWideAndTextExtent`](../../../symbols/ca.md#sym-cad59ef5e338c68a28794227aa297ea6cf869683)
- [L268–293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L268-L293) `VOID CD3DFontX::ConvWideAndTextExtent98( const TCHAR* strText, INT iText, WCHAR* wstrText, INT &iWText, SIZE &Size, BOOL bConv )` → [`ConvWideAndTextExtent98`](../../../symbols/56.md#sym-5673e3255c8db6bb691d248a4b90c7c0ff457047)
- [L295–298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L295-L298) `INT CD3DFontX::GetHeightScreen()` → [`GetHeightScreen`](../../../symbols/28.md#sym-284c622d8545a6b73093d85fc3f1019b3ac877ed)
- [L300–432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L300-L432) `HRESULT CD3DFontX::DrawText( const TCHAR* strText, DWORD dwColor, DWORD dwFlags, FLOAT x, FLOAT y )` → [`DrawText`](../../../symbols/a4.md#sym-a477d229f26d02c9303be98474e64b188ad86163)
- [L434–438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L434-L438) `VOID CD3DFontX::PushText( const TCHAR* strText )` → [`PushText`](../../../symbols/9e.md#sym-9e3eab46c6ce5b210a57330edaf5ca47057e2a91)
- [L440–564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L440-L564) `VOID CD3DFontX::DrawText( const TCHAR* strText, DWORD dwFlags, RECT* rtBound, HDC hDC )` → [`DrawText`](../../../symbols/a4.md#sym-a477d229f26d02c9303be98474e64b188ad86163)
- [L566–606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L566-L606) `VOID CD3DFontX::CheckVietnam( const TCHAR* strText, TCHAR* strNewText )` → [`CheckVietnam`](../../../symbols/3a.md#sym-3ac087c5365197d3ad6f79f1bcc42f2e556db120)
- [L608–617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L608-L617) `BOOL CD3DFontX::CheckCharSunjo( TCHAR chText )` → [`CheckCharSunjo`](../../../symbols/78.md#sym-783012398f07d38602eebb3bb4f62e64ab964f80)
- [L619–628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L619-L628) `BOOL CD3DFontX::CheckCharExAlphabet( TCHAR chText )` → [`CheckCharExAlphabet`](../../../symbols/bc.md#sym-bc655d83165de85feef29185c9ee05fda82f640d)
- [L630–639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L630-L639) `BOOL CD3DFontX::CheckCharMoum( TCHAR chText )` → [`CheckCharMoum`](../../../symbols/e7.md#sym-e75776cef365361ef688ef9a352486fe70a52f34)

### CD3DFontX::CD3DFontX — [L68–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L68-L85)

`CD3DFontX::CD3DFontX( TCHAR* strFontName, DWORD dwHeight, DWORD dwFlags, LANGFLAG emLang ) : m_pd3dDevice( NULL ) , m_iHeightScreen( 0 ) , m_iOutLine( 1 ) , m_pd3dxFont( NULL ) , m_hd3dxDC( NULL ) , m_hDC( NULL ) , m_hFont( NULL ) , m_hFontOld( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L80) **call_expression** `_tcscpy( m_strFontName, strFontName )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L82) **assignment_expression** `m_dwFontHeight = dwHeight`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L83) **assignment_expression** `m_dwFontFlags = dwFlags`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L84) **assignment_expression** `m_emLangFlag = emLang`

### CD3DFontX::~CD3DFontX — [L87–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L87-L89)

`CD3DFontX::~CD3DFontX()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CD3DFontX::Create — [L91–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L91-L99)

`HRESULT CD3DFontX::Create( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L93) **call_expression** `FAILED( InitDeviceObjects( pd3dDevice ) )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L93) **call_expression** `InitDeviceObjects( pd3dDevice )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L93) **if_statement** `if( FAILED( InitDeviceObjects( pd3dDevice ) ) )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L94) **return_statement** `return E_FAIL;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L95) **call_expression** `FAILED( RestoreDeviceObjects() )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L95) **call_expression** `RestoreDeviceObjects()`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L95) **if_statement** `if( FAILED( RestoreDeviceObjects() ) )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L96) **return_statement** `return E_FAIL;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L98) **return_statement** `return S_OK;`

### CD3DFontX::InitDeviceObjects — [L101–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L101-L132)

`HRESULT CD3DFontX::InitDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L103) **assignment_expression** `m_pd3dDevice = pd3dDevice`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L107) **call_expression** `GetWinVer( szWinVer, &nWinVer, szMajorMinorBuild, szServicePack )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L107) **if_statement** `if( GetWinVer( szWinVer, &nWinVer, szMajorMinorBuild, szServicePack ) )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L109) **assignment_expression** `m_bWindows98 = ( nWinVer < WNTFIRST )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L109) **binary_expression** `nWinVer < WNTFIRST`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L110) **if_statement** `if( m_bWindows98 )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L111) **assignment_expression** `m_iOutLine = 0`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L114) **assignment_expression** `m_hDC = CreateCompatibleDC( NULL )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L114) **call_expression** `CreateCompatibleDC( NULL )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L115) **call_expression** `SetMapMode( m_hDC, MM_TEXT )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L117) **assignment_expression** `m_iHeightScreen = -( MulDiv( (INT)m_dwFontHeight, GetDeviceCaps( m_hDC, LOGPIXELSY ), 72 ) )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L117) **call_expression** `GetDeviceCaps( m_hDC, LOGPIXELSY )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L117) **call_expression** `MulDiv( (INT)m_dwFontHeight, GetDeviceCaps( m_hDC, LOGPIXELSY ), 72 )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L117) **cast_expression** `(INT)m_dwFontHeight`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L117) **unary_expression** `-( MulDiv( (INT)m_dwFontHeight, GetDeviceCaps( m_hDC, LOGPIXELSY ), 72 ) )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L120) **call_expression** `SecureZeroMemory( &logFont, sizeof( LOGFONT ) )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L120) **sizeof_expression** `sizeof( LOGFONT )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L121) **assignment_expression** `logFont.lfHeight = m_iHeightScreen`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L122) **assignment_expression** `logFont.lfWeight = g_lfWeight`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L123) **assignment_expression** `logFont.lfQuality = g_lfQuality`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L124) **assignment_expression** `logFont.lfCharSet = nCharSet[ m_emLangFlag ]`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L125) **call_expression** `StringCchCopy( logFont.lfFaceName, LF_FACESIZE, m_strFontName )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L127) **assignment_expression** `m_hFont = CreateFontIndirect( &logFont )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L127) **call_expression** `CreateFontIndirect( &logFont )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L129) **assignment_expression** `m_hFontOld = (HFONT)SelectObject( m_hDC, m_hFont )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L129) **call_expression** `SelectObject( m_hDC, m_hFont )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L129) **cast_expression** `(HFONT)SelectObject( m_hDC, m_hFont )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L131) **return_statement** `return S_OK;`

### CD3DFontX::RestoreDeviceObjects — [L134–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L134-L153)

`HRESULT CD3DFontX::RestoreDeviceObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L137) **call_expression** `SecureZeroMemory( &logFont, sizeof( D3DXFONT_DESC ) )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L137) **sizeof_expression** `sizeof( D3DXFONT_DESC )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L138) **assignment_expression** `logFont.Height = m_iHeightScreen`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L139) **assignment_expression** `logFont.Weight = g_lfWeight`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L140) **assignment_expression** `logFont.Quality = g_lfQuality`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L141) **assignment_expression** `logFont.CharSet = nCharSet[ m_emLangFlag ]`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L142) **assignment_expression** `logFont.MipLevels = 1`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L143) **call_expression** `StringCchCopy( logFont.FaceName, LF_FACESIZE, m_strFontName )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L145) **call_expression** `SAFE_RELEASE( m_pd3dxFont )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L146) **call_expression** `D3DXCreateFontIndirect( m_pd3dDevice, &logFont, &m_pd3dxFont )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L146) **init_declarator** `hr = D3DXCreateFontIndirect( m_pd3dDevice, &logFont, &m_pd3dxFont )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L147) **call_expression** `FAILED(hr)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L147) **if_statement** `if ( FAILED(hr) )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L148) **return_statement** `return hr;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L150) **assignment_expression** `m_hd3dxDC = m_pd3dxFont->GetDC()`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L150) **call_expression** `m_pd3dxFont->GetDC()`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L152) **return_statement** `return S_OK;`

### CD3DFontX::InvalidateDeviceObjects — [L155–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L155-L161)

`HRESULT CD3DFontX::InvalidateDeviceObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L157) **call_expression** `SAFE_RELEASE( m_pd3dxFont )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L158) **assignment_expression** `m_hd3dxDC = NULL`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L160) **return_statement** `return S_OK;`

### CD3DFontX::DeleteDeviceObjects — [L163–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L163-L173)

`HRESULT CD3DFontX::DeleteDeviceObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L165) **call_expression** `SAFE_RELEASE( m_pd3dxFont )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L166) **assignment_expression** `m_hd3dxDC = NULL`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L168) **call_expression** `SelectObject( m_hDC, m_hFontOld )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L169) **call_expression** `DeleteObject( m_hFont )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L170) **call_expression** `DeleteDC( m_hDC )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L172) **return_statement** `return S_OK;`

### CD3DFontX::CleanUp — [L175–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L175-L181)

`HRESULT CD3DFontX::CleanUp()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L177) **call_expression** `InvalidateDeviceObjects()`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L178) **call_expression** `DeleteDeviceObjects()`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L180) **return_statement** `return S_OK;`

### CD3DFontX::DrawText — [L183–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L183-L192)

`HRESULT CD3DFontX::DrawText( FLOAT x, FLOAT y, DWORD dwColor, const TCHAR* strText, DWORD dwFlags, BOOL bImmediately )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L185) **binary_expression** `CTextUtil::m_bUsage == FALSE`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L185) **binary_expression** `bImmediately \|\| CTextUtil::m_bUsage == FALSE`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L185) **if_statement** `if( bImmediately \|\| CTextUtil::m_bUsage == FALSE )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L186) **call_expression** `DrawText( strText, dwColor, dwFlags, x, y )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L186) **return_statement** `return DrawText( strText, dwColor, dwFlags, x, y );`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L188) **binary_expression** `CTextUtil::Get()->DrawText( strText, this, dwColor, x, y ) == FALSE`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L188) **call_expression** `CTextUtil::Get()`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L188) **call_expression** `CTextUtil::Get()->DrawText( strText, this, dwColor, x, y )`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L188) **if_statement** `if( CTextUtil::Get()->DrawText( strText, this, dwColor, x, y ) == FALSE )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L189) **call_expression** `DrawText( strText, dwColor, dwFlags, x, y )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L189) **return_statement** `return DrawText( strText, dwColor, dwFlags, x, y );`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L191) **return_statement** `return S_OK;`

### CD3DFontX::GetTextExtent — [L194–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L194-L245)

`HRESULT CD3DFontX::GetTextExtent( const TCHAR* strText, SIZE &Size )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L196) **binary_expression** `!m_pd3dxFont \|\| !m_hd3dxDC`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L196) **if_statement** `if( !m_pd3dxFont \|\| !m_hd3dxDC )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L196) **unary_expression** `!m_hd3dxDC`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L196) **unary_expression** `!m_pd3dxFont`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L197) **return_statement** `return S_OK;`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L199) **init_declarator** `bUsageCS = m_bUsageCS`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L200) **if_statement** `if( bUsageCS )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L201) **call_expression** `EnterCriticalSection( &m_csLock )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L203) **init_declarator** `iText = 1`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L204) **init_declarator** `bTextNull = TRUE`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L208) **if_statement** `if( strText )`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L210) **assignment_expression** `iText = (INT)_tcslen( strText )`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L210) **call_expression** `_tcslen( strText )`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L210) **cast_expression** `(INT)_tcslen( strText )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L211) **if_statement** `if( iText )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L213) **assignment_expression** `bTextNull = FALSE`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L217) **assignment_expression** `strText = g_szNull`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L218) **assignment_expression** `iText = 1`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L223) **assignment_expression** `strText = g_szNull`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L226) **binary_expression** `iText+2`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L226) **init_declarator** `* pwszTemp = new WCHAR[ iText+2 ]`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L226) **new_expression** `new WCHAR[ iText+2 ]`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L227) **init_declarator** `iWText = 0`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L228) **assignment_expression** `Size.cx = Size.cy = 0`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L228) **assignment_expression** `Size.cy = 0`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L231) **if_statement** `if( m_bWindows98 )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L232) **call_expression** `ConvWideAndTextExtent98( strText, iText, pwszTemp, iWText, Size, FALSE )`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L234) **call_expression** `ConvWideAndTextExtent( strText, iText, pwszTemp, iWText, Size, FALSE )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L236) **call_expression** `SAFE_DELETE_ARRAY( pwszTemp )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L238) **if_statement** `if( bTextNull )`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L239) **assignment_expression** `Size.cx = 0`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L241) **if_statement** `if( bUsageCS )`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L242) **call_expression** `LeaveCriticalSection( &m_csLock )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L244) **return_statement** `return S_OK;`

### CD3DFontX::ConvWideAndTextExtent — [L247–266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L247-L266)

`VOID CD3DFontX::ConvWideAndTextExtent( const TCHAR* strText, INT iText, WCHAR* wstrText, INT &iWText, SIZE &Size, BOOL bConv )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L252) **binary_expression** `iText + 2`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L252) **binary_expression** `sizeof( WCHAR ) * ( iText + 2 )`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L252) **call_expression** `memset( wstrText, 0, sizeof( WCHAR ) * ( iText + 2 ) )`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L252) **sizeof_expression** `sizeof( WCHAR )`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L254) **assignment_expression** `iWText = MultiByteToWideChar( nCodePage[ m_emLangFlag ], 0, strText, iText, wstrText, iText )`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L254) **call_expression** `MultiByteToWideChar( nCodePage[ m_emLangFlag ], 0, strText, iText, wstrText, iText )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L256) **binary_expression** `iWText > 0`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L256) **if_statement** `if( iWText > 0 )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L258) **assignment_expression** `Size.cx = Size.cy = 0`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L258) **assignment_expression** `Size.cy = 0`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L259) **call_expression** `GetTextExtentPoint32W( m_hd3dxDC, wstrText, iWText, &Size )`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L261) **binary_expression** `Size.cx == 0`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L261) **binary_expression** `Size.cx == 0 \|\| Size.cy == 0`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L261) **binary_expression** `Size.cy == 0`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L261) **if_statement** `if( Size.cx == 0 \|\| Size.cy == 0 )`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L263) **call_expression** `ConvWideAndTextExtent98( strText, iText, wstrText, iWText, Size, bConv )`

### CD3DFontX::ConvWideAndTextExtent98 — [L268–293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L268-L293)

`VOID CD3DFontX::ConvWideAndTextExtent98( const TCHAR* strText, INT iText, WCHAR* wstrText, INT &iWText, SIZE &Size, BOOL bConv )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L273) **init_declarator** `szTemp = strText`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L274) **call_expression** `szTemp.Replace( (char)32, (char)105 )`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L274) **cast_expression** `(char)105`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L274) **cast_expression** `(char)32`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L274) **init_declarator** `iResult = szTemp.Replace( (char)32, (char)105 )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L276) **binary_expression** `iText + 2`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L276) **binary_expression** `sizeof( WCHAR ) * ( iText + 2 )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L276) **call_expression** `memset( wstrText, 0, sizeof( WCHAR ) * ( iText + 2 ) )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L276) **sizeof_expression** `sizeof( WCHAR )`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L277) **assignment_expression** `iWText = MultiByteToWideChar( nCodePage[ m_emLangFlag ], 0, szTemp.GetString(), iText, wstrText, iText )`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L277) **call_expression** `MultiByteToWideChar( nCodePage[ m_emLangFlag ], 0, szTemp.GetString(), iText, wstrText, iText )`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L277) **call_expression** `szTemp.GetString()`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L279) **binary_expression** `iWText > 0`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L279) **if_statement** `if( iWText > 0 )`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L281) **init_declarator** `rtCalc = { 0, 0, 0, 0 }`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L282) **call_expression** `m_pd3dxFont->DrawTextW( NULL, wstrText, iWText, &rtCalc, g_dwExtentFlags, 0L )`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L284) **assignment_expression** `Size.cx = rtCalc.right - rtCalc.left`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L284) **binary_expression** `rtCalc.right - rtCalc.left`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L285) **assignment_expression** `Size.cy = rtCalc.bottom - rtCalc.top`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L285) **binary_expression** `rtCalc.bottom - rtCalc.top`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L288) **binary_expression** `bConv && iResult`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L288) **if_statement** `if( bConv && iResult )`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L290) **binary_expression** `iText+2`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L290) **binary_expression** `sizeof( WCHAR ) * ( iText+2 )`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L290) **call_expression** `memset( wstrText, 0, sizeof( WCHAR ) * ( iText+2 ) )`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L290) **sizeof_expression** `sizeof( WCHAR )`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L291) **assignment_expression** `iWText = MultiByteToWideChar( nCodePage[ m_emLangFlag ], 0, strText, iText, wstrText, iText )`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L291) **call_expression** `MultiByteToWideChar( nCodePage[ m_emLangFlag ], 0, strText, iText, wstrText, iText )`

### CD3DFontX::GetHeightScreen — [L295–298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L295-L298)

`INT CD3DFontX::GetHeightScreen()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L297) **binary_expression** `(INT)abs( m_iHeightScreen ) + CTextUtil::m_iSpaceSize`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L297) **call_expression** `(INT)( (INT)abs( m_iHeightScreen ) + CTextUtil::m_iSpaceSize )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L297) **call_expression** `abs( m_iHeightScreen )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L297) **cast_expression** `(INT)abs( m_iHeightScreen )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L297) **return_statement** `return (INT)( (INT)abs( m_iHeightScreen ) + CTextUtil::m_iSpaceSize );`

### CD3DFontX::DrawText — [L300–432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L300-L432)

`HRESULT CD3DFontX::DrawText( const TCHAR* strText, DWORD dwColor, DWORD dwFlags, FLOAT x, FLOAT y )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L302) **binary_expression** `!m_pd3dxFont \|\| !m_hd3dxDC`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L302) **binary_expression** `!m_pd3dxFont \|\| !m_hd3dxDC \|\| !strText`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L302) **if_statement** `if( !m_pd3dxFont \|\| !m_hd3dxDC \|\| !strText )`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L302) **unary_expression** `!m_hd3dxDC`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L302) **unary_expression** `!m_pd3dxFont`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L302) **unary_expression** `!strText`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L303) **return_statement** `return S_OK;`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L305) **call_expression** `_tcslen( strText )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L305) **cast_expression** `(INT)_tcslen( strText )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L305) **init_declarator** `iText = (INT)_tcslen( strText )`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L306) **if_statement** `if( !iText )`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L306) **unary_expression** `!iText`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L307) **return_statement** `return S_OK;`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L310) **init_declarator** `szTemp = strText`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L311) **binary_expression** `szTemp.Replace( (char)32, (char)105 ) == iText`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L311) **call_expression** `szTemp.Replace( (char)32, (char)105 )`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L311) **cast_expression** `(char)105`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L311) **cast_expression** `(char)32`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L311) **if_statement** `if( szTemp.Replace( (char)32, (char)105 ) == iText )`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L312) **return_statement** `return S_OK;`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L314) **init_declarator** `bUsageCS = m_bUsageCS`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L315) **if_statement** `if( bUsageCS )`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L316) **call_expression** `EnterCriticalSection( &m_csLock )`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L318) **binary_expression** `iText+2`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L318) **init_declarator** `* pwszTemp = new WCHAR[ iText+2 ]`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L318) **new_expression** `new WCHAR[ iText+2 ]`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L319) **init_declarator** `iWText = 0`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L320) **init_declarator** `Size = { 0, 0 }`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L322) **init_declarator** `strNewText[MAX_PATH] = {0}`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L323) **call_expression** `_tcscpy( strNewText, strText )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L325) **binary_expression** `m_emLangFlag == VIETNAM`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L325) **if_statement** `if ( m_emLangFlag == VIETNAM )`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L327) **call_expression** `CheckVietnam( strText, strNewText )`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L328) **assignment_expression** `iText = (INT)_tcslen( strNewText )`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L328) **call_expression** `_tcslen( strNewText )`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L328) **cast_expression** `(INT)_tcslen( strNewText )`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L332) **if_statement** `if( m_bWindows98 )`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L333) **call_expression** `ConvWideAndTextExtent98( strNewText, iText, pwszTemp, iWText, Size, TRUE )`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L335) **call_expression** `ConvWideAndTextExtent( strNewText, iText, pwszTemp, iWText, Size, TRUE )`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L338) **binary_expression** `Size.cx == 0`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L338) **binary_expression** `Size.cy == 0`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L338) **binary_expression** `iWText < 1`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L338) **binary_expression** `iWText < 1 \|\| Size.cx == 0`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L338) **binary_expression** `iWText < 1 \|\| Size.cx == 0 \|\| Size.cy == 0`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L338) **if_statement** `if( iWText < 1 \|\| Size.cx == 0 \|\| Size.cy == 0 )`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L340) **call_expression** `SAFE_DELETE_ARRAY( pwszTemp )`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L342) **if_statement** `if( bUsageCS )`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L343) **call_expression** `LeaveCriticalSection( &m_csLock )`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L345) **return_statement** `return S_OK;`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L348) **assignment_expression** `Size.cx += (LONG)x`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L348) **cast_expression** `(LONG)x`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L349) **assignment_expression** `Size.cy += (LONG)y`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L349) **cast_expression** `(LONG)y`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L350) **cast_expression** `(LONG)Size.cx`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L350) **cast_expression** `(LONG)Size.cy`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L350) **cast_expression** `(LONG)x`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L350) **cast_expression** `(LONG)y`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L350) **init_declarator** `rectText = { (LONG)x, (LONG)y, (LONG)Size.cx, (LONG)Size.cy }`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L352) **if_statement** `if( DxFontMan::g_pSprite )`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L353) **call_expression** `DxFontMan::g_pSprite->Begin( D3DXSPRITE_ALPHABLEND )`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L356) **binary_expression** `CTextUtil::m_bUsage && m_iOutLine`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L356) **if_statement** `if( CTextUtil::m_bUsage && m_iOutLine )`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L358) **binary_expression** `m_dwFontFlags & D3DFONT_SHADOW`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L358) **if_statement** `if( m_dwFontFlags & D3DFONT_SHADOW )`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L360) **binary_expression** `lX<=m_iOutLine`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L360) **for_statement** `for( LONG lX=-m_iOutLine; lX<=m_iOutLine; ++lX )`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L360) **init_declarator** `lX=-m_iOutLine`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L360) **unary_expression** `-m_iOutLine`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L360) **update_expression** `++lX`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L362) **binary_expression** `lY<=m_iOutLine`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L362) **for_statement** `for( LONG lY=-m_iOutLine; lY<=m_iOutLine; ++lY )`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L362) **init_declarator** `lY=-m_iOutLine`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L362) **unary_expression** `-m_iOutLine`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L362) **update_expression** `++lY`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L364) **binary_expression** `!lX && !lY`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L364) **if_statement** `if( !lX && !lY )`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L364) **unary_expression** `!lX`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L364) **unary_expression** `!lY`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L365) **continue_statement** `continue;`
- [L367–373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L367-L373) **init_declarator** `rtOutline = { rectText.left + lX, rectText.top + lY, rectText.right + lX, rectText.bottom + lY }`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L369) **binary_expression** `rectText.left + lX`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L370) **binary_expression** `rectText.top + lY`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L371) **binary_expression** `rectText.right + lX`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L372) **binary_expression** `rectText.bottom + lY`
- [L375–383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L375-L383) **call_expression** `m_pd3dxFont->DrawTextW ( DxFontMan::g_pSprite, pwszTemp, iWText, &rtOutline, g_dwDrawFlags, g_colorFontDX[ 1 ] )`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L387) **binary_expression** `m_dwFontFlags & D3DFONT_SHADOW_EX`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L387) **if_statement** `if( m_dwFontFlags & D3DFONT_SHADOW_EX )`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L389) **binary_expression** `i<2`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L389) **for_statement** `for( INT i=0; i<2; ++i )`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L389) **init_declarator** `i=0`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L389) **update_expression** `++i`
- [L391–397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L391-L397) **init_declarator** `rtOutline = { rectText.left + g_ptOffset[ i ].x, rectText.top + g_ptOffset[ i ].y, rectText.right + g_ptOffset[ i ].x, rectText.bottom + g_ptOffset[ i ].y }`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L393) **binary_expression** `rectText.left + g_ptOffset[ i ].x`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L394) **binary_expression** `rectText.top + g_ptOffset[ i ].y`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L395) **binary_expression** `rectText.right + g_ptOffset[ i ].x`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L396) **binary_expression** `rectText.bottom + g_ptOffset[ i ].y`
- [L399–407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L399-L407) **call_expression** `m_pd3dxFont->DrawTextW ( DxFontMan::g_pSprite, pwszTemp, iWText, &rtOutline, g_dwDrawFlags, g_colorFontDX[ 1 ] )`
- [L413–421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L413-L421) **call_expression** `m_pd3dxFont->DrawTextW ( DxFontMan::g_pSprite, pwszTemp, iWText, &rectText, g_dwDrawFlags, dwColor )`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L423) **if_statement** `if( DxFontMan::g_pSprite )`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L424) **call_expression** `DxFontMan::g_pSprite->End()`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L426) **call_expression** `SAFE_DELETE_ARRAY( pwszTemp )`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L428) **if_statement** `if( bUsageCS )`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L429) **call_expression** `LeaveCriticalSection( &m_csLock )`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L431) **return_statement** `return S_OK;`

### CD3DFontX::PushText — [L434–438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L434-L438)

`VOID CD3DFontX::PushText( const TCHAR* strText )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L436) **if_statement** `if( CTextUtil::m_bUsage )`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L437) **call_expression** `CTextUtil::Get()`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L437) **call_expression** `CTextUtil::Get()->PushText( strText, this )`

### CD3DFontX::DrawText — [L440–564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L440-L564)

`VOID CD3DFontX::DrawText( const TCHAR* strText, DWORD dwFlags, RECT* rtBound, HDC hDC )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L442) **binary_expression** `!m_hFont \|\| !hDC`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L442) **if_statement** `if( !m_hFont \|\| !hDC )`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L442) **unary_expression** `!hDC`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L442) **unary_expression** `!m_hFont`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L443) **return_statement** `return;`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L445) **binary_expression** `!strText \|\| !rtBound`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L445) **if_statement** `if( !strText \|\| !rtBound )`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L445) **unary_expression** `!rtBound`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L445) **unary_expression** `!strText`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L446) **return_statement** `return;`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L448) **call_expression** `_tcslen( strText )`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L448) **cast_expression** `(INT)_tcslen( strText )`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L448) **init_declarator** `iText = (INT)_tcslen( strText )`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L449) **if_statement** `if( !iText )`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L449) **unary_expression** `!iText`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L450) **return_statement** `return;`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L453) **binary_expression** `( rtBound->right - rtBound->left <= 0 ) \|\| ( rtBound->bottom - rtBound->top <= 0 )`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L453) **binary_expression** `rtBound->bottom - rtBound->top`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L453) **binary_expression** `rtBound->bottom - rtBound->top <= 0`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L453) **binary_expression** `rtBound->right - rtBound->left`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L453) **binary_expression** `rtBound->right - rtBound->left <= 0`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L453) **if_statement** `if( ( rtBound->right - rtBound->left <= 0 ) \|\| ( rtBound->bottom - rtBound->top <= 0 ) )`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L454) **return_statement** `return;`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L457) **init_declarator** `szTemp = strText`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L458) **binary_expression** `szTemp.Replace( (char)32, (char)105 ) == iText`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L458) **call_expression** `szTemp.Replace( (char)32, (char)105 )`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L458) **cast_expression** `(char)105`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L458) **cast_expression** `(char)32`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L458) **if_statement** `if( szTemp.Replace( (char)32, (char)105 ) == iText )`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L459) **return_statement** `return;`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L461) **init_declarator** `bUsageCS = m_bUsageCS`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L462) **if_statement** `if( bUsageCS )`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L463) **call_expression** `EnterCriticalSection( &m_csLock )`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L465) **binary_expression** `iText + 2`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L465) **init_declarator** `* pwszTemp = new WCHAR[ iText + 2 ]`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L465) **new_expression** `new WCHAR[ iText + 2 ]`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L466) **binary_expression** `iText + 2`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L466) **binary_expression** `sizeof( WCHAR ) * ( iText + 2 )`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L466) **call_expression** `memset( pwszTemp, 0, sizeof( WCHAR ) * ( iText + 2 ) )`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L466) **sizeof_expression** `sizeof( WCHAR )`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L467) **call_expression** `MultiByteToWideChar( nCodePage[ m_emLangFlag ], 0, strText, iText, pwszTemp, iText )`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L467) **init_declarator** `iWText = MultiByteToWideChar( nCodePage[ m_emLangFlag ], 0, strText, iText, pwszTemp, iText )`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L470) **binary_expression** `iWText < 1`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L470) **if_statement** `if( iWText < 1 )`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L472) **call_expression** `SAFE_DELETE_ARRAY( pwszTemp )`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L474) **if_statement** `if( bUsageCS )`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L475) **call_expression** `LeaveCriticalSection( &m_csLock )`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L477) **return_statement** `return;`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L480) **call_expression** `SelectObject( hDC, m_hFont )`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L480) **cast_expression** `(HFONT)SelectObject( hDC, m_hFont )`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L480) **init_declarator** `hFontOld = (HFONT)SelectObject( hDC, m_hFont )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L483) **binary_expression** `dwFlags & EM_DC_OUTLINE`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L483) **binary_expression** `m_iOutLine && ( dwFlags & EM_DC_OUTLINE )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L483) **if_statement** `if( m_iOutLine && ( dwFlags & EM_DC_OUTLINE ) )`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L485) **call_expression** `SetTextColor( hDC, g_colorFontDC[ 1 ] )`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L487) **binary_expression** `m_dwFontFlags & D3DFONT_SHADOW`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L487) **if_statement** `if( m_dwFontFlags & D3DFONT_SHADOW )`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L489) **binary_expression** `lX<=m_iOutLine`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L489) **for_statement** `for( LONG lX=-m_iOutLine; lX<=m_iOutLine; ++lX )`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L489) **init_declarator** `lX=-m_iOutLine`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L489) **unary_expression** `-m_iOutLine`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L489) **update_expression** `++lX`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L491) **binary_expression** `lY<=m_iOutLine`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L491) **for_statement** `for( LONG lY=-m_iOutLine; lY<=m_iOutLine; ++lY )`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L491) **init_declarator** `lY=-m_iOutLine`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L491) **unary_expression** `-m_iOutLine`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L491) **update_expression** `++lY`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L493) **binary_expression** `!lX && !lY`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L493) **if_statement** `if( !lX && !lY )`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L493) **unary_expression** `!lX`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L493) **unary_expression** `!lY`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L494) **continue_statement** `continue;`
- [L496–500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L496-L500) **init_declarator** `ptTemp = { rtBound->left + lX, rtBound->top + lY }`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L498) **binary_expression** `rtBound->left + lX`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L499) **binary_expression** `rtBound->top + lY`
- [L502–512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L502-L512) **call_expression** `ExtTextOutW ( hDC, ptTemp.x, ptTemp.y, ETO_OPAQUE, NULL, pwszTemp, iWText, NULL )`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L516) **binary_expression** `m_dwFontFlags & D3DFONT_SHADOW_EX`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L516) **if_statement** `if( m_dwFontFlags & D3DFONT_SHADOW_EX )`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L518) **binary_expression** `i<2`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L518) **for_statement** `for( INT i=0; i<2; ++i )`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L518) **init_declarator** `i=0`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L518) **update_expression** `++i`
- [L520–524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L520-L524) **init_declarator** `ptTemp = { rtBound->left + g_ptOffset[ i ].x, rtBound->top + g_ptOffset[ i ].y }`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L522) **binary_expression** `rtBound->left + g_ptOffset[ i ].x`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L523) **binary_expression** `rtBound->top + g_ptOffset[ i ].y`
- [L526–536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L526-L536) **call_expression** `ExtTextOutW ( hDC, ptTemp.x, ptTemp.y, ETO_OPAQUE, NULL, pwszTemp, iWText, NULL )`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L542) **binary_expression** `dwFlags & EM_DC_TEXT`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L542) **if_statement** `if( dwFlags & EM_DC_TEXT )`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L544) **call_expression** `SetTextColor( hDC, g_colorFontDC[ 2 ] )`
- [L545–555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L545-L555) **call_expression** `ExtTextOutW ( hDC, rtBound->left, rtBound->top, ETO_OPAQUE, NULL, pwszTemp, iWText, NULL )`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L558) **call_expression** `SelectObject( hDC, hFontOld )`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L560) **call_expression** `SAFE_DELETE_ARRAY( pwszTemp )`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L562) **if_statement** `if( bUsageCS )`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L563) **call_expression** `LeaveCriticalSection( &m_csLock )`

### CD3DFontX::CheckVietnam — [L566–606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L566-L606)

`VOID CD3DFontX::CheckVietnam( const TCHAR* strText, TCHAR* strNewText )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L568) **init_declarator** `nCurrent = 0`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L569) **init_declarator** `chBefore = "<string>"`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L571) **call_expression** `_tcslen( strText )`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L571) **init_declarator** `size = _tcslen( strText )`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L572) **binary_expression** `size < 1`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L572) **if_statement** `if( size < 1 )`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L573) **return_statement** `return;`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L575) **binary_expression** `i < size`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L575) **for_statement** `for ( INT i = 0; i < size; ++i )`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L575) **init_declarator** `i = 0`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L575) **update_expression** `++i`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L577) **binary_expression** `CheckCharSunjo( strText[ i ] ) && !CheckCharMoum( chBefore )`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L577) **call_expression** `CheckCharMoum( chBefore )`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L577) **call_expression** `CheckCharSunjo( strText[ i ] )`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L577) **if_statement** `if ( CheckCharSunjo( strText[ i ] ) && !CheckCharMoum( chBefore ) )`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L577) **unary_expression** `!CheckCharMoum( chBefore )`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L580) **continue_statement** `continue;`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L583) **assignment_expression** `chBefore = strText[ i ]`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L584) **assignment_expression** `strNewText[ nCurrent ] = strText[ i ]`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L585) **update_expression** `++nCurrent`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L587) **assignment_expression** `strNewText[ nCurrent ] = _T("<string>")`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L587) **call_expression** `_T("<string>")`

### CD3DFontX::CheckCharSunjo — [L608–617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L608-L617)

`BOOL CD3DFontX::CheckCharSunjo( TCHAR chText )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L610) **binary_expression** `i < g_nSungjo`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L610) **for_statement** `for ( int i = 0; i < g_nSungjo; ++i )`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L610) **init_declarator** `i = 0`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L610) **update_expression** `++i`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L612) **binary_expression** `chText == g_szSungjo[ i ]`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L612) **if_statement** `if ( chText == g_szSungjo[ i ] )`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L613) **return_statement** `return true;`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L616) **return_statement** `return false;`

### CD3DFontX::CheckCharExAlphabet — [L619–628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L619-L628)

`BOOL CD3DFontX::CheckCharExAlphabet( TCHAR chText )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L621) **binary_expression** `i < g_nExAlphabet`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L621) **for_statement** `for ( int i = 0; i < g_nExAlphabet; ++i )`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L621) **init_declarator** `i = 0`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L621) **update_expression** `++i`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L623) **binary_expression** `chText == g_szExAlphabet[ i ]`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L623) **if_statement** `if ( chText == g_szExAlphabet[ i ] )`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L624) **return_statement** `return true;`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L627) **return_statement** `return false;`

### CD3DFontX::CheckCharMoum — [L630–639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L630-L639)

`BOOL CD3DFontX::CheckCharMoum( TCHAR chText )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L632) **binary_expression** `i < g_nMoum`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L632) **for_statement** `for ( int i = 0; i < g_nMoum; ++i )`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L632) **init_declarator** `i = 0`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L632) **update_expression** `++i`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L634) **binary_expression** `chText == g_szMoum[ i ]`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L634) **if_statement** `if ( chText == g_szMoum[ i ] )`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L635) **return_statement** `return true;`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L638) **return_statement** `return false;`

## Global, member initializer and inline expression evidence
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L14) **binary_expression** `DT_SINGLELINE \| DT_EXPANDTABS`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L14) **binary_expression** `DT_SINGLELINE \| DT_EXPANDTABS \| DT_CALCRECT`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L14) **init_declarator** `g_dwExtentFlags = DT_SINGLELINE \| DT_EXPANDTABS \| DT_CALCRECT`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L15) **binary_expression** `DT_SINGLELINE \| DT_EXPANDTABS`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L15) **binary_expression** `DT_SINGLELINE \| DT_EXPANDTABS \| DT_NOCLIP`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L15) **init_declarator** `g_dwDrawFlags = DT_SINGLELINE \| DT_EXPANDTABS \| DT_NOCLIP`
- [L17–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L17-L20) **init_declarator** `g_ptOffset[ 2 ] = { { 1, 0 }, { 1, 1 } }`
- [L22–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L22-L25) **init_declarator** `g_colorFontDX[ 2 ] = { D3DCOLOR_ARGB( 255, 50, 50, 50 ), D3DCOLOR_ARGB( 255, 10, 10, 10 ) }`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L24) **call_expression** `D3DCOLOR_ARGB( 255, 10, 10, 10 )`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L24) **call_expression** `D3DCOLOR_ARGB( 255, 50, 50, 50 )`
- [L27–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L27-L30) **init_declarator** `g_colorFontDC[ 3 ] = { RGB( 50, 50, 50 ), RGB( 10, 10, 10 ), RGB( 255, 255, 255 ) }`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L29) **call_expression** `RGB( 10, 10, 10 )`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L29) **call_expression** `RGB( 255, 255, 255 )`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L29) **call_expression** `RGB( 50, 50, 50 )`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L32) **call_expression** `_T( "<string>" )`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L32) **init_declarator** `g_szNull[ 2 ] = _T( "<string>" )`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L34) **init_declarator** `g_lfWeight = FW_NORMAL`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L35) **init_declarator** `g_lfQuality = ANTIALIASED_QUALITY`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L41) **init_declarator** `g_nSungjo = 5`
- [L42–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L42-L45) **init_declarator** `g_szSungjo[ g_nSungjo ] = { 0xcc, 0xd2, 0xde, 0xec, 0xf2 }`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L48) **init_declarator** `g_nExAlphabet = 17`
- [L49–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L49-L54) **init_declarator** `g_szExAlphabet[ g_nExAlphabet ] = { 0xc3, 0xe3, 0xc2, 0xe2, 0xca, 0xea, 0xd4, 0xf4, 0xd5, 0xf5, 0xdd, 0xfd, 0xd0, 0xf0, 0x91, 0x92, 0x85 }`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L57) **init_declarator** `g_nMoum = 24`
- [L58–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L58-L63) **init_declarator** `g_szMoum[ g_nMoum ] = { 0x41, 0x61, 0xc3, 0xe3, 0xc2, 0xe2, 0x45, 0x65, 0xca, 0xea, 0x49, 0x69, 0x4f, 0x6f, 0xd4, 0xf4, 0xd5, 0xf5, 0x55, 0x75, 0xdd, 0xfd, 0x59, 0x79 }`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L66) **init_declarator** `CD3DFontX::m_bWindows98 = TRUE`

## Call-name cross-reference candidates
- [`Begin`](../../../symbols/c3.md#sym-c3651ab2341efb9dcb0bcf24d1dfb1787e75386b): [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L353)
- [`CheckCharMoum`](../../../symbols/e7.md#sym-e75776cef365361ef688ef9a352486fe70a52f34): [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L577)
- [`CheckCharSunjo`](../../../symbols/78.md#sym-783012398f07d38602eebb3bb4f62e64ab964f80): [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L577)
- [`CheckVietnam`](../../../symbols/3a.md#sym-3ac087c5365197d3ad6f79f1bcc42f2e556db120): [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L327)
- [`ConvWideAndTextExtent`](../../../symbols/ca.md#sym-cad59ef5e338c68a28794227aa297ea6cf869683): [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L234), [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L335)
- [`ConvWideAndTextExtent98`](../../../symbols/56.md#sym-5673e3255c8db6bb691d248a4b90c7c0ff457047): [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L232), [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L263), [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L333)
- [`CreateCompatibleDC`](../../../symbols/23.md#sym-23b5b23ac173fb6124a8d363ab25b0ca8542ccae): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L114)
- [`CreateFontIndirect`](../../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L127)
- [`D3DCOLOR_ARGB`](../../../symbols/07.md#sym-071b1627084a8bf38d0598ae54f8db3d8e3ac176): [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L24)
- [`D3DXCreateFontIndirect`](../../../symbols/35.md#sym-3547fcf29c9aa17bbfc9886fac3120b0c2d9e8b1): [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L146)
- [`DeleteDC`](../../../symbols/28.md#sym-2895fb6921128ce96af4e78751dd856e84a5c9b2): [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L170)
- [`DeleteDeviceObjects`](../../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3): [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L178)
- [`DeleteObject`](../../../symbols/a9.md#sym-a91593f68233e0621ab90da126db0c60e234af92): [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L169)
- [`DrawText`](../../../symbols/a4.md#sym-a477d229f26d02c9303be98474e64b188ad86163): [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L186), [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L188), [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L189)
- [`DrawTextW`](../../../symbols/73.md#sym-738932332afbb186031f595fb62b086d4af5c423): [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L282), [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L375), [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L399), [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L413)
- [`End`](../../../symbols/a2.md#sym-a2bb9d34b8a1a79665858d354585cf147e0dee4e): [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L424)
- [`EnterCriticalSection`](../../../symbols/ee.md#sym-ee988a94ce06a903a7e15fdcee158be2b72bdbd0): [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L201), [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L316), [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L463)
- [`ExtTextOutW`](../../../symbols/c4.md#sym-c47fc5a15de0ec4ebab1673eaf523390ebab4e07): [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L502), [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L526), [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L545)
- [`FAILED`](../../../symbols/8d.md#sym-8d33f3064fd0cf2aaa41f82a9b338d50cbbafde5): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L93), [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L95), [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L147)
- [`Get`](../../../symbols/bf.md#sym-bfffd736cddd08a4eee689949c3399cb61da773b): [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L188), [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L437)
- [`GetDC`](../../../symbols/ec.md#sym-ec6b18272d100c2c9393e38b888d139e0d1f66a6): [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L150)
- [`GetDeviceCaps`](../../../symbols/38.md#sym-38ce3910f21841ad045470d0e4e0c126cb65c5f1): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L117)
- [`GetString`](../../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L277)
- [`GetTextExtentPoint32W`](../../../symbols/bf.md#sym-bf1d90d2ca906ec2dd541eff16db5998f91f4395): [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L259)
- [`GetWinVer`](../../../symbols/b5.md#sym-b58393ad2f6b7ebcd994732a8be0b2ed1a50f33d): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L107)
- [`INT`](../../../symbols/79.md#sym-793985cddb68d46ef51b688aecf85864c9e06813): [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L297)
- [`InitDeviceObjects`](../../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L93)
- [`InvalidateDeviceObjects`](../../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb): [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L177)
- [`LeaveCriticalSection`](../../../symbols/26.md#sym-262a4d36379fa349b233efe075332b0a78a9ed05): [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L242), [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L343), [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L429), [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L475), [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L563)
- [`MulDiv`](../../../symbols/44.md#sym-449caa17e7f0c2db3b64fc25e34ea000c963072d): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L117)
- [`MultiByteToWideChar`](../../../symbols/52.md#sym-521b4d34287cd8038dacba8301501692a37c7278): [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L254), [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L277), [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L291), [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L467)
- [`PushText`](../../../symbols/9e.md#sym-9e3eab46c6ce5b210a57330edaf5ca47057e2a91): [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L437)
- [`RGB`](../../../symbols/df.md#sym-df447551b3bb65ff6caf663b288904709cbe550e): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L29)
- [`Replace`](../../../symbols/a7.md#sym-a7cf7b25a703b308887c7f1d100c4326ef20ac46): [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L274), [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L311), [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L458)
- [`RestoreDeviceObjects`](../../../symbols/0c.md#sym-0cbe0b11e58d5adc58dac616a2570e776fb03c48): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L95)
- [`SAFE_DELETE_ARRAY`](../../../symbols/28.md#sym-286ad9bf6f23a6016914363c7f6478364ab875e9): [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L236), [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L340), [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L426), [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L472), [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L560)
- [`SAFE_RELEASE`](../../../symbols/ff.md#sym-ff783a204496f5618ae07e8275080ee07c779df2): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L145), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L157), [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L165)
- [`SecureZeroMemory`](../../../symbols/ab.md#sym-abde6995c7abb49ad072c8e4659289dbf7dfabb9): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L120), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L137)
- [`SelectObject`](../../../symbols/a1.md#sym-a1febeacddc26412a79f1f9ea7f225f5cf2835f9): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L129), [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L168), [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L480), [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L558)
- [`SetMapMode`](../../../symbols/8f.md#sym-8f800a9b479cd2ef5e5a8a3cf7d3b01553647837): [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L115)
- [`SetTextColor`](../../../symbols/5c.md#sym-5cfe04ca3c9cfc2f93b6ed6fe29af49d7e630c53): [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L485), [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L544)
- [`StringCchCopy`](../../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L125), [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L143)
- [`_T`](../../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L32), [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L587)
- [`_tcscpy`](../../../symbols/5f.md#sym-5fa71536d517bcefdcb02c1fdf23f89dc912d81a): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L80), [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L323)
- [`_tcslen`](../../../symbols/34.md#sym-34a2517e6dd24e3885de3a7ea3e52c73651e95ab): [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L210), [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L305), [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L328), [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L448), [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L571)
- [`abs`](../../../symbols/82.md#sym-82451b41fd7878180b6aa2b54e369cbec4e8032c): [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L297)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L252), [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L276), [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L290), [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L466)

## Lexical fallback (review macro or parser coverage)
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L68) `CD3DFontX::CD3DFontX( TCHAR* strFontName, DWORD dwHeight, DWORD dwFlags, LANGFLAG emLang )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L183) `HRESULT CD3DFontX::DrawText( FLOAT x, FLOAT y, DWORD dwColor, const TCHAR* strText, DWORD dwFlags, BOOL bImmediately )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L194) `HRESULT CD3DFontX::GetTextExtent( const TCHAR* strText, SIZE &Size )`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L215) `else`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L221) `else`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L233) `else`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L247) `VOID CD3DFontX::ConvWideAndTextExtent( const TCHAR* strText, INT iText, WCHAR* wstrText, INT &iWText, SIZE &Size, BOOL bConv )`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L268) `VOID CD3DFontX::ConvWideAndTextExtent98( const TCHAR* strText, INT iText, WCHAR* wstrText, INT &iWText, SIZE &Size, BOOL bConv )`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L300) `HRESULT CD3DFontX::DrawText( const TCHAR* strText, DWORD dwColor, DWORD dwFlags, FLOAT x, FLOAT y )`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L334) `else`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L434) `VOID CD3DFontX::PushText( const TCHAR* strText )`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L440) `VOID CD3DFontX::DrawText( const TCHAR* strText, DWORD dwFlags, RECT* rtBound, HDC hDC )`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp#L566) `VOID CD3DFontX::CheckVietnam( const TCHAR* strText, TCHAR* strNewText )`
