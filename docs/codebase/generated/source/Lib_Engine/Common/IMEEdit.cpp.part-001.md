# RanSource/Lib_Engine/Common/IMEEdit.cpp — part 1

[Back to file index](IMEEdit.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L3) `./IMEEdit.h` — relative-exact: [RanSource/Lib_Engine/Common/IMEEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L4) `./DxInputString.h` — relative-casefold: [RanSource/Lib_Engine/Common/DXInputString.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L5) `../DxCommon/DxFontMan.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxFontMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxFontMan.h)


## Types, fields, declarations, enumerators and macros
- [L8–9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L8-L9) **preproc_def** `#define new DEBUG_NEW`


## Conditional compilation and directives
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L7) `#ifdef _DEBUG`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L8) `#define new DEBUG_NEW`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L9) `#endif`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L594) `#ifdef _UNICODE`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L596) `#else`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L598) `#endif`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L727) `#ifdef _UNICODE`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L730) `#else`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L733) `#endif`


## Function list
- [L11–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L11-L56) `CIMEEdit::CIMEEdit()` → [`CIMEEdit`](../../../symbols/71.md#sym-711edc99b7b4d936780ff590325ebd0f645b9ce1)
- [L58–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L58-L62) `CIMEEdit::~CIMEEdit()` → [`~CIMEEdit`](../../../symbols/87.md#sym-87c78925427469c0581ee100792d706769bf47cd)
- [L64–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L64-L71) `const char* CIMEEdit::GetString ()` → [`GetString`](../../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b)
- [L73–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L73-L107) `void CIMEEdit::SetString ( const char* szChange )` → [`SetString`](../../../symbols/38.md#sym-38ec0243cd3f6ffe52311bb9475d8d7a27d0c2d8)
- [L109–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L109-L122) `int CIMEEdit::SetInsertPos( int xPos )` → [`SetInsertPos`](../../../symbols/72.md#sym-726b26db218e757b6446dbdde94a7de214df3a37)
- [L134–197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L134-L197) `HRESULT CIMEEdit::Render ( LPDIRECT3DDEVICEQ pd3dDevice, int x, int y, DWORD dwColor, CD3DFontPar *pFont )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L199–290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L199-L290) `void CIMEEdit::OnPaint()` → [`OnPaint`](../../../symbols/84.md#sym-84e3dcb1fce4926a35d97c63ac37663200378fca)
- [L292–305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L292-L305) `void CIMEEdit::OnSetFocus(CWnd* pOldWnd)` → [`OnSetFocus`](../../../symbols/50.md#sym-50c0657df4df080a869d681b4c23b9882b9c17dd)
- [L307–330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L307-L330) `void CIMEEdit::OnKillFocus(CWnd* pNewWnd)` → [`OnKillFocus`](../../../symbols/e4.md#sym-e4e74292e9144087930ca596417c85e7bdcca6fa)
- [L332–350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L332-L350) `void CIMEEdit::ShowCaretOnView()` → [`ShowCaretOnView`](../../../symbols/9c.md#sym-9ccbb5a7244c5368f51ee82ba1cf016e672314a0)
- [L352–363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L352-L363) `int CIMEEdit::GetWidthOfString(wchar_t *szStr)` → [`GetWidthOfString`](../../../symbols/f2.md#sym-f219d3e594228cd23956a501923c48a12eca809a)
- [L365–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L365-L382) `void CIMEEdit::OnImeStartComposition(WPARAM, LPARAM)` → [`OnImeStartComposition`](../../../symbols/a0.md#sym-a06ae14049e086d51e5ad05c7d4d57f2cb7a7b63)
- [L384–486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L384-L486) `BOOL CIMEEdit::OnImeComposition(WPARAM, LPARAM lParam)` → [`OnImeComposition`](../../../symbols/54.md#sym-541fb9e89ba505cf958d3f6995168a99e369ff62)
- [L488–502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L488-L502) `void CIMEEdit::OnImeEndComposition(WPARAM, LPARAM)` → [`OnImeEndComposition`](../../../symbols/4e.md#sym-4e15aa2de832a0f231695b856fc5b2ef81b4f2be)
- [L504–553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L504-L553) `int CIMEEdit::InsertCompStr()` → [`InsertCompStr`](../../../symbols/72.md#sym-723c6deb833ec6024dd26a098ec80f66e33a1ce0)
- [L555–621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L555-L621) `void CIMEEdit::OnChar(UINT nChar, UINT nRepCnt, UINT nFlags)` → [`OnChar`](../../../symbols/d1.md#sym-d1ff56fee7797652707c1f68dab3bdd93d633623)
- [L623–676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L623-L676) `void CIMEEdit::OnKeyDown(UINT nChar, UINT nRepCnt, UINT nFlags)` → [`OnKeyDown`](../../../symbols/2e.md#sym-2ee471bd36d735d376cffd4b2e889305fd08d0da)
- [L678–700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L678-L700) `void CIMEEdit::SetIMEMode ( HWND hWnd, DWORD dwNewConvMode, DWORD dwNewSentMode, BOOL fFlag )` → [`SetIMEMode`](../../../symbols/d7.md#sym-d747a816f7545bd3b72ad58780ed94a056252ea8)
- [L702–720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L702-L720) `BOOL CIMEEdit::IsNativeMode ()` → [`IsNativeMode`](../../../symbols/d4.md#sym-d443256e4ae12a57c27caf8de3d73493e3d5d9f7)
- [L722–805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L722-L805) `void CIMEEdit::SetFont(HKL hKeyboardLayout, LPCTSTR szSelectedFont)` → [`SetFont`](../../../symbols/92.md#sym-921c290870af9cccac4deb320de7b1112806efc5)
- [L807–824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L807-L824) `int CIMEEdit::GetCombinedCharLength(int nTmpPos)` → [`GetCombinedCharLength`](../../../symbols/8d.md#sym-8d69c955a705523a722b406843983201c8582cae)
- [L826–831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L826-L831) `void CIMEEdit::ClearBuffer()` → [`ClearBuffer`](../../../symbols/ea.md#sym-eaee8b2b4f6198c36e09e8b48472c1a1cbe1764a)
- [L833–852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L833-L852) `void CIMEEdit::SetCandiDateWindowPos()` → [`SetCandiDateWindowPos`](../../../symbols/82.md#sym-8263f0830019710dd86e87e64015242720ba75d8)
- [L853–871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L853-L871) `void CIMEEdit::SetCompositionWindowPos()` → [`SetCompositionWindowPos`](../../../symbols/84.md#sym-84fc678bcc69152e0d2fe220b88a8e62aef24672)
- [L873–964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L873-L964) `LRESULT CIMEEdit::WindowProc(UINT message, WPARAM wParam, LPARAM lParam)` → [`WindowProc`](../../../symbols/09.md#sym-093c0d0fffa61460d0706983f633c1c76119f23c)
- [L966–972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L966-L972) `bool CIMEEdit::CheckEnterKeyDown ()` → [`CheckEnterKeyDown`](../../../symbols/3e.md#sym-3e88fd8b4548506ef3b37fc2e0843cd718cd1dd4)


### CIMEEdit::CIMEEdit — [L11–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L11-L56)

`CIMEEdit::CIMEEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L16) **assignment_expression** `m_xCaretPos = 0`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L16) **assignment_expression** `m_xEndPos = m_xInsertPos = m_xCaretPos = 0`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L16) **assignment_expression** `m_xInsertPos = m_xCaretPos = 0`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L19) **call_expression** `SecureZeroMemory( m_szBuffer, sizeof(m_szBuffer) )`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L19) **sizeof_expression** `sizeof(m_szBuffer)`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L20) **call_expression** `SecureZeroMemory( m_szBufferMbs, sizeof(m_szBufferMbs) )`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L20) **sizeof_expression** `sizeof(m_szBufferMbs)`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L21) **call_expression** `SecureZeroMemory( m_szBackup, sizeof(m_szBackup) )`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L21) **sizeof_expression** `sizeof(m_szBackup)`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L24) **assignment_expression** `m_bEnterKeyDown = false`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L25) **assignment_expression** `m_bKeyUse = TRUE`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L26) **assignment_expression** `m_bWideCaret = false`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L28) **assignment_expression** `m_fStat = FALSE`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L29) **assignment_expression** `m_fShowInvert = FALSE`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L30) **assignment_expression** `m_nComSize = 0`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L31) **assignment_expression** `m_nCharSet = DEFAULT_CHARSET`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L32) **assignment_expression** `m_hFont = NULL`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L33) **assignment_expression** `m_fIsNT = FALSE`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L34) **assignment_expression** `m_fIsXP = FALSE`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L37) **call_expression** `SecureZeroMemory( &osVI, sizeof( OSVERSIONINFO ) )`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L37) **sizeof_expression** `sizeof( OSVERSIONINFO )`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L38) **assignment_expression** `osVI.dwOSVersionInfoSize = sizeof( OSVERSIONINFO )`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L38) **sizeof_expression** `sizeof( OSVERSIONINFO )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L40) **call_expression** `GetVersionEx( &osVI )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L40) **if_statement** `if (GetVersionEx( &osVI )) // OS 버전 정보를 가져옵니다.`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L42) **binary_expression** `osVI.dwPlatformId == VER_PLATFORM_WIN32_NT`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L42) **if_statement** `if( osVI.dwPlatformId == VER_PLATFORM_WIN32_NT )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L44) **assignment_expression** `m_fIsNT = TRUE`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L47) **if_statement** `if(osVI.dwMinorVersion)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L48) **assignment_expression** `m_fIsXP = TRUE`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L53) **binary_expression** `GetVersion() < 0x80000000`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L53) **call_expression** `GetVersion()`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L53) **if_statement** `if (GetVersion() < 0x80000000)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L54) **assignment_expression** `m_fIsNT = TRUE`


### CIMEEdit::~CIMEEdit — [L58–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L58-L62)

`CIMEEdit::~CIMEEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L60) **if_statement** `if (m_hFont)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L61) **call_expression** `DeleteObject(m_hFont)`


### CIMEEdit::GetString — [L64–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L64-L71)

`const char* CIMEEdit::GetString ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L66) **call_expression** `SecureZeroMemory( m_szBufferMbs, sizeof(m_szBufferMbs) )`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L66) **sizeof_expression** `sizeof(m_szBufferMbs)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L67) **binary_expression** `BUFFERSIZE*2`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L67) **binary_expression** `BUFFERSIZE*2+1`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L67) **call_expression** `WideCharToMultiByte ( m_nCodePage, NULL, m_szBuffer, -1, m_szBufferMbs, BUFFERSIZE*2+1, NULL, NULL )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L69) **return_statement** `return m_szBufferMbs;`


### CIMEEdit::SetString — [L73–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L73-L107)

`void CIMEEdit::SetString ( const char* szChange )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L75) **binary_expression** `szChange && strlen(szChange)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L75) **call_expression** `strlen(szChange)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L75) **if_statement** `if ( szChange && strlen(szChange) )`
- [L77–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L77-L82) **call_expression** `MultiByteToWideChar( m_nCodePage, NULL, szChange, -1, m_szBuffer, BUFFERSIZE+1 )`
- [L77–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L77-L82) **init_declarator** `nLen = MultiByteToWideChar( m_nCodePage, NULL, szChange, -1, m_szBuffer, BUFFERSIZE+1 )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L82) **binary_expression** `BUFFERSIZE+1`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L83) **assignment_expression** `m_xCaretPos = nLen-1`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L83) **assignment_expression** `m_xEndPos = m_xInsertPos = m_xCaretPos = nLen-1`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L83) **assignment_expression** `m_xInsertPos = m_xCaretPos = nLen-1`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L83) **binary_expression** `nLen-1`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L87) **call_expression** `ClearBuffer()`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L96) **if_statement** `if( m_fStat )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L99) **assignment_expression** `m_fStat = FALSE`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L102) **binary_expression** `m_dwProperty&IME_PROP_AT_CARET`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L102) **if_statement** `if ( m_dwProperty&IME_PROP_AT_CARET )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L104) **call_expression** `OnImeEndComposition(0,0)`


### CIMEEdit::SetInsertPos — [L109–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L109-L122)

`int CIMEEdit::SetInsertPos( int xPos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L111) **binary_expression** `DXInputString::m_bCaratMove == FALSE`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L111) **if_statement** `if( DXInputString::m_bCaratMove == FALSE )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L112) **return_statement** `return m_xEndPos;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L114) **assignment_expression** `m_xCaretPos = xPos`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L116) **binary_expression** `m_xCaretPos > m_xEndPos`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L116) **if_statement** `if( m_xCaretPos > m_xEndPos )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L117) **assignment_expression** `m_xCaretPos = m_xEndPos`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L119) **assignment_expression** `m_xInsertPos = m_xCaretPos`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L121) **return_statement** `return m_xCaretPos;`


### CIMEEdit::Render — [L134–197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L134-L197)

`HRESULT CIMEEdit::Render ( LPDIRECT3DDEVICEQ pd3dDevice, int x, int y, DWORD dwColor, CD3DFontPar *pFont )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L136) **if_statement** `if ( !pd3dDevice )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L136) **return_statement** `return E_FAIL;`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L136) **unary_expression** `!pd3dDevice`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L137) **if_statement** `if ( !pFont )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L137) **return_statement** `return E_FAIL;`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L137) **unary_expression** `!pFont`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L139) **init_declarator** `nXEnd(0)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L139) **init_declarator** `nXStart(0)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L140) **binary_expression** `BUFFERSIZE+1`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L140) **init_declarator** `uzTempStr[BUFFERSIZE+1]={0}`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L141) **binary_expression** `BUFFERSIZE*2`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L141) **binary_expression** `BUFFERSIZE*2+1`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L141) **init_declarator** `szTempStr[BUFFERSIZE*2+1]={0}`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L143) **call_expression** `GetString()`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L143) **call_expression** `pFont->DrawText ( (float)x, (float)y, dwColor, GetString() )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L143) **cast_expression** `(float)x`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L143) **cast_expression** `(float)y`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L148) **binary_expression** `(m_fStat) && (m_dwProperty&IME_PROP_AT_CARET)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L148) **binary_expression** `(m_fStat) && (m_dwProperty&IME_PROP_AT_CARET) && (m_nLanguage!=KOREAN)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L148) **binary_expression** `m_dwProperty&IME_PROP_AT_CARET`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L148) **binary_expression** `m_nLanguage!=KOREAN`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L148) **if_statement** `if ( (m_fStat) && (m_dwProperty&IME_PROP_AT_CARET) && (m_nLanguage!=KOREAN) )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L151) **binary_expression** `WCHARSIZE * m_xInsertPos`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L151) **call_expression** `memcpy(uzTempStr, m_szBuffer, WCHARSIZE * m_xInsertPos)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L152) **assignment_expression** `uzTempStr[m_xInsertPos] = L"<string>"`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L153) **binary_expression** `BUFFERSIZE*2`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L153) **binary_expression** `BUFFERSIZE*2+1`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L153) **call_expression** `WideCharToMultiByte ( m_nCodePage, NULL, uzTempStr, -1, szTempStr, BUFFERSIZE*2+1, NULL, NULL )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L156) **call_expression** `pFont->GetTextExtent ( szTempStr, sizeExtend )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L157) **assignment_expression** `nXStart = X_INIT + sizeExtend.cx`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L157) **binary_expression** `X_INIT + sizeExtend.cx`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L159) **call_expression** `pFont->GetFontHeight()`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L159) **init_declarator** `dwHeight = pFont->GetFontHeight()`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L164) **assignment_expression** `m_szComStr[m_nComSize/WCHARSIZE] = L"<string>"`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L164) **binary_expression** `m_nComSize/WCHARSIZE`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L166) **binary_expression** `m_nLanguage==JAPANESE`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L166) **if_statement** `if ( m_nLanguage==JAPANESE )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L168) **for_statement** `for (int i = 0; ; i++)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L168) **init_declarator** `i = 0`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L168) **update_expression** `i++`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L170) **binary_expression** `m_dwCompCls[i]==m_nComAttrSize`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L170) **break_statement** `break;`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L170) **if_statement** `if ( m_dwCompCls[i]==m_nComAttrSize )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L172) **binary_expression** `WCHARSIZE * (m_dwCompCls[i+1] - m_dwCompCls[i])`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L172) **binary_expression** `i+1`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L172) **binary_expression** `m_dwCompCls[i+1] - m_dwCompCls[i]`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L172) **call_expression** `memcpy ( uzTempStr, &m_szComStr[m_dwCompCls[i]], WCHARSIZE * (m_dwCompCls[i+1] - m_dwCompCls[i]) )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L173) **assignment_expression** `uzTempStr[m_dwCompCls[i+1]-m_dwCompCls[i]] = L"<string>"`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L173) **binary_expression** `i+1`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L173) **binary_expression** `m_dwCompCls[i+1]-m_dwCompCls[i]`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L174) **binary_expression** `BUFFERSIZE*2`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L174) **binary_expression** `BUFFERSIZE*2+1`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L174) **call_expression** `WideCharToMultiByte ( m_nCodePage, NULL, uzTempStr, -1, szTempStr, BUFFERSIZE*2+1, NULL, NULL )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L177) **call_expression** `pFont->GetTextExtent ( szTempStr, sizeExtend )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L179) **assignment_expression** `nXEnd = nXStart + sizeExtend.cx`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L179) **binary_expression** `nXStart + sizeExtend.cx`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L181) **assignment_expression** `nXStart = nXEnd`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L186) **binary_expression** `BUFFERSIZE*2`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L186) **binary_expression** `BUFFERSIZE*2+1`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L186) **call_expression** `WideCharToMultiByte ( m_nCodePage, NULL, m_szComStr, -1, szTempStr, BUFFERSIZE*2+1, NULL, NULL )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L189) **call_expression** `pFont->GetTextExtent ( szTempStr, sizeExtend )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L191) **assignment_expression** `nXEnd = nXStart + sizeExtend.cx`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L191) **binary_expression** `nXStart + sizeExtend.cx`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L196) **return_statement** `return S_OK;`


### CIMEEdit::OnPaint — [L199–290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L199-L290)

`void CIMEEdit::OnPaint()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L201) **init_declarator** `dc(this)`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L206) **call_expression** `SelectObject(dc, m_hFont)`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L206) **cast_expression** `(HFONT)SelectObject(dc, m_hFont)`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L206) **init_declarator** `pOldFont = (HFONT)SelectObject(dc, m_hFont)`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L208) **binary_expression** `BUFFERSIZE+1`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L208) **init_declarator** `szTempStr[BUFFERSIZE+1]={0}`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L211) **call_expression** `HideCaret()`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L214) **call_expression** `GetClientRect(&rcBounds)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L215) **call_expression** `CBrush::FromHandle((HBRUSH)GetStockObject(WHITE_BRUSH))`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L215) **call_expression** `GetStockObject(WHITE_BRUSH)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L215) **call_expression** `dc.FillRect(&rcBounds, CBrush::FromHandle((HBRUSH)GetStockObject(WHITE_BRUSH)))`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L215) **cast_expression** `(HBRUSH)GetStockObject(WHITE_BRUSH)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L218) **call_expression** `TextOutW(dc, X_INIT, Y_INIT, m_szBuffer, (int)wcslen(m_szBuffer))`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L218) **call_expression** `wcslen(m_szBuffer)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L218) **cast_expression** `(int)wcslen(m_szBuffer)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L220) **call_expression** `dc.GetTextMetrics(&tm)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L223) **binary_expression** `(m_fStat) && (m_dwProperty & IME_PROP_AT_CARET)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L223) **binary_expression** `(m_fStat) && (m_dwProperty & IME_PROP_AT_CARET) && (m_nLanguage != KOREAN)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L223) **binary_expression** `m_dwProperty & IME_PROP_AT_CARET`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L223) **binary_expression** `m_nLanguage != KOREAN`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L223) **if_statement** `if ( (m_fStat) && (m_dwProperty & IME_PROP_AT_CARET) && (m_nLanguage != KOREAN) )`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L226) **binary_expression** `WCHARSIZE * m_xInsertPos`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L226) **call_expression** `memcpy(szTempStr, m_szBuffer, WCHARSIZE * m_xInsertPos)`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L227) **assignment_expression** `szTempStr[m_xInsertPos] = L"<string>"`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L228) **assignment_expression** `nXStart = X_INIT + GetWidthOfString(szTempStr)`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L228) **binary_expression** `X_INIT + GetWidthOfString(szTempStr)`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L228) **call_expression** `GetWidthOfString(szTempStr)`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L229) **binary_expression** `Y_INIT + tm.tmHeight`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L229) **call_expression** `dc.MoveTo(nXStart, Y_INIT + tm.tmHeight)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L232) **assignment_expression** `m_szComStr[m_nComSize / WCHARSIZE] = L"<string>"`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L232) **binary_expression** `m_nComSize / WCHARSIZE`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L234) **binary_expression** `m_nLanguage == JAPANESE`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L234) **if_statement** `if (m_nLanguage == JAPANESE)`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L236) **for_statement** `for (int i = 0; ; i++)`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L236) **init_declarator** `i = 0`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L236) **update_expression** `i++`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L238) **binary_expression** `m_dwCompCls[i] == m_nComAttrSize`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L238) **if_statement** `if (m_dwCompCls[i] == m_nComAttrSize)`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L239) **break_statement** `break;`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L240) **binary_expression** `WCHARSIZE * (m_dwCompCls[i+1] - m_dwCompCls[i])`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L240) **binary_expression** `i+1`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L240) **binary_expression** `m_dwCompCls[i+1] - m_dwCompCls[i]`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L240) **call_expression** `memcpy(szTempStr, &m_szComStr[m_dwCompCls[i]], WCHARSIZE * (m_dwCompCls[i+1] - m_dwCompCls[i]))`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L241) **assignment_expression** `szTempStr[m_dwCompCls[i+1] - m_dwCompCls[i]] = L"<string>"`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L241) **binary_expression** `i+1`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L241) **binary_expression** `m_dwCompCls[i+1] - m_dwCompCls[i]`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L242) **assignment_expression** `nXEnd = nXStart + GetWidthOfString(szTempStr)`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L242) **binary_expression** `nXStart + GetWidthOfString(szTempStr)`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L242) **call_expression** `GetWidthOfString(szTempStr)`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L244) **binary_expression** `m_bComAttr[m_dwCompCls[i]] == 0x00`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L244) **if_statement** `if (m_bComAttr[m_dwCompCls[i]] == 0x00)`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L245) **assignment_expression** `pPen = new CPen(PS_DOT, 1, RGB(0, 0, 0))`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L245) **call_expression** `RGB(0, 0, 0)`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L245) **new_expression** `new CPen(PS_DOT, 1, RGB(0, 0, 0))`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L246) **binary_expression** `m_bComAttr[m_dwCompCls[i]] == 0x01`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L246) **if_statement** `if (m_bComAttr[m_dwCompCls[i]] == 0x01)`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L247) **assignment_expression** `pPen = new CPen(PS_SOLID, 2, RGB(0, 0, 0))`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L247) **call_expression** `RGB(0, 0, 0)`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L247) **new_expression** `new CPen(PS_SOLID, 2, RGB(0, 0, 0))`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L249) **assignment_expression** `pPen = new CPen(PS_SOLID, 1, RGB(0, 0, 0))`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L249) **call_expression** `RGB(0, 0, 0)`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L249) **new_expression** `new CPen(PS_SOLID, 1, RGB(0, 0, 0))`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L251) **assignment_expression** `pOldPen = dc.SelectObject(pPen)`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L251) **call_expression** `dc.SelectObject(pPen)`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L252) **binary_expression** `Y_INIT + tm.tmHeight`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L252) **binary_expression** `nXEnd - 1`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L252) **call_expression** `dc.LineTo(nXEnd - 1, Y_INIT + tm.tmHeight)`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L253) **binary_expression** `Y_INIT + tm.tmHeight`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L253) **binary_expression** `nXEnd + 1`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L253) **call_expression** `dc.MoveTo(nXEnd + 1, Y_INIT + tm.tmHeight)`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L254) **call_expression** `dc.SelectObject(pOldPen)`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L255) **delete_expression** `delete pPen`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L256) **assignment_expression** `nXStart = nXEnd`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L261) **assignment_expression** `nXEnd = nXStart + GetWidthOfString(m_szComStr)`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L261) **binary_expression** `nXStart + GetWidthOfString(m_szComStr)`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L261) **call_expression** `GetWidthOfString(m_szComStr)`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L262) **assignment_expression** `pPen = new CPen(PS_DOT, 1, RGB(0, 0, 0))`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L262) **call_expression** `RGB(0, 0, 0)`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L262) **new_expression** `new CPen(PS_DOT, 1, RGB(0, 0, 0))`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L263) **assignment_expression** `pOldPen = dc.SelectObject(pPen)`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L263) **call_expression** `dc.SelectObject(pPen)`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L264) **binary_expression** `Y_INIT + tm.tmHeight`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L264) **call_expression** `dc.LineTo(nXEnd, Y_INIT + tm.tmHeight)`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L265) **call_expression** `dc.SelectObject(pOldPen)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L266) **delete_expression** `delete pPen`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L271) **if_statement** `if (m_fShowInvert)`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L274) **binary_expression** `WCHARSIZE * m_nInvertStart`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L274) **call_expression** `memcpy(szTempStr, m_szBuffer, WCHARSIZE * m_nInvertStart)`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L275) **assignment_expression** `szTempStr[m_nInvertStart] = L"<string>"`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L276) **assignment_expression** `cRect.top = Y_INIT`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L277) **assignment_expression** `cRect.left = X_INIT + GetWidthOfString(szTempStr)`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L277) **binary_expression** `X_INIT + GetWidthOfString(szTempStr)`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L277) **call_expression** `GetWidthOfString(szTempStr)`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L280) **assignment_expression** `cRect.bottom = cRect.top + tm.tmHeight`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L280) **binary_expression** `cRect.top + tm.tmHeight`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L281) **binary_expression** `WCHARSIZE * (m_nInvertEnd - m_nInvertStart)`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L281) **binary_expression** `m_nInvertEnd - m_nInvertStart`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L281) **call_expression** `memcpy(szTempStr, &m_szBuffer[m_nInvertStart], WCHARSIZE * (m_nInvertEnd - m_nInvertStart))`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L282) **assignment_expression** `szTempStr[m_nInvertEnd - m_nInvertStart] = L"<string>"`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L282) **binary_expression** `m_nInvertEnd - m_nInvertStart`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L283) **assignment_expression** `cRect.right = cRect.left + GetWidthOfString(szTempStr)`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L283) **binary_expression** `cRect.left + GetWidthOfString(szTempStr)`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L283) **call_expression** `GetWidthOfString(szTempStr)`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L285) **call_expression** `dc.InvertRect(cRect)`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L288) **call_expression** `ShowCaret()`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L289) **call_expression** `SelectObject(dc, pOldFont)`


### CIMEEdit::OnSetFocus — [L292–305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L292-L305)

`void CIMEEdit::OnSetFocus(CWnd* pOldWnd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L294) **assignment_expression** `m_bWideCaret = false`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L296) **call_expression** `CreateSolidCaret(1,FONT_HEIGHT)`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L299) **assignment_expression** `m_bEnterKeyDown = false`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L302) **call_expression** `ShowCaretOnView()`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L304) **call_expression** `ShowCaret()`


### CIMEEdit::OnKillFocus — [L307–330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L307-L330)

`void CIMEEdit::OnKillFocus(CWnd* pNewWnd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L312) **assignment_expression** `m_bEnterKeyDown = false`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L315) **call_expression** `HideCaret()`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L318) **call_expression** `Invalidate()`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L321) **binary_expression** `(m_fStat) && (m_nLanguage != KOREAN)`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L321) **binary_expression** `m_nLanguage != KOREAN`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L321) **if_statement** `if ( (m_fStat) && (m_nLanguage != KOREAN) )`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L323) **assignment_expression** `hIMC = ImmGetContext(this->m_hWnd)`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L323) **call_expression** `ImmGetContext(this->m_hWnd)`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L324) **if_statement** `if (hIMC)`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L326) **call_expression** `ImmNotifyIME(hIMC, NI_COMPOSITIONSTR, CPS_COMPLETE, 0)`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L327) **call_expression** `ImmReleaseContext(this->m_hWnd,hIMC)`


### CIMEEdit::ShowCaretOnView — [L332–350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L332-L350)

`void CIMEEdit::ShowCaretOnView()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L334) **binary_expression** `m_xCaretPos + 1`
- [L334–336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L334-L336) **init_declarator** `*szTmpStr = new(wchar_t[m_xCaretPos + 1]); HideCaret()`
- [L334–336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L334-L336) **new_expression** `new(wchar_t[m_xCaretPos + 1]); HideCaret()`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L339) **binary_expression** `WCHARSIZE * (m_xCaretPos)`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L339) **call_expression** `memcpy(szTmpStr, m_szBuffer, WCHARSIZE * (m_xCaretPos))`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L340) **assignment_expression** `szTmpStr[m_xCaretPos] = L"<string>"`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L341) **binary_expression** `X_INIT + GetWidthOfString(szTmpStr)`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L341) **call_expression** `CPoint(X_INIT + GetWidthOfString(szTmpStr), Y_INIT)`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L341) **call_expression** `GetWidthOfString(szTmpStr)`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L341) **call_expression** `SetCaretPos(CPoint(X_INIT + GetWidthOfString(szTmpStr), Y_INIT))`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L342) **call_expression** `ShowCaret()`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L346) **binary_expression** `m_dwProperty & IME_PROP_AT_CARET`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L346) **if_statement** `if ( !(m_dwProperty & IME_PROP_AT_CARET) )`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L346) **unary_expression** `!(m_dwProperty & IME_PROP_AT_CARET)`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L347) **call_expression** `SetCompositionWindowPos()`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L349) **delete_expression** `delete [] szTmpStr`


### CIMEEdit::GetWidthOfString — [L352–363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L352-L363)

`int CIMEEdit::GetWidthOfString(wchar_t *szStr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L355) **init_declarator** `dc(this)`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L356) **call_expression** `SelectObject(dc, m_hFont)`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L356) **cast_expression** `(HFONT)SelectObject(dc, m_hFont)`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L356) **init_declarator** `pOld = (HFONT)SelectObject(dc, m_hFont)`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L358) **call_expression** `GetTextExtentPoint32W(dc, szStr, (int)wcslen(szStr), &Size)`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L358) **call_expression** `wcslen(szStr)`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L358) **cast_expression** `(int)wcslen(szStr)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L360) **call_expression** `SelectObject(dc, pOld)`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L362) **return_statement** `return Size.cx;`


### CIMEEdit::OnImeStartComposition — [L365–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L365-L382)

`void CIMEEdit::OnImeStartComposition(WPARAM, LPARAM)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L368) **binary_expression** `BUFFERSIZE-1`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L368) **binary_expression** `m_xEndPos >= (BUFFERSIZE-1)`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L368) **if_statement** `if (m_xEndPos >= (BUFFERSIZE-1)) // 버퍼를 확인합니다.`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L369) **call_expression** `ClearBuffer()`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L372) **binary_expression** `m_nLanguage == KOREAN`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L372) **if_statement** `if (m_nLanguage == KOREAN)`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L374) **assignment_expression** `m_bWideCaret = true`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L376) **call_expression** `CreateSolidCaret(FONT_WIDTH, FONT_HEIGHT)`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L377) **call_expression** `ShowCaret()`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L381) **binary_expression** `WCHARSIZE * BUFFERSIZE`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L381) **binary_expression** `WCHARSIZE * BUFFERSIZE+1`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L381) **call_expression** `memcpy(m_szBackup, m_szBuffer, WCHARSIZE * BUFFERSIZE+1)`


### CIMEEdit::OnImeComposition — [L384–486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L384-L486)

`BOOL CIMEEdit::OnImeComposition(WPARAM, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L389) **assignment_expression** `hIMC = ImmGetContext(this->m_hWnd)`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L389) **call_expression** `ImmGetContext(this->m_hWnd)`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L390) **binary_expression** `hIMC == NULL`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L390) **if_statement** `if (hIMC == NULL)`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L391) **return_statement** `return TRUE;`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L394) **if_statement** `if (m_fStat)`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L395) **binary_expression** `BUFFERSIZE+1`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L395) **binary_expression** `WCHARSIZE * (BUFFERSIZE+1)`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L395) **call_expression** `memcpy(m_szBuffer, m_szBackup, WCHARSIZE * (BUFFERSIZE+1))`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L397) **binary_expression** `lParam & GCS_RESULTSTR`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L397) **if_statement** `if (lParam & GCS_RESULTSTR)`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L399) **assignment_expression** `m_fShowInvert = FALSE`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L402) **call_expression** `SecureZeroMemory( m_szComStr, sizeof(m_szComStr) )`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L402) **sizeof_expression** `sizeof(m_szComStr)`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L403) **assignment_expression** `m_nComSize = ImmGetCompositionStringW(hIMC, GCS_RESULTSTR, (LPVOID)m_szComStr, WCHARSIZE * (BUFFERSIZE+1))`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L403) **binary_expression** `BUFFERSIZE+1`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L403) **binary_expression** `WCHARSIZE * (BUFFERSIZE+1)`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L403) **call_expression** `ImmGetCompositionStringW(hIMC, GCS_RESULTSTR, (LPVOID)m_szComStr, WCHARSIZE * (BUFFERSIZE+1))`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L403) **cast_expression** `(LPVOID)m_szComStr`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L405) **binary_expression** `m_nComSize > 0`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L405) **if_statement** `if ( m_nComSize > 0)`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L408) **assignment_expression** `nTmpInc = InsertCompStr()`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L408) **call_expression** `InsertCompStr()`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L411) **binary_expression** `BUFFERSIZE+1`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L411) **binary_expression** `WCHARSIZE * (BUFFERSIZE+1)`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L411) **call_expression** `memcpy(m_szBackup, m_szBuffer, WCHARSIZE * (BUFFERSIZE+1))`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L412) **assignment_expression** `m_xEndPos += nTmpInc`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L413) **assignment_expression** `m_xInsertPos += nTmpInc`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L414) **assignment_expression** `m_xCaretPos = m_xInsertPos`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L417) **binary_expression** `lParam & GCS_COMPSTR`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L417) **if_statement** `if (lParam & GCS_COMPSTR)`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L420) **binary_expression** `m_dwProperty & IME_PROP_AT_CARET`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L420) **if_statement** `if ( !(m_dwProperty & IME_PROP_AT_CARET) )`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L420) **unary_expression** `!(m_dwProperty & IME_PROP_AT_CARET)`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L421) **return_statement** `return FALSE;`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L424) **call_expression** `SecureZeroMemory( m_szComStr, sizeof(m_szComStr) )`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L424) **sizeof_expression** `sizeof(m_szComStr)`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L425) **assignment_expression** `m_nComSize = ImmGetCompositionStringW(hIMC, GCS_COMPSTR, (LPVOID)m_szComStr, WCHARSIZE * (BUFFERSIZE+1))`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L425) **binary_expression** `BUFFERSIZE+1`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L425) **binary_expression** `WCHARSIZE * (BUFFERSIZE+1)`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L425) **call_expression** `ImmGetCompositionStringW(hIMC, GCS_COMPSTR, (LPVOID)m_szComStr, WCHARSIZE * (BUFFERSIZE+1))`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L425) **cast_expression** `(LPVOID)m_szComStr`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L427) **binary_expression** `m_nLanguage != KOREAN`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L427) **if_statement** `if (m_nLanguage != KOREAN)`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L430) **binary_expression** `lParam & GCS_COMPATTR`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L430) **if_statement** `if (lParam & GCS_COMPATTR)`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L432) **call_expression** `SecureZeroMemory( m_bComAttr, sizeof(m_bComAttr) )`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L432) **sizeof_expression** `sizeof(m_bComAttr)`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L433) **assignment_expression** `m_nComAttrSize = ImmGetCompositionStringW(hIMC, GCS_COMPATTR, m_bComAttr, sizeof(m_bComAttr))`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L433) **call_expression** `ImmGetCompositionStringW(hIMC, GCS_COMPATTR, m_bComAttr, sizeof(m_bComAttr))`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L433) **sizeof_expression** `sizeof(m_bComAttr)`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L436) **binary_expression** `lParam & GCS_CURSORPOS`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L436) **if_statement** `if (lParam & GCS_CURSORPOS)`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L437) **assignment_expression** `m_nComCursorPos = ImmGetCompositionStringW(hIMC, GCS_CURSORPOS, NULL, 0)`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L437) **call_expression** `ImmGetCompositionStringW(hIMC, GCS_CURSORPOS, NULL, 0)`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L439) **binary_expression** `lParam & GCS_COMPCLAUSE`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L439) **if_statement** `if (lParam & GCS_COMPCLAUSE)`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L441) **call_expression** `SecureZeroMemory( m_dwCompCls, sizeof(m_dwCompCls) )`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L441) **sizeof_expression** `sizeof(m_dwCompCls)`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L442) **call_expression** `ImmGetCompositionStringW(hIMC, GCS_COMPCLAUSE, m_dwCompCls,sizeof(m_dwCompCls))`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L442) **sizeof_expression** `sizeof(m_dwCompCls)`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L445) **binary_expression** `(m_nLanguage == TRADITIONAL_CHINESE) \|\| (m_nLanguage == SIMPLIFIED_CHINESE && !m_fIsXP )`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L445) **binary_expression** `m_nLanguage == SIMPLIFIED_CHINESE`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L445) **binary_expression** `m_nLanguage == SIMPLIFIED_CHINESE && !m_fIsXP`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L445) **binary_expression** `m_nLanguage == TRADITIONAL_CHINESE`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L445) **if_statement** `if ((m_nLanguage == TRADITIONAL_CHINESE) \|\| (m_nLanguage == SIMPLIFIED_CHINESE && !m_fIsXP ))`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L445) **unary_expression** `!m_fIsXP`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L447) **assignment_expression** `m_fShowInvert = TRUE`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L448) **assignment_expression** `nTmpInc = 0`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L449) **assignment_expression** `i = m_nComCursorPos`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L449) **binary_expression** `i < (int)m_nComAttrSize`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L449) **cast_expression** `(int)m_nComAttrSize`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L449) **for_statement** `for (i = m_nComCursorPos; i < (int)m_nComAttrSize; i++)`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L449) **update_expression** `i++`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L451) **binary_expression** `m_bComAttr[i] == 1`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L451) **if_statement** `if (m_bComAttr[i] == 1)`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L452) **update_expression** `nTmpInc++`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L454) **break_statement** `break;`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L456) **assignment_expression** `m_nInvertStart = m_xInsertPos + m_nComCursorPos`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L456) **binary_expression** `m_xInsertPos + m_nComCursorPos`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L457) **assignment_expression** `m_nInvertEnd = m_nInvertStart + nTmpInc`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L457) **binary_expression** `m_nInvertStart + nTmpInc`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L461) **binary_expression** `m_nComSize > 0`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L461) **if_statement** `if (m_nComSize > 0)`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L464) **assignment_expression** `nTmpInc = InsertCompStr()`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L464) **call_expression** `InsertCompStr()`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L466) **binary_expression** `m_nLanguage != KOREAN`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L466) **if_statement** `if (m_nLanguage != KOREAN)`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L468) **binary_expression** `m_nLanguage == JAPANESE`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L468) **if_statement** `if (m_nLanguage == JAPANESE)`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L469) **assignment_expression** `m_xCaretPos = m_xInsertPos + m_nComSize / WCHARSIZE`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L469) **binary_expression** `m_nComSize / WCHARSIZE`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L469) **binary_expression** `m_xInsertPos + m_nComSize / WCHARSIZE`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L471) **assignment_expression** `m_xCaretPos = m_xInsertPos + m_nComCursorPos`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L471) **binary_expression** `m_xInsertPos + m_nComCursorPos`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L478) **assignment_expression** `m_nComSize = 0`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L481) **call_expression** `ImmReleaseContext(this->m_hWnd, hIMC)`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L483) **call_expression** `ShowCaretOnView()`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L484) **call_expression** `Invalidate()`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L485) **return_statement** `return TRUE;`


### CIMEEdit::OnImeEndComposition — [L488–502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L488-L502)

`void CIMEEdit::OnImeEndComposition(WPARAM, LPARAM)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L491) **assignment_expression** `m_fShowInvert = FALSE`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L494) **binary_expression** `m_nLanguage == KOREAN`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L494) **if_statement** `if (m_nLanguage == KOREAN)`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L496) **assignment_expression** `m_bWideCaret = false`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L498) **call_expression** `CreateSolidCaret(1,FONT_HEIGHT)`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L501) **call_expression** `ShowCaret()`


### CIMEEdit::InsertCompStr — [L504–553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L504-L553)

`int CIMEEdit::InsertCompStr()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L508) **binary_expression** `BUFFERSIZE+1`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L508) **init_declarator** `szTmpStr[BUFFERSIZE+1]={0}`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L511) **assignment_expression** `nTmpPos = m_xEndPos - m_xInsertPos`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L511) **binary_expression** `m_xEndPos - m_xInsertPos`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L512) **binary_expression** `WCHARSIZE * nTmpPos`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L512) **call_expression** `memcpy(szTmpStr, &m_szBackup[m_xInsertPos], WCHARSIZE * nTmpPos)`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L513) **assignment_expression** `szTmpStr[nTmpPos] = L"<string>"`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L516) **binary_expression** `(m_nComSize % 2) != 0`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L516) **binary_expression** `m_nComSize % 2`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L516) **if_statement** `if ((m_nComSize % 2) != 0)`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L517) **update_expression** `m_nComSize++`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L518) **assignment_expression** `nTmpInc = m_nComSize / WCHARSIZE`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L518) **binary_expression** `m_nComSize / WCHARSIZE`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L520) **binary_expression** `(m_xEndPos + nTmpInc) < 0`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L520) **binary_expression** `m_xEndPos + nTmpInc`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L520) **if_statement** `if ((m_xEndPos + nTmpInc) < 0)`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L521) **return_statement** `return 0;`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L523) **binary_expression** `(m_xEndPos + nTmpInc) >= BUFFERSIZE`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L523) **binary_expression** `m_xEndPos + nTmpInc`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L523) **if_statement** `if ((m_xEndPos + nTmpInc) >= BUFFERSIZE)`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L525) **binary_expression** `m_xInsertPos > 0`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L525) **if_statement** `if (m_xInsertPos > 0)`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L528) **binary_expression** `BUFFERSIZE+1`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L528) **binary_expression** `WCHARSIZE * (BUFFERSIZE+1)`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L528) **call_expression** `memcpy(m_szBackup, szTmpStr, WCHARSIZE * (BUFFERSIZE+1))`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L529) **call_expression** `ClearBuffer()`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L530) **assignment_expression** `m_xEndPos = nTmpPos`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L535) **assignment_expression** `hIMC = ImmGetContext(this->m_hWnd)`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L535) **call_expression** `ImmGetContext(this->m_hWnd)`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L536) **if_statement** `if (hIMC)`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L538) **call_expression** `ImmNotifyIME(hIMC, NI_COMPOSITIONSTR, CPS_CANCEL, 0)`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L539) **call_expression** `ImmReleaseContext(this->m_hWnd,hIMC)`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L540) **call_expression** `ClearBuffer()`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L546) **call_expression** `memcpy(&m_szBuffer[m_xInsertPos], m_szComStr, m_nComSize)`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L549) **binary_expression** `WCHARSIZE * nTmpPos`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L549) **binary_expression** `m_xInsertPos+nTmpInc`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L549) **call_expression** `memcpy(&m_szBuffer[m_xInsertPos+nTmpInc], szTmpStr, WCHARSIZE * nTmpPos)`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L550) **assignment_expression** `m_szBuffer[m_xEndPos + nTmpInc] = L"<string>"`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L550) **binary_expression** `m_xEndPos + nTmpInc`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L552) **return_statement** `return nTmpInc;`


### CIMEEdit::OnChar — [L555–621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L555-L621)

`void CIMEEdit::OnChar(UINT nChar, UINT nRepCnt, UINT nFlags)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L558) **binary_expression** `BUFFERSIZE+1`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L558) **init_declarator** `szTmpStr[BUFFERSIZE+1]={0}`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L564) **switch_statement** `switch(nChar)`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L567) **call_expression** `_T("<string>")`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L567) **case_statement** `case _T("<string>")`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L570) **assignment_expression** `m_bEnterKeyDown = true`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L572) **break_statement** `break;`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L575) **call_expression** `_T("<string>")`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L575) **case_statement** `case _T("<string>")`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L578) **binary_expression** `m_xInsertPos == 0`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L578) **break_statement** `break;`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L578) **if_statement** `if(m_xInsertPos == 0)`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L579) **assignment_expression** `nTmpDec = GetCombinedCharLength(m_xInsertPos-1)`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L579) **binary_expression** `m_xInsertPos-1`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L579) **call_expression** `GetCombinedCharLength(m_xInsertPos-1)`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L580) **binary_expression** `WCHARSIZE * (m_xEndPos - m_xInsertPos)`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L580) **binary_expression** `m_xEndPos - m_xInsertPos`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L580) **binary_expression** `m_xInsertPos-nTmpDec`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L580) **call_expression** `memcpy(&m_szBuffer[m_xInsertPos-nTmpDec], &m_szBuffer[m_xInsertPos], WCHARSIZE * (m_xEndPos - m_xInsertPos))`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L581) **assignment_expression** `m_xEndPos -= nTmpDec`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L582) **assignment_expression** `m_xInsertPos -= nTmpDec`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L583) **assignment_expression** `m_xCaretPos -= nTmpDec`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L584) **assignment_expression** `m_szBuffer[m_xEndPos] = L"<string>"`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L586) **break_statement** `break;`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L588) **case_statement** `default`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L590) **if_statement** `if( m_bKeyUse )`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L592) **binary_expression** `nChar < TCHAR(0x20)`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L592) **call_expression** `TCHAR(0x20)`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L592) **if_statement** `if (nChar < TCHAR(0x20))`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L593) **break_statement** `break;`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L595) **assignment_expression** `wChar = nChar`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L597) **call_expression** `MultiByteToWideChar(m_nCodePage, 0, (char *)&nChar, 1, &wChar, 2)`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L597) **cast_expression** `(char *)&nChar`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L600) **binary_expression** `BUFFERSIZE-1`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L600) **binary_expression** `m_xEndPos > (BUFFERSIZE-1)`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L600) **if_statement** `if( m_xEndPos > (BUFFERSIZE-1) )`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L601) **call_expression** `ClearBuffer()`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L604) **binary_expression** `WCHARSIZE * (m_xEndPos - m_xInsertPos)`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L604) **binary_expression** `m_xEndPos - m_xInsertPos`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L604) **call_expression** `memcpy(szTmpStr, &m_szBuffer[m_xInsertPos], WCHARSIZE * (m_xEndPos - m_xInsertPos))`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L605) **assignment_expression** `szTmpStr[m_xEndPos - m_xInsertPos] = L"<string>"`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L605) **binary_expression** `m_xEndPos - m_xInsertPos`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L606) **assignment_expression** `m_szBuffer[m_xInsertPos] = wChar`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L607) **binary_expression** `WCHARSIZE * (m_xEndPos - m_xInsertPos)`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L607) **binary_expression** `m_xEndPos - m_xInsertPos`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L607) **binary_expression** `m_xInsertPos+1`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L607) **call_expression** `memcpy(&m_szBuffer[m_xInsertPos+1], szTmpStr, WCHARSIZE * (m_xEndPos - m_xInsertPos))`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L608) **update_expression** `m_xEndPos++`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L609) **update_expression** `m_xInsertPos++`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L610) **update_expression** `m_xCaretPos++`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L611) **assignment_expression** `m_szBuffer[m_xEndPos] = L"<string>"`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L614) **break_statement** `break;`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L617) **binary_expression** `BUFFERSIZE+1`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L617) **binary_expression** `WCHARSIZE * (BUFFERSIZE+1)`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L617) **call_expression** `memcpy( m_szBackup, m_szBuffer, WCHARSIZE * (BUFFERSIZE+1) )`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L619) **call_expression** `ShowCaretOnView()`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L620) **call_expression** `Invalidate()`


### CIMEEdit::OnKeyDown — [L623–676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L623-L676)

`void CIMEEdit::OnKeyDown(UINT nChar, UINT nRepCnt, UINT nFlags)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L628) **binary_expression** `!( m_dwProperty & IME_PROP_AT_CARET ) && m_fStat`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L628) **binary_expression** `m_dwProperty & IME_PROP_AT_CARET`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L628) **if_statement** `if ( !( m_dwProperty & IME_PROP_AT_CARET ) && m_fStat )`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L628) **unary_expression** `!( m_dwProperty & IME_PROP_AT_CARET )`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L629) **return_statement** `return;`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L631) **binary_expression** `DXInputString::m_bCaratMove == FALSE`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L631) **if_statement** `if( DXInputString::m_bCaratMove == FALSE )`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L633) **call_expression** `CEdit::OnKeyDown(nChar, nRepCnt, nFlags)`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L634) **return_statement** `return;`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L637) **switch_statement** `switch( nChar )`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L639) **case_statement** `case VK_LEFT`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L640) **binary_expression** `m_xInsertPos == 0`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L640) **break_statement** `break;`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L640) **if_statement** `if(m_xInsertPos == 0)`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L641) **assignment_expression** `m_xInsertPos -= GetCombinedCharLength( m_xInsertPos - 1 )`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L641) **binary_expression** `m_xInsertPos - 1`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L641) **call_expression** `GetCombinedCharLength( m_xInsertPos - 1 )`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L642) **assignment_expression** `m_xCaretPos = m_xInsertPos`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L643) **call_expression** `ShowCaretOnView()`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L644) **break_statement** `break;`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L646) **case_statement** `case VK_RIGHT`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L647) **binary_expression** `m_xInsertPos == m_xEndPos`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L647) **break_statement** `break;`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L647) **if_statement** `if(m_xInsertPos == m_xEndPos)`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L648) **assignment_expression** `m_xInsertPos += GetCombinedCharLength(m_xInsertPos)`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L648) **call_expression** `GetCombinedCharLength(m_xInsertPos)`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L649) **assignment_expression** `m_xCaretPos = m_xInsertPos`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L650) **call_expression** `ShowCaretOnView()`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L651) **break_statement** `break;`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L653) **case_statement** `case VK_DELETE`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L654) **binary_expression** `(m_xInsertPos == m_xEndPos) \|\| (m_xEndPos > BUFFERSIZE)`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L654) **binary_expression** `m_xEndPos > BUFFERSIZE`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L654) **binary_expression** `m_xInsertPos == m_xEndPos`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L654) **break_statement** `break;`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L654) **if_statement** `if ((m_xInsertPos == m_xEndPos) \|\| (m_xEndPos > BUFFERSIZE))`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L655) **assignment_expression** `nTmpDec = GetCombinedCharLength(m_xInsertPos)`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L655) **call_expression** `GetCombinedCharLength(m_xInsertPos)`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L656) **binary_expression** `WCHARSIZE * (m_xEndPos - m_xInsertPos - nTmpDec)`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L656) **binary_expression** `m_xEndPos - m_xInsertPos`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L656) **binary_expression** `m_xEndPos - m_xInsertPos - nTmpDec`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L656) **binary_expression** `m_xInsertPos+nTmpDec`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L656) **call_expression** `memcpy(&m_szBuffer[m_xInsertPos], &m_szBuffer[m_xInsertPos+nTmpDec], WCHARSIZE * (m_xEndPos - m_xInsertPos - nTmpDec))`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L657) **assignment_expression** `m_xEndPos -= nTmpDec`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L658) **assignment_expression** `m_szBuffer[m_xEndPos] = L"<string>"`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L659) **call_expression** `Invalidate()`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L660) **break_statement** `break;`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L662) **case_statement** `case VK_HOME`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L663) **binary_expression** `m_xInsertPos == 0`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L663) **break_statement** `break;`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L663) **if_statement** `if (m_xInsertPos == 0)`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L664) **assignment_expression** `m_xCaretPos = 0`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L664) **assignment_expression** `m_xInsertPos = m_xCaretPos = 0`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L665) **call_expression** `ShowCaretOnView()`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L666) **break_statement** `break;`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L668) **case_statement** `case VK_END`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L669) **binary_expression** `m_xInsertPos == m_xEndPos`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L669) **break_statement** `break;`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L669) **if_statement** `if (m_xInsertPos == m_xEndPos)`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L670) **assignment_expression** `m_xCaretPos = m_xEndPos`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L670) **assignment_expression** `m_xInsertPos = m_xCaretPos = m_xEndPos`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L671) **call_expression** `ShowCaretOnView()`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L672) **break_statement** `break;`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L675) **call_expression** `CEdit::OnKeyDown(nChar, nRepCnt, nFlags)`


### CIMEEdit::SetIMEMode — [L678–700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L678-L700)

`void CIMEEdit::SetIMEMode ( HWND hWnd, DWORD dwNewConvMode, DWORD dwNewSentMode, BOOL fFlag )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L684) **assignment_expression** `hImc = ImmGetContext(hWnd)`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L684) **call_expression** `ImmGetContext(hWnd)`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L685) **if_statement** `if (hImc)`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L687) **call_expression** `ImmGetConversionStatus ( hImc, &dwConvMode, &dwSentMode )`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L689) **if_statement** `if (fFlag)`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L691) **assignment_expression** `fRet = ImmSetConversionStatus ( hImc, dwConvMode \| dwNewConvMode, dwSentMode \| dwNewSentMode )`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L691) **binary_expression** `dwConvMode \| dwNewConvMode`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L691) **binary_expression** `dwSentMode \| dwNewSentMode`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L691) **call_expression** `ImmSetConversionStatus ( hImc, dwConvMode \| dwNewConvMode, dwSentMode \| dwNewSentMode )`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L695) **binary_expression** `dwConvMode&~dwNewConvMode`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L695) **binary_expression** `dwSentMode&~dwNewSentMode`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L695) **call_expression** `ImmSetConversionStatus ( hImc, dwConvMode&~dwNewConvMode, dwSentMode&~dwNewSentMode )`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L695) **unary_expression** `~dwNewConvMode`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L695) **unary_expression** `~dwNewSentMode`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L698) **call_expression** `ImmReleaseContext ( hWnd, hImc )`


### CIMEEdit::IsNativeMode — [L702–720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L702-L720)

`BOOL CIMEEdit::IsNativeMode ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L704) **call_expression** `GetSafeHwnd()`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L704) **init_declarator** `hWnd = GetSafeHwnd()`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L706) **call_expression** `ImmGetContext(hWnd)`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L706) **init_declarator** `hIMC = ImmGetContext(hWnd)`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L707) **if_statement** `if ( hIMC )`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L711) **call_expression** `ImmGetConversionStatus(hIMC, &dwComposition, &dwSentence)`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L714) **call_expression** `ImmReleaseContext ( hWnd, hIMC )`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L716) **binary_expression** `(dwComposition&IME_CMODE_NATIVE)!=NULL`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L716) **binary_expression** `dwComposition&IME_CMODE_NATIVE`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L716) **if_statement** `if ( (dwComposition&IME_CMODE_NATIVE)!=NULL )`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L716) **return_statement** `return TRUE;`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L719) **return_statement** `return FALSE;`


### CIMEEdit::SetFont — [L722–805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L722-L805)

`void CIMEEdit::SetFont(HKL hKeyboardLayout, LPCTSTR szSelectedFont)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L724) **if_statement** `if (szSelectedFont)`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L728) **call_expression** `StringCchCopy( m_szWFontName, 50, szSelectedFont )`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L729) **call_expression** `WideCharToMultiByte(m_nCodePage, 0, m_szWFontName, -1, (char *)m_szMBFontName, 50, NULL, NULL)`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L729) **cast_expression** `(char *)m_szMBFontName`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L731) **call_expression** `StringCchCopy( m_szMBFontName, 50, szSelectedFont )`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L732) **binary_expression** `(int)strlen(szSelectedFont)+1`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L732) **call_expression** `MultiByteToWideChar(m_nCodePage, 0, (char *)szSelectedFont, (int)strlen(szSelectedFont)+1, m_szWFontName, 50)`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L732) **call_expression** `strlen(szSelectedFont)`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L732) **cast_expression** `(char *)szSelectedFont`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L732) **cast_expression** `(int)strlen(szSelectedFont)`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L738) **binary_expression** `hKeyboardLayout == 0`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L738) **if_statement** `if (hKeyboardLayout == 0)`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L739) **assignment_expression** `hKeyboardLayout = GetKeyboardLayout(0)`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L739) **call_expression** `GetKeyboardLayout(0)`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L741) **call_expression** `LOWORD(hKeyboardLayout)`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L741) **switch_statement** `switch (LOWORD(hKeyboardLayout))`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L743) **assignment_expression** `m_nLanguage = TRADITIONAL_CHINESE`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L743) **break_statement** `break;`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L743) **case_statement** `case LID_TRADITIONAL_CHINESE`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L744) **assignment_expression** `m_nLanguage = JAPANESE`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L744) **break_statement** `break;`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L744) **case_statement** `case LID_JAPANESE`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L745) **assignment_expression** `m_nLanguage = KOREAN`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L745) **break_statement** `break;`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L745) **case_statement** `case LID_KOREAN`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L746) **assignment_expression** `m_nLanguage = SIMPLIFIED_CHINESE`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L746) **break_statement** `break;`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L746) **case_statement** `case LID_SIMPLIFIED_CHINESE`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L747) **assignment_expression** `m_nLanguage = THAILAND`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L747) **break_statement** `break;`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L747) **case_statement** `case LID_THAILAND`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L748) **assignment_expression** `m_nLanguage = VIETNAM`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L748) **break_statement** `break;`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L748) **case_statement** `case LID_VIETNAM`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L749) **assignment_expression** `m_nLanguage = DEFAULT`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L749) **break_statement** `break;`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L749) **case_statement** `default`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L753) **if_statement** `if (m_nLanguage)`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L754) **assignment_expression** `m_nCodePage = CD3DFontPar::nCodePage[m_nLanguage]`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L756) **assignment_expression** `m_nCodePage = GetACP()`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L756) **call_expression** `GetACP()`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L758) **assignment_expression** `m_nCharSet = CD3DFontPar::nCharSet[m_nLanguage]`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L761) **call_expression** `StringCchCopyW( m_szWFontName, 50, (wchar_t *)CD3DFontPar::szDefaultFontName[m_nLanguage] )`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L761) **cast_expression** `(wchar_t *)CD3DFontPar::szDefaultFontName[m_nLanguage]`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L762) **call_expression** `WideCharToMultiByte(m_nCodePage, 0, m_szWFontName, -1, (char *)m_szMBFontName, 50, NULL, NULL)`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L762) **cast_expression** `(char *)m_szMBFontName`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L765) **assignment_expression** `m_dwProperty = ImmGetProperty( hKeyboardLayout, IGP_PROPERTY )`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L765) **call_expression** `ImmGetProperty( hKeyboardLayout, IGP_PROPERTY )`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L769) **if_statement** `if (m_hFont)`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L770) **call_expression** `DeleteObject(m_hFont)`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L773) **if_statement** `if (m_fIsNT)`
- [L775–776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L775-L776) **assignment_expression** `m_hFont = CreateFontW(FONT_WIDTH, 0, 0, 0, FW_NORMAL, FALSE, FALSE, 0, m_nCharSet, OUT_DEFAULT_PRECIS, CLIP_DEFAULT_PRECIS, DEFAULT_QUALITY, FIXED_PITCH\|FF_DONTCARE, m_szWFontName)`
- [L775–776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L775-L776) **call_expression** `CreateFontW(FONT_WIDTH, 0, 0, 0, FW_NORMAL, FALSE, FALSE, 0, m_nCharSet, OUT_DEFAULT_PRECIS, CLIP_DEFAULT_PRECIS, DEFAULT_QUALITY, FIXED_PITCH\|FF_DONTCARE, m_szWFontName)`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L776) **binary_expression** `FIXED_PITCH\|FF_DONTCARE`
- [L780–781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L780-L781) **assignment_expression** `m_hFont = CreateFontA(FONT_WIDTH, 0, 0, 0, FW_NORMAL, FALSE, FALSE, 0, m_nCharSet, OUT_DEFAULT_PRECIS, CLIP_DEFAULT_PRECIS, DEFAULT_QUALITY, FIXED_PITCH\|FF_DONTCARE, m_szMBFontName)`
- [L780–781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L780-L781) **call_expression** `CreateFontA(FONT_WIDTH, 0, 0, 0, FW_NORMAL, FALSE, FALSE, 0, m_nCharSet, OUT_DEFAULT_PRECIS, CLIP_DEFAULT_PRECIS, DEFAULT_QUALITY, FIXED_PITCH\|FF_DONTCARE, m_szMBFontName)`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L781) **binary_expression** `FIXED_PITCH\|FF_DONTCARE`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L785) **if_statement** `if (!m_hFont)`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L785) **unary_expression** `!m_hFont`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L788) **call_expression** `StringCchCopyW( m_szWFontName, 50, (wchar_t *)CD3DFontPar::szDefaultFontName[DEFAULT] )`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L788) **cast_expression** `(wchar_t *)CD3DFontPar::szDefaultFontName[DEFAULT]`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L789) **call_expression** `WideCharToMultiByte(m_nCodePage, 0, m_szWFontName, -1, (char *)m_szMBFontName, 50, NULL, NULL)`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L789) **cast_expression** `(char *)m_szMBFontName`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L791) **if_statement** `if (m_fIsNT)`
- [L793–794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L793-L794) **assignment_expression** `m_hFont = CreateFontW(FONT_WIDTH, 0, 0, 0, FW_NORMAL, FALSE, FALSE, 0, m_nCharSet, OUT_DEFAULT_PRECIS, CLIP_DEFAULT_PRECIS, DEFAULT_QUALITY, FIXED_PITCH\|FF_DONTCARE, m_szWFontName)`
- [L793–794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L793-L794) **call_expression** `CreateFontW(FONT_WIDTH, 0, 0, 0, FW_NORMAL, FALSE, FALSE, 0, m_nCharSet, OUT_DEFAULT_PRECIS, CLIP_DEFAULT_PRECIS, DEFAULT_QUALITY, FIXED_PITCH\|FF_DONTCARE, m_szWFontName)`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L794) **binary_expression** `FIXED_PITCH\|FF_DONTCARE`
- [L798–799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L798-L799) **assignment_expression** `m_hFont = CreateFontA(FONT_WIDTH, 0, 0, 0, FW_NORMAL, FALSE, FALSE, 0, m_nCharSet, OUT_DEFAULT_PRECIS, CLIP_DEFAULT_PRECIS, DEFAULT_QUALITY, FIXED_PITCH\|FF_DONTCARE, m_szMBFontName)`
- [L798–799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L798-L799) **call_expression** `CreateFontA(FONT_WIDTH, 0, 0, 0, FW_NORMAL, FALSE, FALSE, 0, m_nCharSet, OUT_DEFAULT_PRECIS, CLIP_DEFAULT_PRECIS, DEFAULT_QUALITY, FIXED_PITCH\|FF_DONTCARE, m_szMBFontName)`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L799) **binary_expression** `FIXED_PITCH\|FF_DONTCARE`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L803) **call_expression** `ShowCaretOnView()`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L804) **call_expression** `Invalidate()`


### CIMEEdit::GetCombinedCharLength — [L807–824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L807-L824)

`int CIMEEdit::GetCombinedCharLength(int nTmpPos)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L809) **init_declarator** `nRet = 1`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L812) **assignment_expression** `i = 0`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L812) **binary_expression** `i <= nTmpPos`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L812) **for_statement** `for (i = 0; i <= nTmpPos; i++)`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L812) **update_expression** `i++`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L814) **binary_expression** `(0xD800 <= m_szBuffer[i]) && (m_szBuffer[i] <= 0xDBFF)`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L814) **binary_expression** `0xD800 <= m_szBuffer[i]`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L814) **binary_expression** `m_szBuffer[i] <= 0xDBFF`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L814) **if_statement** `if ((0xD800 <= m_szBuffer[i]) && (m_szBuffer[i] <= 0xDBFF))`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L816) **assignment_expression** `nRet = 2`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L817) **update_expression** `++i`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L820) **assignment_expression** `nRet = 1`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L823) **return_statement** `return nRet;`


### CIMEEdit::ClearBuffer — [L826–831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L826-L831)

`void CIMEEdit::ClearBuffer()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L828) **call_expression** `SecureZeroMemory( m_szBuffer, sizeof(m_szBuffer) )`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L828) **sizeof_expression** `sizeof(m_szBuffer)`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L830) **assignment_expression** `m_xCaretPos = 0`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L830) **assignment_expression** `m_xEndPos = m_xInsertPos = m_xCaretPos = 0`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L830) **assignment_expression** `m_xInsertPos = m_xCaretPos = 0`


### CIMEEdit::SetCandiDateWindowPos — [L833–852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L833-L852)

`void CIMEEdit::SetCandiDateWindowPos()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L836) **init_declarator** `dc(this)`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L840) **assignment_expression** `hIMC = ImmGetContext(this->m_hWnd)`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L840) **call_expression** `ImmGetContext(this->m_hWnd)`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L841) **if_statement** `if (hIMC)`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L843) **call_expression** `dc.GetTextMetrics(&tm)`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L845) **assignment_expression** `Candidate.dwIndex = 0`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L846) **assignment_expression** `Candidate.dwStyle = CFS_EXCLUDE`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L848) **call_expression** `ImmSetCandidateWindow(hIMC, &Candidate)`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L849) **call_expression** `ImmReleaseContext(this->m_hWnd,hIMC)`


### CIMEEdit::SetCompositionWindowPos — [L853–871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L853-L871)

`void CIMEEdit::SetCompositionWindowPos()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L859) **assignment_expression** `hIMC = ImmGetContext(this->m_hWnd)`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L859) **call_expression** `ImmGetContext(this->m_hWnd)`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L860) **if_statement** `if (hIMC)`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L863) **assignment_expression** `point = GetCaretPos()`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L863) **call_expression** `GetCaretPos()`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L864) **assignment_expression** `Composition.dwStyle = CFS_POINT`
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L865) **assignment_expression** `Composition.ptCurrentPos.x = point.x`
- [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L866) **assignment_expression** `Composition.ptCurrentPos.y = point.y`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L867) **call_expression** `ImmSetCompositionWindow(hIMC, &Composition)`
- [L869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L869) **call_expression** `ImmReleaseContext(this->m_hWnd,hIMC)`


### CIMEEdit::WindowProc — [L873–964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L873-L964)

`LRESULT CIMEEdit::WindowProc(UINT message, WPARAM wParam, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L875) **switch_statement** `switch (message)`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L878) **case_statement** `case WM_INPUTLANGCHANGE`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L886) **call_expression** `SetFont((HKL) lParam, NULL)`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L886) **cast_expression** `(HKL) lParam`
- [L887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L887) **call_expression** `Invalidate()`
- [L888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L888) **call_expression** `ShowCaretOnView()`
- [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L893) **break_statement** `break;`
- [L896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L896) **case_statement** `case WM_IME_STARTCOMPOSITION`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L899) **assignment_expression** `m_fStat = TRUE`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L902) **binary_expression** `m_dwProperty & IME_PROP_AT_CARET`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L902) **if_statement** `if ( !(m_dwProperty & IME_PROP_AT_CARET) )`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L902) **unary_expression** `!(m_dwProperty & IME_PROP_AT_CARET)`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L903) **break_statement** `break;`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L905) **call_expression** `OnImeStartComposition(wParam, lParam)`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L907) **return_statement** `return 0l;`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L910) **case_statement** `case WM_IME_COMPOSITION`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L912) **call_expression** `OnImeComposition(wParam, lParam)`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L912) **if_statement** `if (OnImeComposition(wParam, lParam))`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L913) **return_statement** `return 0l;`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L916) **break_statement** `break;`
- [L919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L919) **case_statement** `case WM_IME_ENDCOMPOSITION`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L922) **assignment_expression** `m_fStat = FALSE`
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L925) **binary_expression** `m_dwProperty & IME_PROP_AT_CARET`
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L925) **if_statement** `if ( !(m_dwProperty & IME_PROP_AT_CARET) )`
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L925) **unary_expression** `!(m_dwProperty & IME_PROP_AT_CARET)`
- [L926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L926) **break_statement** `break;`
- [L928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L928) **call_expression** `OnImeEndComposition(wParam, lParam)`
- [L930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L930) **return_statement** `return 0l;`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L932) **case_statement** `case WM_IME_NOTIFY`
- [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L933) **switch_statement** `switch (wParam)`
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L936) **case_statement** `case IMN_OPENCANDIDATE`
- [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L937) **binary_expression** `m_nLanguage == JAPANESE`
- [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L937) **if_statement** `if (m_nLanguage == JAPANESE)`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L938) **call_expression** `SetCandiDateWindowPos()`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L939) **break_statement** `break;`
- [L952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L952) **break_statement** `break;`
- [L963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L963) **call_expression** `CEdit::WindowProc(message, wParam, lParam)`
- [L963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L963) **return_statement** `return CEdit::WindowProc(message, wParam, lParam);`


### CIMEEdit::CheckEnterKeyDown — [L966–972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L966-L972)

`bool CIMEEdit::CheckEnterKeyDown ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L968) **init_declarator** `bKEYDOWN = m_bEnterKeyDown`
- [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L969) **assignment_expression** `m_bEnterKeyDown = false`
- [L971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L971) **return_statement** `return bKEYDOWN;`


## Global, member initializer and inline expression evidence
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L124) **call_expression** `BEGIN_MESSAGE_MAP(CIMEEdit, CEdit)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L126) **call_expression** `ON_WM_PAINT()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L127) **call_expression** `ON_WM_CHAR()`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L128) **call_expression** `ON_WM_SETFOCUS()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L129) **call_expression** `ON_WM_KILLFOCUS()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L130) **call_expression** `ON_WM_KEYDOWN()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L132) **call_expression** `END_MESSAGE_MAP()`


## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L124)
- [`CPoint`](../../../symbols/17.md#sym-17ed3c080468711fa2d813c6c7d65103fd166a39): [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L341)
- [`ClearBuffer`](../../../symbols/ea.md#sym-eaee8b2b4f6198c36e09e8b48472c1a1cbe1764a): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L87), [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L369), [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L529), [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L540), [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L601)
- [`CreateFontA`](../../../symbols/d1.md#sym-d1ff332b5b1ed13f1b56061c1d5d3251bf3a72a4): [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L780), [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L798)
- [`CreateFontW`](../../../symbols/60.md#sym-604556966f01ebc6cf9a79fee28cc714fa6201ef): [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L775), [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L793)
- [`CreateSolidCaret`](../../../symbols/e0.md#sym-e0c7fa7b2e6b12a53809bcded97b98d68ca6dd0b): [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L296), [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L376), [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L498)
- [`DeleteObject`](../../../symbols/a9.md#sym-a91593f68233e0621ab90da126db0c60e234af92): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L61), [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L770)
- [`DrawText`](../../../symbols/a4.md#sym-a477d229f26d02c9303be98474e64b188ad86163): [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L143)
- [`END_MESSAGE_MAP`](../../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L132)
- [`FillRect`](../../../symbols/3e.md#sym-3e6845a88325da068c43c84b9f0ee34991c25134): [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L215)
- [`FromHandle`](../../../symbols/28.md#sym-28b0e84cc1e8376d9986e7d34b6e0bf455906c3b): [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L215)
- [`GetACP`](../../../symbols/f3.md#sym-f30562fcd4bc019fdd98e3f16e245e7078906f3f): [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L756)
- [`GetCaretPos`](../../../symbols/37.md#sym-37a481f34367b5da357283b5fc68b684ba2b5baf): [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp#L863)
