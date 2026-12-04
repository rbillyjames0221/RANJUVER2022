# RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp

Source: [RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp)

- Encoding: `utf-8-sig`; lines: 233
- Parsed function definitions: 22; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L1) `StdAfx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L2) `BasicVarTextBoxItemLink.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L4) `BasicTextBox.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/BasicTextBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBox.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L5) `BasicButton.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/BasicButton.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicButton.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L6) `BasicLineBoxEx.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/BasicLineBoxEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicLineBoxEx.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L7) `../Lib_Engine/DxCommon/DxFontMan.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxFontMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxFontMan.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L8) `../Lib_Engine/GUInterface/UIDebugSet.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/UIDebugSet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDebugSet.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L9) `UITextControl.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/UITextControl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UITextControl.h)

## Types, fields, declarations, enumerators and macros
- [L13–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L13-L14) **preproc_def** `#define new DEBUG_NEW`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L16) **declaration** `const float CBasicVarTextBoxItemLink::fMOUSEPOINT_GAP = 20.0f;`

## Conditional compilation and directives
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L12) `#ifdef _DEBUG`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L13) `#define new DEBUG_NEW`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L14) `#endif`

## Function list
- [L18–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L18-L27) `CBasicVarTextBoxItemLink::CBasicVarTextBoxItemLink () : m_pTextBox ( NULL ), m_pLineBox ( NULL ), m_pFont ( NULL ), m_pSelfDummy ( NULL ), m_pCloseButton ( NULL ), m_vMousePointGap (fMOUSEPOINT_GAP,fMOUSEPOINT_GAP), m_bBLOCK_MOUSETRACKING ( false )` → [`CBasicVarTextBoxItemLink`](../../../symbols/7f.md#sym-7f5b2126f1f30a89bef13aa241a5016d2c7715c4)
- [L29–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L29-L31) `CBasicVarTextBoxItemLink::~CBasicVarTextBoxItemLink ()` → [`~CBasicVarTextBoxItemLink`](../../../symbols/2d.md#sym-2de5031b83f86c200d0b36d562fac84a6cf2ed4f)
- [L33–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L33-L64) `void CBasicVarTextBoxItemLink::CreateSubControl ()` → [`CreateSubControl`](../../../symbols/47.md#sym-47e09c42ed3fd37f8c3b0688301a5947c34d8786)
- [L66–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L66-L69) `void CBasicVarTextBoxItemLink::SetTextAlign ( int nALIGN )` → [`SetTextAlign`](../../../symbols/21.md#sym-210c907696829595b888e0378c687aae16565791)
- [L71–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L71-L74) `void CBasicVarTextBoxItemLink::ClearText ()` → [`ClearText`](../../../symbols/c7.md#sym-c7e09276908771fb290e463c089aead2fcaf86d7)
- [L76–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L76-L81) `int CBasicVarTextBoxItemLink::AddTextNoSplit ( CString strText, D3DCOLOR dwColor )` → [`AddTextNoSplit`](../../../symbols/53.md#sym-5397817c3930011ff1b74205f365d8a4f03168c1)
- [L83–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L83-L88) `int CBasicVarTextBoxItemLink::SetTextNoSplit ( CString strText, D3DCOLOR dwColor )` → [`SetTextNoSplit`](../../../symbols/b7.md#sym-b7260b0f70f0db99975ae049a0832748370c3b74)
- [L90–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L90-L93) `void CBasicVarTextBoxItemLink::SetText( CString strText, D3DCOLOR dwColor )` → [`SetText`](../../../symbols/99.md#sym-99d8ecfa8624c7ffb2af1de18c61f71cfdf4423a)
- [L95–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L95-L98) `void CBasicVarTextBoxItemLink::AddString ( int nIndex, const CString& strText, const D3DCOLOR& dwColor )` → [`AddString`](../../../symbols/af.md#sym-af49a03c2b7065f85bbb5ebbb24d094c86351f23)
- [L100–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L100-L105) `int CBasicVarTextBoxItemLink::AddText ( CString strText, D3DCOLOR dwColor )` → [`AddText`](../../../symbols/6b.md#sym-6b4dfea298251b51980053cfb02582f522349313)
- [L107–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L107-L110) `void CBasicVarTextBoxItemLink::SetUseOverColor ( bool bUseColor )` → [`SetUseOverColor`](../../../symbols/3b.md#sym-3bbc1c067e80e1c12a46bc3c59e78b82fde4c2a8)
- [L112–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L112-L116) `void CBasicVarTextBoxItemLink::SetOverColor ( const D3DCOLOR& dwColor )` → [`SetOverColor`](../../../symbols/42.md#sym-42ff476de1a73019a549d24453d35c2c78caee50)
- [L118–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L118-L150) `void CBasicVarTextBoxItemLink::RePosControl ( int x, int y )` → [`RePosControl`](../../../symbols/69.md#sym-697dc40651206bcece3c8554f451515ff1f4b6af)
- [L152–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L152-L160) `void CBasicVarTextBoxItemLink::Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl )` → [`Update`](../../../symbols/fb.md#sym-fb91e24fa52d8d2b32937bf04d843f730319a902)
- [L162–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L162-L181) `void CBasicVarTextBoxItemLink::TranslateUIMessage ( UIGUID ControlID, DWORD dwMsg )` → [`TranslateUIMessage`](../../../symbols/22.md#sym-2278064f72fe141298bd46e24104ff55f181c2b4)
- [L183–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L183-L186) `void CBasicVarTextBoxItemLink::SetMousePointGap ( D3DXVECTOR2 vGap )` → [`SetMousePointGap`](../../../symbols/02.md#sym-02fe7c05d949d88684274af451a3eb2096037f27)
- [L188–195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L188-L195) `float CBasicVarTextBoxItemLink::GetLongestLine ()` → [`GetLongestLine`](../../../symbols/52.md#sym-527e3a97173eaeeac487c5209ddde9390a61bc2a)
- [L197–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L197-L212) `void CBasicVarTextBoxItemLink::AddTextLongestLineSplit ( CString strText, D3DCOLOR dwColor )` → [`AddTextLongestLineSplit`](../../../symbols/81.md#sym-815c8c43939002d475021b0c3c10cc0f94bc4953)
- [L214–217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L214-L217) `int CBasicVarTextBoxItemLink::GetCount ()` → [`GetCount`](../../../symbols/81.md#sym-815299f7f5ebb4caa67d646212dcf8f0612c1862)
- [L219–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L219-L222) `void CBasicVarTextBoxItemLink::SetLineInterval ( const float fLineInterval )` → [`SetLineInterval`](../../../symbols/96.md#sym-9602868df1233de12a6bc3a50cd52a1cf924a125)
- [L224–227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L224-L227) `void CBasicVarTextBoxItemLink::SetBlockMouseTracking ( bool bBlock )` → [`SetBlockMouseTracking`](../../../symbols/9a.md#sym-9aa6909f0b76f2a135712985edc1cfd870bc3c88)
- [L229–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L229-L233) `void CBasicVarTextBoxItemLink::ShowCloseButton( bool bSHOW )` → [`ShowCloseButton`](../../../symbols/64.md#sym-64ae19012c1d71db9f1d5d098fb6c3577d000f9b)

### CBasicVarTextBoxItemLink::CBasicVarTextBoxItemLink — [L18–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L18-L27)

`CBasicVarTextBoxItemLink::CBasicVarTextBoxItemLink () : m_pTextBox ( NULL ), m_pLineBox ( NULL ), m_pFont ( NULL ), m_pSelfDummy ( NULL ), m_pCloseButton ( NULL ), m_vMousePointGap (fMOUSEPOINT_GAP,fMOUSEPOINT_GAP), m_bBLOCK_MOUSETRACKING ( false )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CBasicVarTextBoxItemLink::~CBasicVarTextBoxItemLink — [L29–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L29-L31)

`CBasicVarTextBoxItemLink::~CBasicVarTextBoxItemLink ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CBasicVarTextBoxItemLink::CreateSubControl — [L33–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L33-L64)

`void CBasicVarTextBoxItemLink::CreateSubControl ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L35) **assignment_expression** `m_pFont = DxFontMan::GetInstance().LoadDxFont ( _DEFAULT_FONT, 9, _DEFAULT_FONT_FLAG )`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L35) **call_expression** `DxFontMan::GetInstance()`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L35) **call_expression** `DxFontMan::GetInstance().LoadDxFont ( _DEFAULT_FONT, 9, _DEFAULT_FONT_FLAG )`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L37) **init_declarator** `* pLineBox = new CBasicLineBoxEx`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L37) **new_expression** `new CBasicLineBoxEx`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L38) **binary_expression** `UI_FLAG_XSIZE \| UI_FLAG_YSIZE`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L38) **call_expression** `pLineBox->CreateSub ( this, "<string>", UI_FLAG_XSIZE \| UI_FLAG_YSIZE )`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L39) **call_expression** `pLineBox->CreateBaseBoxVarTextBox ( "<string>" )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L40) **call_expression** `pLineBox->SetNoUpdate ( true )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L41) **call_expression** `RegisterControl ( pLineBox )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L42) **assignment_expression** `m_pLineBox = pLineBox`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L44) **init_declarator** `* pSelfDummy = new CUIControl`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L44) **new_expression** `new CUIControl`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L45) **call_expression** `pSelfDummy->CreateSub ( this, "<string>" )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L46) **call_expression** `pSelfDummy->SetVisibleSingle ( FALSE )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L47) **call_expression** `RegisterControl ( pSelfDummy )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L48) **assignment_expression** `m_pSelfDummy = pSelfDummy`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L50) **init_declarator** `* pTextBox = new CBasicTextBox`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L50) **new_expression** `new CBasicTextBox`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L51) **binary_expression** `UI_FLAG_XSIZE \| UI_FLAG_YSIZE`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L51) **call_expression** `pTextBox->CreateSub ( this, "<string>", UI_FLAG_XSIZE \| UI_FLAG_YSIZE )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L52) **call_expression** `pTextBox->SetFont ( m_pFont )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L53) **call_expression** `pTextBox->SetTextAlign ( TEXT_ALIGN_CENTER_X )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L54) **call_expression** `pTextBox->SetNoUpdate ( true )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L55) **call_expression** `RegisterControl ( pTextBox )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L56) **assignment_expression** `m_pTextBox = pTextBox`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L58) **assignment_expression** `m_pCloseButton = new CBasicButton`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L58) **new_expression** `new CBasicButton`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L59) **call_expression** `m_pCloseButton->CreateSub ( this, "<string>" , UI_FLAG_DEFAULT, BUTTON_CLOSE )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L60) **call_expression** `m_pCloseButton->CreateFlip ( "<string>", CBasicButton::CLICK_FLIP )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L61) **call_expression** `m_pCloseButton->CreateMouseOver( "<string>" )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L62) **call_expression** `m_pCloseButton->SetVisibleSingle ( FALSE )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L63) **call_expression** `RegisterControl ( m_pCloseButton )`

### CBasicVarTextBoxItemLink::SetTextAlign — [L66–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L66-L69)

`void CBasicVarTextBoxItemLink::SetTextAlign ( int nALIGN )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L68) **call_expression** `m_pTextBox->SetTextAlign ( nALIGN )`

### CBasicVarTextBoxItemLink::ClearText — [L71–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L71-L74)

`void CBasicVarTextBoxItemLink::ClearText ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L73) **call_expression** `m_pTextBox->ClearText ()`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L73) **if_statement** `if ( m_pTextBox )`

### CBasicVarTextBoxItemLink::AddTextNoSplit — [L76–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L76-L81)

`int CBasicVarTextBoxItemLink::AddTextNoSplit ( CString strText, D3DCOLOR dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L78) **call_expression** `m_pTextBox->AddTextNoSplit ( strText, dwColor )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L78) **if_statement** `if ( m_pTextBox )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L78) **return_statement** `return m_pTextBox->AddTextNoSplit ( strText, dwColor );`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L80) **return_statement** `return -1;`

### CBasicVarTextBoxItemLink::SetTextNoSplit — [L83–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L83-L88)

`int CBasicVarTextBoxItemLink::SetTextNoSplit ( CString strText, D3DCOLOR dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L85) **call_expression** `m_pTextBox->SetTextNoSplit ( strText, dwColor )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L85) **if_statement** `if ( m_pTextBox )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L85) **return_statement** `return m_pTextBox->SetTextNoSplit ( strText, dwColor );`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L87) **return_statement** `return -1;`

### CBasicVarTextBoxItemLink::SetText — [L90–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L90-L93)

`void CBasicVarTextBoxItemLink::SetText( CString strText, D3DCOLOR dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L92) **call_expression** `m_pTextBox->SetText( strText, dwColor )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L92) **if_statement** `if ( m_pTextBox )`

### CBasicVarTextBoxItemLink::AddString — [L95–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L95-L98)

`void CBasicVarTextBoxItemLink::AddString ( int nIndex, const CString& strText, const D3DCOLOR& dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L97) **call_expression** `m_pTextBox->AddString ( nIndex, strText, dwColor )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L97) **if_statement** `if ( m_pTextBox )`

### CBasicVarTextBoxItemLink::AddText — [L100–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L100-L105)

`int CBasicVarTextBoxItemLink::AddText ( CString strText, D3DCOLOR dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L102) **call_expression** `m_pTextBox->AddText ( strText, dwColor )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L102) **if_statement** `if ( m_pTextBox )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L102) **return_statement** `return m_pTextBox->AddText ( strText, dwColor );`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L104) **return_statement** `return -1;`

### CBasicVarTextBoxItemLink::SetUseOverColor — [L107–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L107-L110)

`void CBasicVarTextBoxItemLink::SetUseOverColor ( bool bUseColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L109) **call_expression** `m_pTextBox->SetUseOverColor ( (bUseColor)?TRUE:FALSE )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L109) **conditional_expression** `(bUseColor)?TRUE:FALSE`

### CBasicVarTextBoxItemLink::SetOverColor — [L112–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L112-L116)

`void CBasicVarTextBoxItemLink::SetOverColor ( const D3DCOLOR& dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L114) **binary_expression** `m_pTextBox->GetCount () - 1`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L114) **call_expression** `m_pTextBox->GetCount ()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L114) **init_declarator** `nIndex = m_pTextBox->GetCount () - 1`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L115) **call_expression** `m_pTextBox->SetOverColor ( nIndex, dwColor )`

### CBasicVarTextBoxItemLink::RePosControl — [L118–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L118-L150)

`void CBasicVarTextBoxItemLink::RePosControl ( int x, int y )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L120) **call_expression** `m_pTextBox->GetLocalPos ()`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L120) **init_declarator** `& rcTextBoxLocalPos = m_pTextBox->GetLocalPos ()`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L122) **call_expression** `m_pSelfDummy->GetLocalPos ()`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L122) **init_declarator** `& rcLocalPosDummy = m_pSelfDummy->GetLocalPos ()`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L123) **call_expression** `GetLocalPos ()`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L123) **init_declarator** `& rcOriginPos = GetLocalPos ()`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L125) **call_expression** `AlignSubControl ( rcOriginPos, rcLocalPosDummy )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L127) **if_statement** `if ( m_pTextBox )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L129) **call_expression** `m_pTextBox->GetTotalLine ()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L129) **init_declarator** `nTotalLine = m_pTextBox->GetTotalLine ()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L130) **call_expression** `m_pTextBox->CalcMaxHEIGHT ( 0, nTotalLine )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L130) **init_declarator** `fAllLine = m_pTextBox->CalcMaxHEIGHT ( 0, nTotalLine )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L131) **binary_expression** `(float)m_pTextBox->GetLongestLine () - rcTextBoxLocalPos.sizeX`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L131) **call_expression** `m_pTextBox->GetLongestLine ()`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L131) **cast_expression** `(float)m_pTextBox->GetLongestLine ()`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L131) **init_declarator** `fTextBoxGapX = (float)m_pTextBox->GetLongestLine () - rcTextBoxLocalPos.sizeX`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L132) **binary_expression** `fAllLine - rcTextBoxLocalPos.sizeY`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L132) **init_declarator** `fTextBoxGapY = fAllLine - rcTextBoxLocalPos.sizeY`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L134) **binary_expression** `float(x) + m_vMousePointGap.x`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L134) **binary_expression** `float(y) + m_vMousePointGap.y`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L134) **call_expression** `float(x)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L134) **call_expression** `float(y)`
- [L134–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L134-L135) **call_expression** `UIRECT ( float(x) + m_vMousePointGap.x, float(y) + m_vMousePointGap.y, rcOriginPos.sizeX + fTextBoxGapX, rcOriginPos.sizeY + fTextBoxGapY )`
- [L134–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L134-L135) **init_declarator** `rcLocalNewPos = UIRECT ( float(x) + m_vMousePointGap.x, float(y) + m_vMousePointGap.y, rcOriginPos.sizeX + fTextBoxGapX, rcOriginPos.sizeY + fTextBoxGapY )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L135) **binary_expression** `rcOriginPos.sizeX + fTextBoxGapX`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L135) **binary_expression** `rcOriginPos.sizeY + fTextBoxGapY`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L137) **call_expression** `AlignSubControl ( rcLocalPosDummy, rcLocalNewPos )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L139) **call_expression** `SetGlobalPos ( rcLocalNewPos )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L141) **if_statement** `if ( m_pCloseButton )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L143) **call_expression** `m_pTextBox->GetLocalPos()`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L143) **init_declarator** `& rcOriginPos1 = m_pTextBox->GetLocalPos()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L144) **call_expression** `m_pCloseButton->GetLocalPos()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L144) **init_declarator** `& rcOriginPos2 = m_pCloseButton->GetLocalPos()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L145) **binary_expression** `rcOriginPos1.right - rcOriginPos2.sizeX`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L145) **init_declarator** `fx = rcOriginPos1.right - rcOriginPos2.sizeX`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L146) **init_declarator** `fy = rcOriginPos1.top`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L147) **call_expression** `D3DXVECTOR2 ( fx , fy )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L147) **call_expression** `m_pCloseButton->SetLocalPos( D3DXVECTOR2 ( fx , fy ))`

### CBasicVarTextBoxItemLink::Update — [L152–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L152-L160)

`void CBasicVarTextBoxItemLink::Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L154) **call_expression** `IsVisible ()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L154) **if_statement** `if ( !IsVisible () )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L154) **return_statement** `return ;`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L154) **unary_expression** `!IsVisible ()`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L156) **call_expression** `SetUseOverColor ( false )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L157) **call_expression** `CUIGroup::Update ( x, y, LB, MB, RB, nScroll, fElapsedTime, bFirstControl )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L159) **call_expression** `RePosControl ( x, y )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L159) **if_statement** `if ( !m_bBLOCK_MOUSETRACKING )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L159) **unary_expression** `!m_bBLOCK_MOUSETRACKING`

### CBasicVarTextBoxItemLink::TranslateUIMessage — [L162–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L162-L181)

`void CBasicVarTextBoxItemLink::TranslateUIMessage ( UIGUID ControlID, DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L164) **switch_statement** `switch ( ControlID )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L166) **case_statement** `case BUTTON_CLOSE`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L168) **call_expression** `CHECK_MOUSE_IN ( dwMsg )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L168) **if_statement** `if ( CHECK_MOUSE_IN ( dwMsg ) )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L170) **binary_expression** `UIMSG_LB_UP & dwMsg`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L170) **if_statement** `if ( UIMSG_LB_UP & dwMsg )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L172) **call_expression** `AddMessageEx ( UIMSG_UIVARTEXT_BUTTON_CLOSE_CLICK )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L175) **call_expression** `AddMessageEx ( UIMSG_UIVARTEXT_BUTTON_CLOSE_MOUSEIN )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L177) **break_statement** `break;`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L180) **call_expression** `CUIGroup::TranslateUIMessage ( ControlID, dwMsg )`

### CBasicVarTextBoxItemLink::SetMousePointGap — [L183–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L183-L186)

`void CBasicVarTextBoxItemLink::SetMousePointGap ( D3DXVECTOR2 vGap )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L185) **assignment_expression** `m_vMousePointGap = vGap`

### CBasicVarTextBoxItemLink::GetLongestLine — [L188–195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L188-L195)

`float CBasicVarTextBoxItemLink::GetLongestLine ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L190) **if_statement** `if ( m_pTextBox )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L192) **call_expression** `m_pTextBox->GetLongestLine ()`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L192) **cast_expression** `(float)m_pTextBox->GetLongestLine ()`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L192) **return_statement** `return (float)m_pTextBox->GetLongestLine ();`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L194) **return_statement** `return 0.0f;`

### CBasicVarTextBoxItemLink::AddTextLongestLineSplit — [L197–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L197-L212)

`void CBasicVarTextBoxItemLink::AddTextLongestLineSplit ( CString strText, D3DCOLOR dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L199) **call_expression** `GetLongestLine ()`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L199) **init_declarator** `fLongestLine = GetLongestLine ()`
- [L201–202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L201-L202) **init_declarator** `& MLTextSet = NS_UITEXTCONTROL::GetMLTextWithoutCRLF ( strText, fLongestLine, m_pFont )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L202) **call_expression** `NS_UITEXTCONTROL::GetMLTextWithoutCRLF ( strText, fLongestLine, m_pFont )`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L204) **binary_expression** `i < (int)MLTextSet.size()`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L204) **call_expression** `MLTextSet.size()`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L204) **cast_expression** `(int)MLTextSet.size()`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L204) **for_statement** `for ( int i = 0; i < (int)MLTextSet.size(); ++i )`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L204) **init_declarator** `i = 0`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L204) **update_expression** `++i`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L206) **init_declarator** `strTemp = MLTextSet[i].strLine`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L207) **call_expression** `strTemp.GetLength()`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L207) **if_statement** `if ( strTemp.GetLength() )`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L209) **call_expression** `AddTextNoSplit ( strTemp, /*NS_UITEXTCOLOR::DEFAULT*/ dwColor )`

### CBasicVarTextBoxItemLink::GetCount — [L214–217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L214-L217)

`int CBasicVarTextBoxItemLink::GetCount ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L216) **call_expression** `m_pTextBox->GetCount ()`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L216) **return_statement** `return m_pTextBox->GetCount ();`

### CBasicVarTextBoxItemLink::SetLineInterval — [L219–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L219-L222)

`void CBasicVarTextBoxItemLink::SetLineInterval ( const float fLineInterval )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L221) **call_expression** `m_pTextBox->SetLineInterval ( fLineInterval )`

### CBasicVarTextBoxItemLink::SetBlockMouseTracking — [L224–227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L224-L227)

`void CBasicVarTextBoxItemLink::SetBlockMouseTracking ( bool bBlock )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L226) **assignment_expression** `m_bBLOCK_MOUSETRACKING = bBlock`

### CBasicVarTextBoxItemLink::ShowCloseButton — [L229–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L229-L233)

`void CBasicVarTextBoxItemLink::ShowCloseButton( bool bSHOW )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L231) **if_statement** `if ( m_pCloseButton )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L232) **call_expression** `m_pCloseButton->SetVisibleSingle( bSHOW )`

## Global, member initializer and inline expression evidence
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L16) **init_declarator** `CBasicVarTextBoxItemLink::fMOUSEPOINT_GAP = 20.0f`

## Call-name cross-reference candidates
- [`AddMessageEx`](../../../symbols/91.md#sym-918ca95ff8faf0a4d63daf282e629e388e113862): [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L172), [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L175)
- [`AddString`](../../../symbols/af.md#sym-af49a03c2b7065f85bbb5ebbb24d094c86351f23): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L97)
- [`AddText`](../../../symbols/6b.md#sym-6b4dfea298251b51980053cfb02582f522349313): [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L102)
- [`AddTextNoSplit`](../../../symbols/53.md#sym-5397817c3930011ff1b74205f365d8a4f03168c1): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L78), [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L209)
- [`AlignSubControl`](../../../symbols/22.md#sym-222055a77908843a9d77e1222a7b26c9a496227f): [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L125), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L137)
- [`CHECK_MOUSE_IN`](../../../symbols/98.md#sym-982dac5f4ade0db0f5b81298dfcf647eee5e560c): [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L168)
- [`CalcMaxHEIGHT`](../../../symbols/bb.md#sym-bb8b512b5f4f798f0a274e0c41928c8f62fc28e7): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L130)
- [`ClearText`](../../../symbols/c7.md#sym-c7e09276908771fb290e463c089aead2fcaf86d7): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L73)
- [`CreateBaseBoxVarTextBox`](../../../symbols/1d.md#sym-1d0cd03ec91a45d06b20bc7b2eb2b37cd0a4fefb): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L39)
- [`CreateFlip`](../../../symbols/38.md#sym-38e189ca0533de42b902a33bebe5eed0f175c239): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L60)
- [`CreateMouseOver`](../../../symbols/14.md#sym-141e1f9241e48e91ef22d301228dcdcafe1a91dd): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L61)
- [`CreateSub`](../../../symbols/ec.md#sym-ec24376aa744dd757e9f9538b3e46a832e890e2b): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L38), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L45), [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L51), [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L59)
- [`D3DXVECTOR2`](../../../symbols/51.md#sym-51f8e8bad3457f6d711d00bd94b2473dc6ff6b18): [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L147)
- [`GetCount`](../../../symbols/81.md#sym-815299f7f5ebb4caa67d646212dcf8f0612c1862): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L114), [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L216)
- [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L35)
- [`GetLength`](../../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L207)
- [`GetLocalPos`](../../../symbols/61.md#sym-61186715fab1ff55f073dfc28e3497341bfea5e3): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L120), [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L122), [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L123), [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L143), [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L144)
- [`GetLongestLine`](../../../symbols/52.md#sym-527e3a97173eaeeac487c5209ddde9390a61bc2a): [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L131), [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L192), [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L199)
- [`GetMLTextWithoutCRLF`](../../../symbols/3b.md#sym-3baf265f2132653d1bc7ef22cc807330c344c518): [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L202)
- [`GetTotalLine`](../../../symbols/98.md#sym-983e2de7bcdd947fe35b490549848d2ad2616ca0): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L129)
- [`IsVisible`](../../../symbols/bd.md#sym-bd72e7529f7c0c0d21132ca0b4ab87b2920e4236): [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L154)
- [`LoadDxFont`](../../../symbols/44.md#sym-44fb7291c886ce4140dc447821acd11095b6d413): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L35)
- [`RePosControl`](../../../symbols/69.md#sym-697dc40651206bcece3c8554f451515ff1f4b6af): [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L159)
- [`RegisterControl`](../../../symbols/45.md#sym-45b24828088a9cc079ecbea2b49f43733b7fe808): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L41), [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L47), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L55), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L63)
- [`SetFont`](../../../symbols/92.md#sym-921c290870af9cccac4deb320de7b1112806efc5): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L52)
- [`SetGlobalPos`](../../../symbols/e5.md#sym-e5de93b0d2cdba0758ec400b5c032b3562c1c421): [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L139)
- [`SetLineInterval`](../../../symbols/96.md#sym-9602868df1233de12a6bc3a50cd52a1cf924a125): [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L221)
- [`SetLocalPos`](../../../symbols/37.md#sym-37d2549b9a5b23757e6ba1d9996c98a114940b92): [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L147)
- [`SetNoUpdate`](../../../symbols/ed.md#sym-edc294cadb04f3e886d4ebca990f5aff653ff034): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L40), [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L54)
- [`SetOverColor`](../../../symbols/42.md#sym-42ff476de1a73019a549d24453d35c2c78caee50): [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L115)
- [`SetText`](../../../symbols/99.md#sym-99d8ecfa8624c7ffb2af1de18c61f71cfdf4423a): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L92)
- [`SetTextAlign`](../../../symbols/21.md#sym-210c907696829595b888e0378c687aae16565791): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L53), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L68)
- [`SetTextNoSplit`](../../../symbols/b7.md#sym-b7260b0f70f0db99975ae049a0832748370c3b74): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L85)
- [`SetUseOverColor`](../../../symbols/3b.md#sym-3bbc1c067e80e1c12a46bc3c59e78b82fde4c2a8): [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L109), [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L156)
- [`SetVisibleSingle`](../../../symbols/6a.md#sym-6a89a4a926458422592c69b35cb4b8c61b29a61a): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L46), [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L62), [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L232)
- [`TranslateUIMessage`](../../../symbols/22.md#sym-2278064f72fe141298bd46e24104ff55f181c2b4): [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L180)
- [`UIRECT`](../../../symbols/e8.md#sym-e8c4f5af845d7afc199f6241cd4aa18b066e472f): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L134)
- [`Update`](../../../symbols/fb.md#sym-fb91e24fa52d8d2b32937bf04d843f730319a902): [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L157)
- [`float`](../../../symbols/68.md#sym-685e80366130387cb75c055248326976d16fdf8d): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L134)
- [`size`](../../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBoxItemLink.cpp#L204)
