# RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp

Source: [RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp)

- Encoding: `cp949`; lines: 188
- Parsed function definitions: 20; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L1) `StdAfx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L2) `./BasicVarTextBox.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/BasicVarTextBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L4) `./BasicTextBox.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/BasicTextBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBox.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L5) `./BasicLineBoxEx.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/BasicLineBoxEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicLineBoxEx.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L6) `../Lib_Engine/DxCommon/DxFontMan.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxFontMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxFontMan.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L7) `./UITextControl.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/UITextControl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UITextControl.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L8) `../Lib_Engine/GUInterface/UIDebugSet.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/UIDebugSet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDebugSet.h)

## Types, fields, declarations, enumerators and macros
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L11-L12) **preproc_def** `#define new DEBUG_NEW`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L14) **declaration** `const float CBasicVarTextBox::fMOUSEPOINT_GAP = 20.0f;`

## Conditional compilation and directives
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L10) `#ifdef _DEBUG`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L11) `#define new DEBUG_NEW`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L12) `#endif`

## Function list
- [L16–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L16-L24) `CBasicVarTextBox::CBasicVarTextBox () : m_pTextBox ( NULL ), m_pLineBox ( NULL ), m_pFont ( NULL ), m_pSelfDummy ( NULL ), m_vMousePointGap (fMOUSEPOINT_GAP,fMOUSEPOINT_GAP), m_bBLOCK_MOUSETRACKING ( false )` → [`CBasicVarTextBox`](../../../symbols/ce.md#sym-ce45daafe601a78386365fa92d6b7776c4cb6e00)
- [L26–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L26-L28) `CBasicVarTextBox::~CBasicVarTextBox ()` → [`~CBasicVarTextBox`](../../../symbols/76.md#sym-76db5302b9cb54164b8934610dc56072dcc9a0c4)
- [L30–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L30-L54) `void CBasicVarTextBox::CreateSubControl ()` → [`CreateSubControl`](../../../symbols/47.md#sym-47e09c42ed3fd37f8c3b0688301a5947c34d8786)
- [L56–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L56-L59) `void CBasicVarTextBox::SetTextAlign ( int nALIGN )` → [`SetTextAlign`](../../../symbols/21.md#sym-210c907696829595b888e0378c687aae16565791)
- [L61–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L61-L65) `void CBasicVarTextBox::ClearText ()` → [`ClearText`](../../../symbols/c7.md#sym-c7e09276908771fb290e463c089aead2fcaf86d7)
- [L67–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L67-L72) `int CBasicVarTextBox::AddTextNoSplit ( CString strText, D3DCOLOR dwColor )` → [`AddTextNoSplit`](../../../symbols/53.md#sym-5397817c3930011ff1b74205f365d8a4f03168c1)
- [L74–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L74-L79) `int CBasicVarTextBox::SetTextNoSplit ( CString strText, D3DCOLOR dwColor )` → [`SetTextNoSplit`](../../../symbols/b7.md#sym-b7260b0f70f0db99975ae049a0832748370c3b74)
- [L81–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L81-L84) `void CBasicVarTextBox::SetText( CString strText, D3DCOLOR dwColor )` → [`SetText`](../../../symbols/99.md#sym-99d8ecfa8624c7ffb2af1de18c61f71cfdf4423a)
- [L86–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L86-L89) `void CBasicVarTextBox::AddString ( int nIndex, const CString& strText, const D3DCOLOR& dwColor )` → [`AddString`](../../../symbols/af.md#sym-af49a03c2b7065f85bbb5ebbb24d094c86351f23)
- [L91–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L91-L96) `int CBasicVarTextBox::AddText ( CString strText, D3DCOLOR dwColor )` → [`AddText`](../../../symbols/6b.md#sym-6b4dfea298251b51980053cfb02582f522349313)
- [L98–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L98-L101) `void CBasicVarTextBox::SetUseOverColor ( bool bUseColor )` → [`SetUseOverColor`](../../../symbols/3b.md#sym-3bbc1c067e80e1c12a46bc3c59e78b82fde4c2a8)
- [L103–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L103-L107) `void CBasicVarTextBox::SetOverColor ( const D3DCOLOR& dwColor )` → [`SetOverColor`](../../../symbols/42.md#sym-42ff476de1a73019a549d24453d35c2c78caee50)
- [L109–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L109-L132) `void CBasicVarTextBox::RePosControl ( int x, int y )` → [`RePosControl`](../../../symbols/69.md#sym-697dc40651206bcece3c8554f451515ff1f4b6af)
- [L134–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L134-L142) `void CBasicVarTextBox::Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl )` → [`Update`](../../../symbols/fb.md#sym-fb91e24fa52d8d2b32937bf04d843f730319a902)
- [L144–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L144-L147) `void CBasicVarTextBox::SetMousePointGap ( D3DXVECTOR2 vGap )` → [`SetMousePointGap`](../../../symbols/02.md#sym-02fe7c05d949d88684274af451a3eb2096037f27)
- [L149–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L149-L156) `float CBasicVarTextBox::GetLongestLine ()` → [`GetLongestLine`](../../../symbols/52.md#sym-527e3a97173eaeeac487c5209ddde9390a61bc2a)
- [L158–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L158-L173) `void CBasicVarTextBox::AddTextLongestLineSplit ( CString strText, D3DCOLOR dwColor )` → [`AddTextLongestLineSplit`](../../../symbols/81.md#sym-815c8c43939002d475021b0c3c10cc0f94bc4953)
- [L175–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L175-L178) `int CBasicVarTextBox::GetCount ()` → [`GetCount`](../../../symbols/81.md#sym-815299f7f5ebb4caa67d646212dcf8f0612c1862)
- [L180–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L180-L183) `void CBasicVarTextBox::SetLineInterval ( const float fLineInterval )` → [`SetLineInterval`](../../../symbols/96.md#sym-9602868df1233de12a6bc3a50cd52a1cf924a125)
- [L185–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L185-L188) `void CBasicVarTextBox::SetBlockMouseTracking ( bool bBlock )` → [`SetBlockMouseTracking`](../../../symbols/9a.md#sym-9aa6909f0b76f2a135712985edc1cfd870bc3c88)

### CBasicVarTextBox::CBasicVarTextBox — [L16–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L16-L24)

`CBasicVarTextBox::CBasicVarTextBox () : m_pTextBox ( NULL ), m_pLineBox ( NULL ), m_pFont ( NULL ), m_pSelfDummy ( NULL ), m_vMousePointGap (fMOUSEPOINT_GAP,fMOUSEPOINT_GAP), m_bBLOCK_MOUSETRACKING ( false )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CBasicVarTextBox::~CBasicVarTextBox — [L26–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L26-L28)

`CBasicVarTextBox::~CBasicVarTextBox ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CBasicVarTextBox::CreateSubControl — [L30–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L30-L54)

`void CBasicVarTextBox::CreateSubControl ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L32) **assignment_expression** `m_pFont = DxFontMan::GetInstance().LoadDxFont ( _DEFAULT_FONT, 9, _DEFAULT_FONT_FLAG )`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L32) **call_expression** `DxFontMan::GetInstance()`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L32) **call_expression** `DxFontMan::GetInstance().LoadDxFont ( _DEFAULT_FONT, 9, _DEFAULT_FONT_FLAG )`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L34) **init_declarator** `* pLineBox = new CBasicLineBoxEx`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L34) **new_expression** `new CBasicLineBoxEx`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L35) **binary_expression** `UI_FLAG_XSIZE \| UI_FLAG_YSIZE`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L35) **call_expression** `pLineBox->CreateSub ( this, "<string>", UI_FLAG_XSIZE \| UI_FLAG_YSIZE )`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L36) **call_expression** `pLineBox->CreateBaseBoxVarTextBox ( "<string>" )`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L37) **call_expression** `pLineBox->SetNoUpdate ( true )`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L38) **call_expression** `RegisterControl ( pLineBox )`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L39) **assignment_expression** `m_pLineBox = pLineBox`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L41) **init_declarator** `* pSelfDummy = new CUIControl`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L41) **new_expression** `new CUIControl`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L42) **call_expression** `pSelfDummy->CreateSub ( this, "<string>" )`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L43) **call_expression** `pSelfDummy->SetVisibleSingle ( FALSE )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L44) **call_expression** `RegisterControl ( pSelfDummy )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L45) **assignment_expression** `m_pSelfDummy = pSelfDummy`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L47) **init_declarator** `* pTextBox = new CBasicTextBox`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L47) **new_expression** `new CBasicTextBox`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L48) **binary_expression** `UI_FLAG_XSIZE \| UI_FLAG_YSIZE`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L48) **call_expression** `pTextBox->CreateSub ( this, "<string>", UI_FLAG_XSIZE \| UI_FLAG_YSIZE )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L49) **call_expression** `pTextBox->SetFont ( m_pFont )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L50) **call_expression** `pTextBox->SetTextAlign ( TEXT_ALIGN_CENTER_X )`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L51) **call_expression** `pTextBox->SetNoUpdate ( true )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L52) **call_expression** `RegisterControl ( pTextBox )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L53) **assignment_expression** `m_pTextBox = pTextBox`

### CBasicVarTextBox::SetTextAlign — [L56–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L56-L59)

`void CBasicVarTextBox::SetTextAlign ( int nALIGN )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L58) **call_expression** `m_pTextBox->SetTextAlign ( nALIGN )`

### CBasicVarTextBox::ClearText — [L61–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L61-L65)

`void CBasicVarTextBox::ClearText ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L63) **call_expression** `m_pTextBox->ClearText ()`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L63) **if_statement** `if ( m_pTextBox )`

### CBasicVarTextBox::AddTextNoSplit — [L67–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L67-L72)

`int CBasicVarTextBox::AddTextNoSplit ( CString strText, D3DCOLOR dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L69) **call_expression** `m_pTextBox->AddTextNoSplit ( strText, dwColor )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L69) **if_statement** `if ( m_pTextBox )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L69) **return_statement** `return m_pTextBox->AddTextNoSplit ( strText, dwColor );`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L71) **return_statement** `return -1;`

### CBasicVarTextBox::SetTextNoSplit — [L74–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L74-L79)

`int CBasicVarTextBox::SetTextNoSplit ( CString strText, D3DCOLOR dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L76) **call_expression** `m_pTextBox->SetTextNoSplit ( strText, dwColor )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L76) **if_statement** `if ( m_pTextBox )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L76) **return_statement** `return m_pTextBox->SetTextNoSplit ( strText, dwColor );`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L78) **return_statement** `return -1;`

### CBasicVarTextBox::SetText — [L81–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L81-L84)

`void CBasicVarTextBox::SetText( CString strText, D3DCOLOR dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L83) **call_expression** `m_pTextBox->SetText( strText, dwColor )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L83) **if_statement** `if ( m_pTextBox )`

### CBasicVarTextBox::AddString — [L86–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L86-L89)

`void CBasicVarTextBox::AddString ( int nIndex, const CString& strText, const D3DCOLOR& dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L88) **call_expression** `m_pTextBox->AddString ( nIndex, strText, dwColor )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L88) **if_statement** `if ( m_pTextBox )`

### CBasicVarTextBox::AddText — [L91–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L91-L96)

`int CBasicVarTextBox::AddText ( CString strText, D3DCOLOR dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L93) **call_expression** `m_pTextBox->AddText ( strText, dwColor )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L93) **if_statement** `if ( m_pTextBox )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L93) **return_statement** `return m_pTextBox->AddText ( strText, dwColor );`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L95) **return_statement** `return -1;`

### CBasicVarTextBox::SetUseOverColor — [L98–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L98-L101)

`void CBasicVarTextBox::SetUseOverColor ( bool bUseColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L100) **call_expression** `m_pTextBox->SetUseOverColor ( (bUseColor)?TRUE:FALSE )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L100) **conditional_expression** `(bUseColor)?TRUE:FALSE`

### CBasicVarTextBox::SetOverColor — [L103–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L103-L107)

`void CBasicVarTextBox::SetOverColor ( const D3DCOLOR& dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L105) **binary_expression** `m_pTextBox->GetCount () - 1`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L105) **call_expression** `m_pTextBox->GetCount ()`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L105) **init_declarator** `nIndex = m_pTextBox->GetCount () - 1`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L106) **call_expression** `m_pTextBox->SetOverColor ( nIndex, dwColor )`

### CBasicVarTextBox::RePosControl — [L109–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L109-L132)

`void CBasicVarTextBox::RePosControl ( int x, int y )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L111) **call_expression** `m_pTextBox->GetLocalPos ()`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L111) **init_declarator** `& rcTextBoxLocalPos = m_pTextBox->GetLocalPos ()`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L113) **call_expression** `m_pSelfDummy->GetLocalPos ()`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L113) **init_declarator** `& rcLocalPosDummy = m_pSelfDummy->GetLocalPos ()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L114) **call_expression** `GetLocalPos ()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L114) **init_declarator** `& rcOriginPos = GetLocalPos ()`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L116) **call_expression** `AlignSubControl ( rcOriginPos, rcLocalPosDummy )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L118) **if_statement** `if ( m_pTextBox )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L120) **call_expression** `m_pTextBox->GetTotalLine ()`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L120) **init_declarator** `nTotalLine = m_pTextBox->GetTotalLine ()`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L121) **call_expression** `m_pTextBox->CalcMaxHEIGHT ( 0, nTotalLine )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L121) **init_declarator** `fAllLine = m_pTextBox->CalcMaxHEIGHT ( 0, nTotalLine )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L122) **binary_expression** `(float)m_pTextBox->GetLongestLine () - rcTextBoxLocalPos.sizeX`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L122) **call_expression** `m_pTextBox->GetLongestLine ()`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L122) **cast_expression** `(float)m_pTextBox->GetLongestLine ()`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L122) **init_declarator** `fTextBoxGapX = (float)m_pTextBox->GetLongestLine () - rcTextBoxLocalPos.sizeX`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L123) **binary_expression** `fAllLine - rcTextBoxLocalPos.sizeY`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L123) **init_declarator** `fTextBoxGapY = fAllLine - rcTextBoxLocalPos.sizeY`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L125) **binary_expression** `float(x) + m_vMousePointGap.x`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L125) **binary_expression** `float(y) + m_vMousePointGap.y`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L125) **call_expression** `float(x)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L125) **call_expression** `float(y)`
- [L125–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L125-L126) **call_expression** `UIRECT ( float(x) + m_vMousePointGap.x, float(y) + m_vMousePointGap.y, rcOriginPos.sizeX + fTextBoxGapX, rcOriginPos.sizeY + fTextBoxGapY )`
- [L125–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L125-L126) **init_declarator** `rcLocalNewPos = UIRECT ( float(x) + m_vMousePointGap.x, float(y) + m_vMousePointGap.y, rcOriginPos.sizeX + fTextBoxGapX, rcOriginPos.sizeY + fTextBoxGapY )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L126) **binary_expression** `rcOriginPos.sizeX + fTextBoxGapX`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L126) **binary_expression** `rcOriginPos.sizeY + fTextBoxGapY`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L128) **call_expression** `AlignSubControl ( rcLocalPosDummy, rcLocalNewPos )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L130) **call_expression** `SetGlobalPos ( rcLocalNewPos )`

### CBasicVarTextBox::Update — [L134–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L134-L142)

`void CBasicVarTextBox::Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L136) **call_expression** `IsVisible ()`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L136) **if_statement** `if ( !IsVisible () )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L136) **return_statement** `return ;`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L136) **unary_expression** `!IsVisible ()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L138) **call_expression** `SetUseOverColor ( false )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L139) **call_expression** `CUIGroup::Update ( x, y, LB, MB, RB, nScroll, fElapsedTime, bFirstControl )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L141) **call_expression** `RePosControl ( x, y )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L141) **if_statement** `if ( !m_bBLOCK_MOUSETRACKING )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L141) **unary_expression** `!m_bBLOCK_MOUSETRACKING`

### CBasicVarTextBox::SetMousePointGap — [L144–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L144-L147)

`void CBasicVarTextBox::SetMousePointGap ( D3DXVECTOR2 vGap )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L146) **assignment_expression** `m_vMousePointGap = vGap`

### CBasicVarTextBox::GetLongestLine — [L149–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L149-L156)

`float CBasicVarTextBox::GetLongestLine ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L151) **if_statement** `if ( m_pTextBox )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L153) **call_expression** `m_pTextBox->GetLongestLine ()`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L153) **cast_expression** `(float)m_pTextBox->GetLongestLine ()`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L153) **return_statement** `return (float)m_pTextBox->GetLongestLine ();`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L155) **return_statement** `return 0.0f;`

### CBasicVarTextBox::AddTextLongestLineSplit — [L158–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L158-L173)

`void CBasicVarTextBox::AddTextLongestLineSplit ( CString strText, D3DCOLOR dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L160) **call_expression** `GetLongestLine ()`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L160) **init_declarator** `fLongestLine = GetLongestLine ()`
- [L162–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L162-L163) **init_declarator** `& MLTextSet = NS_UITEXTCONTROL::GetMLTextWithoutCRLF ( strText, fLongestLine, m_pFont )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L163) **call_expression** `NS_UITEXTCONTROL::GetMLTextWithoutCRLF ( strText, fLongestLine, m_pFont )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L165) **binary_expression** `i < (int)MLTextSet.size()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L165) **call_expression** `MLTextSet.size()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L165) **cast_expression** `(int)MLTextSet.size()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L165) **for_statement** `for ( int i = 0; i < (int)MLTextSet.size(); ++i )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L165) **init_declarator** `i = 0`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L165) **update_expression** `++i`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L167) **init_declarator** `strTemp = MLTextSet[i].strLine`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L168) **call_expression** `strTemp.GetLength()`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L168) **if_statement** `if ( strTemp.GetLength() )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L170) **call_expression** `AddTextNoSplit ( strTemp, NS_UITEXTCOLOR::DEFAULT )`

### CBasicVarTextBox::GetCount — [L175–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L175-L178)

`int CBasicVarTextBox::GetCount ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L177) **call_expression** `m_pTextBox->GetCount ()`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L177) **return_statement** `return m_pTextBox->GetCount ();`

### CBasicVarTextBox::SetLineInterval — [L180–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L180-L183)

`void CBasicVarTextBox::SetLineInterval ( const float fLineInterval )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L182) **call_expression** `m_pTextBox->SetLineInterval ( fLineInterval )`

### CBasicVarTextBox::SetBlockMouseTracking — [L185–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L185-L188)

`void CBasicVarTextBox::SetBlockMouseTracking ( bool bBlock )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L187) **assignment_expression** `m_bBLOCK_MOUSETRACKING = bBlock`

## Global, member initializer and inline expression evidence
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L14) **init_declarator** `CBasicVarTextBox::fMOUSEPOINT_GAP = 20.0f`

## Call-name cross-reference candidates
- [`AddString`](../../../symbols/af.md#sym-af49a03c2b7065f85bbb5ebbb24d094c86351f23): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L88)
- [`AddText`](../../../symbols/6b.md#sym-6b4dfea298251b51980053cfb02582f522349313): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L93)
- [`AddTextNoSplit`](../../../symbols/53.md#sym-5397817c3930011ff1b74205f365d8a4f03168c1): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L69), [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L170)
- [`AlignSubControl`](../../../symbols/22.md#sym-222055a77908843a9d77e1222a7b26c9a496227f): [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L116), [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L128)
- [`CalcMaxHEIGHT`](../../../symbols/bb.md#sym-bb8b512b5f4f798f0a274e0c41928c8f62fc28e7): [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L121)
- [`ClearText`](../../../symbols/c7.md#sym-c7e09276908771fb290e463c089aead2fcaf86d7): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L63)
- [`CreateBaseBoxVarTextBox`](../../../symbols/1d.md#sym-1d0cd03ec91a45d06b20bc7b2eb2b37cd0a4fefb): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L36)
- [`CreateSub`](../../../symbols/ec.md#sym-ec24376aa744dd757e9f9538b3e46a832e890e2b): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L35), [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L42), [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L48)
- [`GetCount`](../../../symbols/81.md#sym-815299f7f5ebb4caa67d646212dcf8f0612c1862): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L105), [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L177)
- [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L32)
- [`GetLength`](../../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L168)
- [`GetLocalPos`](../../../symbols/61.md#sym-61186715fab1ff55f073dfc28e3497341bfea5e3): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L111), [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L113), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L114)
- [`GetLongestLine`](../../../symbols/52.md#sym-527e3a97173eaeeac487c5209ddde9390a61bc2a): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L122), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L153), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L160)
- [`GetMLTextWithoutCRLF`](../../../symbols/3b.md#sym-3baf265f2132653d1bc7ef22cc807330c344c518): [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L163)
- [`GetTotalLine`](../../../symbols/98.md#sym-983e2de7bcdd947fe35b490549848d2ad2616ca0): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L120)
- [`IsVisible`](../../../symbols/bd.md#sym-bd72e7529f7c0c0d21132ca0b4ab87b2920e4236): [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L136)
- [`LoadDxFont`](../../../symbols/44.md#sym-44fb7291c886ce4140dc447821acd11095b6d413): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L32)
- [`RePosControl`](../../../symbols/69.md#sym-697dc40651206bcece3c8554f451515ff1f4b6af): [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L141)
- [`RegisterControl`](../../../symbols/45.md#sym-45b24828088a9cc079ecbea2b49f43733b7fe808): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L38), [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L44), [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L52)
- [`SetFont`](../../../symbols/92.md#sym-921c290870af9cccac4deb320de7b1112806efc5): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L49)
- [`SetGlobalPos`](../../../symbols/e5.md#sym-e5de93b0d2cdba0758ec400b5c032b3562c1c421): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L130)
- [`SetLineInterval`](../../../symbols/96.md#sym-9602868df1233de12a6bc3a50cd52a1cf924a125): [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L182)
- [`SetNoUpdate`](../../../symbols/ed.md#sym-edc294cadb04f3e886d4ebca990f5aff653ff034): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L37), [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L51)
- [`SetOverColor`](../../../symbols/42.md#sym-42ff476de1a73019a549d24453d35c2c78caee50): [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L106)
- [`SetText`](../../../symbols/99.md#sym-99d8ecfa8624c7ffb2af1de18c61f71cfdf4423a): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L83)
- [`SetTextAlign`](../../../symbols/21.md#sym-210c907696829595b888e0378c687aae16565791): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L50), [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L58)
- [`SetTextNoSplit`](../../../symbols/b7.md#sym-b7260b0f70f0db99975ae049a0832748370c3b74): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L76)
- [`SetUseOverColor`](../../../symbols/3b.md#sym-3bbc1c067e80e1c12a46bc3c59e78b82fde4c2a8): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L100), [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L138)
- [`SetVisibleSingle`](../../../symbols/6a.md#sym-6a89a4a926458422592c69b35cb4b8c61b29a61a): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L43)
- [`UIRECT`](../../../symbols/e8.md#sym-e8c4f5af845d7afc199f6241cd4aa18b066e472f): [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L125)
- [`Update`](../../../symbols/fb.md#sym-fb91e24fa52d8d2b32937bf04d843f730319a902): [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L139)
- [`float`](../../../symbols/68.md#sym-685e80366130387cb75c055248326976d16fdf8d): [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L125)
- [`size`](../../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicVarTextBox.cpp#L165)
