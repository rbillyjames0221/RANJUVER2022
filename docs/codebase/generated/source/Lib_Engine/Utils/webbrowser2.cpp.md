# RanSource/Lib_Engine/Utils/webbrowser2.cpp

Source: [RanSource/Lib_Engine/Utils/webbrowser2.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp)

- Encoding: `utf-8-sig`; lines: 509
- Parsed function definitions: 67; syntax errors: 7
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L8) `webbrowser2.h` — relative-exact: [RanSource/Lib_Engine/Utils/webbrowser2.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.h)

## Types, fields, declarations, enumerators and macros
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L11-L12) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L10) `#ifdef _DEBUG`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L11) `#define new DEBUG_NEW`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L12) `#endif`

## Function list
- [L31–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L31-L34) `CWebBrowser2::CWebBrowser2() : m_bIsLoad ( false )` → [`CWebBrowser2`](../../../symbols/e3.md#sym-e3f5e4f3345e462875839e5076ed3c1826681525)
- [L36–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L36-L38) `CWebBrowser2::~CWebBrowser2()` → [`~CWebBrowser2`](../../../symbols/4d.md#sym-4dec4c5690e8a568a589878a3dab147ac7c48e32)
- [L40–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L40-L43) `void CWebBrowser2::GoBack()` → [`GoBack`](../../../symbols/a9.md#sym-a94f65fd984aa12b0025cf04b41ff8d23841cf70)
- [L45–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L45-L48) `void CWebBrowser2::GoForward()` → [`GoForward`](../../../symbols/18.md#sym-181ad5bce62b0f9b9bab77dc193c58413ff66297)
- [L50–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L50-L53) `void CWebBrowser2::GoHome()` → [`GoHome`](../../../symbols/30.md#sym-30cc035c2bcec7d2f84a9bbb47e2d1a6b34198d1)
- [L55–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L55-L58) `void CWebBrowser2::GoSearch()` → [`GoSearch`](../../../symbols/f9.md#sym-f9cde1123a91e9a9dd3a31ae96423f74a4486e71)
- [L60–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L60-L66) `void CWebBrowser2::Navigate(LPCTSTR URL, VARIANT* Flags, VARIANT* TargetFrameName, VARIANT* PostData, VARIANT* Headers)` → [`Navigate`](../../../symbols/1e.md#sym-1eee3afea23e1e3421fe73f20203d3b7328b6999)
- [L68–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L68-L71) `void CWebBrowser2::Refresh()` → [`Refresh`](../../../symbols/56.md#sym-56e3badc4e6c5cc95e0ea5a9a878b9bd09f319d4)
- [L73–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L73-L79) `void CWebBrowser2::Refresh2(VARIANT* Level)` → [`Refresh2`](../../../symbols/19.md#sym-1926afe80d2f1c9e7255f56bd1304be6d849fe43)
- [L81–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L81-L84) `void CWebBrowser2::Stop()` → [`Stop`](../../../symbols/9e.md#sym-9e253470c876ee6d5c720eb777aeb82d4c26e28f)
- [L86–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L86-L91) `LPDISPATCH CWebBrowser2::GetApplication()` → [`GetApplication`](../../../symbols/00.md#sym-002baa634a2a0089c7f4fe90957bf1607adfab33)
- [L93–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L93-L98) `LPDISPATCH CWebBrowser2::GetParent()` → [`GetParent`](../../../symbols/7f.md#sym-7f3ad117787a4da60ab94bbb28a9a48439a095cf)
- [L100–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L100-L105) `LPDISPATCH CWebBrowser2::GetContainer()` → [`GetContainer`](../../../symbols/1c.md#sym-1cc1ee76009352d502288fd1462746c6402d6510)
- [L107–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L107-L112) `LPDISPATCH CWebBrowser2::GetDocument()` → [`GetDocument`](../../../symbols/06.md#sym-06dbdbffd00fbf9e4a21d8a8c4f5261614b2313d)
- [L114–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L114-L119) `BOOL CWebBrowser2::GetTopLevelContainer()` → [`GetTopLevelContainer`](../../../symbols/4e.md#sym-4e9bdd268ef72d61c1fb6d133f017032605ad23b)
- [L121–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L121-L126) `CString CWebBrowser2::GetType()` → [`GetType`](../../../symbols/8c.md#sym-8c906d9e0e2439238b3263e087aee3d98fa86dea)
- [L128–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L128-L133) `long CWebBrowser2::GetLeft()` → [`GetLeft`](../../../symbols/88.md#sym-88f8bcb0037bb1afd4f4db7a63b1f69dbdccb4b3)
- [L135–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L135-L141) `void CWebBrowser2::SetLeft(long nNewValue)` → [`SetLeft`](../../../symbols/3e.md#sym-3e657af598344b182a35fa8cefeb8a519e51b6ba)
- [L143–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L143-L148) `long CWebBrowser2::GetTop()` → [`GetTop`](../../../symbols/4a.md#sym-4ae2322319f44e6ff4733ecb2065ad9a70d57ad4)
- [L150–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L150-L156) `void CWebBrowser2::SetTop(long nNewValue)` → [`SetTop`](../../../symbols/fc.md#sym-fc40433cfbf2ae0ded6cdaa8778522372c0ab03d)
- [L158–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L158-L163) `long CWebBrowser2::GetWidth()` → [`GetWidth`](../../../symbols/11.md#sym-11aea8bdac098618f22f82dac0a882d515635a40)
- [L165–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L165-L171) `void CWebBrowser2::SetWidth(long nNewValue)` → [`SetWidth`](../../../symbols/f4.md#sym-f4ab14dc84360aa05b99b0ada04687ace12ff664)
- [L173–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L173-L178) `long CWebBrowser2::GetHeight()` → [`GetHeight`](../../../symbols/86.md#sym-869452f1b850ce6c1f8bb9ef1e140cfd74a2062d)
- [L180–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L180-L186) `void CWebBrowser2::SetHeight(long nNewValue)` → [`SetHeight`](../../../symbols/b1.md#sym-b1cf8a71c87a2a87fcc1e87d1202c07ce7b06667)
- [L188–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L188-L193) `CString CWebBrowser2::GetLocationName()` → [`GetLocationName`](../../../symbols/42.md#sym-42a96eeb638b981f34404df231790d9bb3cf9dbe)
- [L195–200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L195-L200) `CString CWebBrowser2::GetLocationURL()` → [`GetLocationURL`](../../../symbols/fd.md#sym-fd5ce99cce3ebf895258459a2f2012aba9b6a360)
- [L202–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L202-L207) `BOOL CWebBrowser2::GetBusy()` → [`GetBusy`](../../../symbols/1f.md#sym-1f36a6cd51a13620fe3bf592b1460310246c439b)
- [L209–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L209-L212) `void CWebBrowser2::Quit()` → [`Quit`](../../../symbols/1a.md#sym-1a2285d8881f226e13430515a9dd2b9fb6294200)
- [L214–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L214-L220) `void CWebBrowser2::ClientToWindow(long* pcx, long* pcy)` → [`ClientToWindow`](../../../symbols/de.md#sym-de9c53bec8ea493cddf4ccdcae424da2b75c1cdf)
- [L222–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L222-L228) `void CWebBrowser2::PutProperty(LPCTSTR Property_, const VARIANT& vtValue)` → [`PutProperty`](../../../symbols/49.md#sym-49e58d30cd2756d0b5d21b95040eda06f2f0bf3a)
- [L230–238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L230-L238) `VARIANT CWebBrowser2::GetProperty_(LPCTSTR Property_)` → [`GetProperty_`](../../../symbols/dc.md#sym-dc4cc54f15540d6976a16b1fca23026788493abc)
- [L240–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L240-L245) `CString CWebBrowser2::GetName()` → [`GetName`](../../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6)
- [L247–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L247-L252) `long CWebBrowser2::GetHwnd()` → [`GetHwnd`](../../../symbols/cd.md#sym-cdb3a5d9d82084cbf015ed0fef969d99dc49a0f5)
- [L254–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L254-L259) `CString CWebBrowser2::GetFullName()` → [`GetFullName`](../../../symbols/dd.md#sym-ddf36c1ff38f584216ba14d7d7563f273a7d428c)
- [L261–266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L261-L266) `CString CWebBrowser2::GetPath()` → [`GetPath`](../../../symbols/24.md#sym-241f3f5263723308529730fbb2229f7d5728b040)
- [L268–273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L268-L273) `BOOL CWebBrowser2::GetVisible()` → [`GetVisible`](../../../symbols/69.md#sym-69da4809286a78aa09dc2c1878a669e7a3476643)
- [L275–281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L275-L281) `void CWebBrowser2::SetVisible(BOOL bNewValue)` → [`SetVisible`](../../../symbols/19.md#sym-19f15895242ad6c608ff4102167b638230ec327a)
- [L283–288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L283-L288) `BOOL CWebBrowser2::GetStatusBar()` → [`GetStatusBar`](../../../symbols/a7.md#sym-a767b4da8c38554128c40f85131108c2b3d210ee)
- [L290–296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L290-L296) `void CWebBrowser2::SetStatusBar(BOOL bNewValue)` → [`SetStatusBar`](../../../symbols/d8.md#sym-d8cfde2ff284e46ee353fdaff2d5a6b6979866e1)
- [L298–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L298-L303) `CString CWebBrowser2::GetStatusText()` → [`GetStatusText`](../../../symbols/6f.md#sym-6f906a097890a8100577f5933bc1538cc166dfed)
- [L305–311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L305-L311) `void CWebBrowser2::SetStatusText(LPCTSTR lpszNewValue)` → [`SetStatusText`](../../../symbols/9a.md#sym-9a5a8be1f5ab82352cf45181dce6572ba521d4e8)
- [L313–318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L313-L318) `long CWebBrowser2::GetToolBar()` → [`GetToolBar`](../../../symbols/06.md#sym-06bff436eb23e2d87a833ec220f07eddf7a4a81f)
- [L320–326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L320-L326) `void CWebBrowser2::SetToolBar(long nNewValue)` → [`SetToolBar`](../../../symbols/bd.md#sym-bd0823c5b05cec0fd75c117db8e0eec770be7df7)
- [L328–333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L328-L333) `BOOL CWebBrowser2::GetMenuBar()` → [`GetMenuBar`](../../../symbols/53.md#sym-5334223a7f0851fdff34f85ab4f7544b7fa81fd7)
- [L335–341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L335-L341) `void CWebBrowser2::SetMenuBar(BOOL bNewValue)` → [`SetMenuBar`](../../../symbols/94.md#sym-94c53fe5ac65c9db6edc883f086d87d94a1429a4)
- [L343–348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L343-L348) `BOOL CWebBrowser2::GetFullScreen()` → [`GetFullScreen`](../../../symbols/f1.md#sym-f1b5ec6fd7dd2aae832fe8fff6d24f67eeee17d4)
- [L350–356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L350-L356) `void CWebBrowser2::SetFullScreen(BOOL bNewValue)` → [`SetFullScreen`](../../../symbols/90.md#sym-902a9cd0a5cb464be0648a3994f9f8ac82fa9546)
- [L358–364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L358-L364) `void CWebBrowser2::Navigate2(VARIANT* URL, VARIANT* Flags, VARIANT* TargetFrameName, VARIANT* PostData, VARIANT* Headers)` → [`Navigate2`](../../../symbols/27.md#sym-27326a47867470eceddce03c5daa360e65be4ac7)
- [L366–374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L366-L374) `long CWebBrowser2::QueryStatusWB(long cmdID)` → [`QueryStatusWB`](../../../symbols/a9.md#sym-a937b02020bc4a46168864fa1af6ef444767a28a)
- [L376–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L376-L382) `void CWebBrowser2::ExecWB(long cmdID, long cmdexecopt, VARIANT* pvaIn, VARIANT* pvaOut)` → [`ExecWB`](../../../symbols/f5.md#sym-f5cd5b945e9c0912da4f25a384bba5de45d0a5a0)
- [L384–390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L384-L390) `void CWebBrowser2::ShowBrowserBar(VARIANT* pvaClsid, VARIANT* pvarShow, VARIANT* pvarSize)` → [`ShowBrowserBar`](../../../symbols/2c.md#sym-2cf99ab74e69d04c56dfd19ff4f80c185dca7bfc)
- [L392–397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L392-L397) `long CWebBrowser2::GetReadyState()` → [`GetReadyState`](../../../symbols/75.md#sym-7553f31da559a41332a245a9d9c601ec7de2c5c8)
- [L399–404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L399-L404) `BOOL CWebBrowser2::GetOffline()` → [`GetOffline`](../../../symbols/3c.md#sym-3ccbf3888c7d402bbd1b552e3b53e7ebc1f84192)
- [L406–412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L406-L412) `void CWebBrowser2::SetOffline(BOOL bNewValue)` → [`SetOffline`](../../../symbols/3b.md#sym-3b238275e8e3b193a7d300aed60d64b1a50d847c)
- [L414–419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L414-L419) `BOOL CWebBrowser2::GetSilent()` → [`GetSilent`](../../../symbols/a5.md#sym-a5bd77a5d977658bd4ed10975d6a155c2e137609)
- [L421–427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L421-L427) `void CWebBrowser2::SetSilent(BOOL bNewValue)` → [`SetSilent`](../../../symbols/6c.md#sym-6c6586bfcae69fd01e9073ade8dccf71f63ccee8)
- [L429–434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L429-L434) `BOOL CWebBrowser2::GetRegisterAsBrowser()` → [`GetRegisterAsBrowser`](../../../symbols/1b.md#sym-1b8dfb1a285078059b481f63967d3494387ed9bb)
- [L436–442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L436-L442) `void CWebBrowser2::SetRegisterAsBrowser(BOOL bNewValue)` → [`SetRegisterAsBrowser`](../../../symbols/ca.md#sym-ca4a9ca822cf7e6db6a342c5d8b253a8d37858df)
- [L444–449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L444-L449) `BOOL CWebBrowser2::GetRegisterAsDropTarget()` → [`GetRegisterAsDropTarget`](../../../symbols/53.md#sym-533acc0d800ba0d41d30209030ed0ff2a11972ee)
- [L451–457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L451-L457) `void CWebBrowser2::SetRegisterAsDropTarget(BOOL bNewValue)` → [`SetRegisterAsDropTarget`](../../../symbols/ec.md#sym-ecc462b807c8e363041b3c8d6d1dc6d8f097ad48)
- [L459–464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L459-L464) `BOOL CWebBrowser2::GetTheaterMode()` → [`GetTheaterMode`](../../../symbols/02.md#sym-02ab3e84c43be4af5bad24199816f001f4447d2d)
- [L466–472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L466-L472) `void CWebBrowser2::SetTheaterMode(BOOL bNewValue)` → [`SetTheaterMode`](../../../symbols/84.md#sym-84e086dfe27f014bc7ebdcf22e063394bc982c54)
- [L474–479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L474-L479) `BOOL CWebBrowser2::GetAddressBar()` → [`GetAddressBar`](../../../symbols/c6.md#sym-c6bd8e9437dac611b2656de909462a0fde1e2a53)
- [L481–487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L481-L487) `void CWebBrowser2::SetAddressBar(BOOL bNewValue)` → [`SetAddressBar`](../../../symbols/32.md#sym-32f1b20719c60e2569465875e8b77bdc1acb0e2d)
- [L489–494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L489-L494) `BOOL CWebBrowser2::GetResizable()` → [`GetResizable`](../../../symbols/8b.md#sym-8bcb1e90d310e767872e93310204899bcf84e3e7)
- [L496–502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L496-L502) `void CWebBrowser2::SetResizable(BOOL bNewValue)` → [`SetResizable`](../../../symbols/58.md#sym-58b507fba569b09fee9b69ececa40373d4825eca)
- [L504–508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L504-L508) `void CWebBrowser2::OnDocumentComplete(LPDISPATCH pDisp, VARIANT FAR* URL)` → [`OnDocumentComplete`](../../../symbols/2d.md#sym-2ddc45be3ceea3d40c57f594e7c195f118423a90)

### CWebBrowser2::CWebBrowser2 — [L31–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L31-L34)

`CWebBrowser2::CWebBrowser2() : m_bIsLoad ( false )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CWebBrowser2::~CWebBrowser2 — [L36–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L36-L38)

`CWebBrowser2::~CWebBrowser2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CWebBrowser2::GoBack — [L40–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L40-L43)

`void CWebBrowser2::GoBack()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L42) **call_expression** `InvokeHelper(0x64, DISPATCH_METHOD, VT_EMPTY, NULL, NULL)`

### CWebBrowser2::GoForward — [L45–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L45-L48)

`void CWebBrowser2::GoForward()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L47) **call_expression** `InvokeHelper(0x65, DISPATCH_METHOD, VT_EMPTY, NULL, NULL)`

### CWebBrowser2::GoHome — [L50–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L50-L53)

`void CWebBrowser2::GoHome()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L52) **call_expression** `InvokeHelper(0x66, DISPATCH_METHOD, VT_EMPTY, NULL, NULL)`

### CWebBrowser2::GoSearch — [L55–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L55-L58)

`void CWebBrowser2::GoSearch()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L57) **call_expression** `InvokeHelper(0x67, DISPATCH_METHOD, VT_EMPTY, NULL, NULL)`

### CWebBrowser2::Navigate — [L60–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L60-L66)

`void CWebBrowser2::Navigate(LPCTSTR URL, VARIANT* Flags, VARIANT* TargetFrameName, VARIANT* PostData, VARIANT* Headers)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L62–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L62-L63) **init_declarator** `parms[] = VTS_BSTR VTS_PVARIANT VTS_PVARIANT VTS_PVARIANT VTS_PVARIANT`
- [L64–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L64-L65) **call_expression** `InvokeHelper(0x68, DISPATCH_METHOD, VT_EMPTY, NULL, parms, URL, Flags, TargetFrameName, PostData, Headers)`

### CWebBrowser2::Refresh — [L68–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L68-L71)

`void CWebBrowser2::Refresh()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L70) **call_expression** `InvokeHelper(DISPID_REFRESH, DISPATCH_METHOD, VT_EMPTY, NULL, NULL)`

### CWebBrowser2::Refresh2 — [L73–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L73-L79)

`void CWebBrowser2::Refresh2(VARIANT* Level)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L75–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L75-L76) **init_declarator** `parms[] = VTS_PVARIANT`
- [L77–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L77-L78) **call_expression** `InvokeHelper(0x69, DISPATCH_METHOD, VT_EMPTY, NULL, parms, Level)`

### CWebBrowser2::Stop — [L81–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L81-L84)

`void CWebBrowser2::Stop()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L83) **call_expression** `InvokeHelper(0x6a, DISPATCH_METHOD, VT_EMPTY, NULL, NULL)`

### CWebBrowser2::GetApplication — [L86–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L86-L91)

`LPDISPATCH CWebBrowser2::GetApplication()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L89) **call_expression** `InvokeHelper(0xc8, DISPATCH_PROPERTYGET, VT_DISPATCH, (void*)&result, NULL)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L89) **cast_expression** `(void*)&result`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L90) **return_statement** `return result;`

### CWebBrowser2::GetParent — [L93–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L93-L98)

`LPDISPATCH CWebBrowser2::GetParent()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L96) **call_expression** `InvokeHelper(0xc9, DISPATCH_PROPERTYGET, VT_DISPATCH, (void*)&result, NULL)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L96) **cast_expression** `(void*)&result`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L97) **return_statement** `return result;`

### CWebBrowser2::GetContainer — [L100–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L100-L105)

`LPDISPATCH CWebBrowser2::GetContainer()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L103) **call_expression** `InvokeHelper(0xca, DISPATCH_PROPERTYGET, VT_DISPATCH, (void*)&result, NULL)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L103) **cast_expression** `(void*)&result`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L104) **return_statement** `return result;`

### CWebBrowser2::GetDocument — [L107–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L107-L112)

`LPDISPATCH CWebBrowser2::GetDocument()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L110) **call_expression** `InvokeHelper(0xcb, DISPATCH_PROPERTYGET, VT_DISPATCH, (void*)&result, NULL)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L110) **cast_expression** `(void*)&result`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L111) **return_statement** `return result;`

### CWebBrowser2::GetTopLevelContainer — [L114–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L114-L119)

`BOOL CWebBrowser2::GetTopLevelContainer()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L117) **call_expression** `InvokeHelper(0xcc, DISPATCH_PROPERTYGET, VT_BOOL, (void*)&result, NULL)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L117) **cast_expression** `(void*)&result`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L118) **return_statement** `return result;`

### CWebBrowser2::GetType — [L121–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L121-L126)

`CString CWebBrowser2::GetType()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L124) **call_expression** `InvokeHelper(0xcd, DISPATCH_PROPERTYGET, VT_BSTR, (void*)&result, NULL)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L124) **cast_expression** `(void*)&result`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L125) **return_statement** `return result;`

### CWebBrowser2::GetLeft — [L128–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L128-L133)

`long CWebBrowser2::GetLeft()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L131) **call_expression** `InvokeHelper(0xce, DISPATCH_PROPERTYGET, VT_I4, (void*)&result, NULL)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L131) **cast_expression** `(void*)&result`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L132) **return_statement** `return result;`

### CWebBrowser2::SetLeft — [L135–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L135-L141)

`void CWebBrowser2::SetLeft(long nNewValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L137–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L137-L138) **init_declarator** `parms[] = VTS_I4`
- [L139–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L139-L140) **call_expression** `InvokeHelper(0xce, DISPATCH_PROPERTYPUT, VT_EMPTY, NULL, parms, nNewValue)`

### CWebBrowser2::GetTop — [L143–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L143-L148)

`long CWebBrowser2::GetTop()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L146) **call_expression** `InvokeHelper(0xcf, DISPATCH_PROPERTYGET, VT_I4, (void*)&result, NULL)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L146) **cast_expression** `(void*)&result`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L147) **return_statement** `return result;`

### CWebBrowser2::SetTop — [L150–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L150-L156)

`void CWebBrowser2::SetTop(long nNewValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L152–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L152-L153) **init_declarator** `parms[] = VTS_I4`
- [L154–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L154-L155) **call_expression** `InvokeHelper(0xcf, DISPATCH_PROPERTYPUT, VT_EMPTY, NULL, parms, nNewValue)`

### CWebBrowser2::GetWidth — [L158–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L158-L163)

`long CWebBrowser2::GetWidth()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L161) **call_expression** `InvokeHelper(0xd0, DISPATCH_PROPERTYGET, VT_I4, (void*)&result, NULL)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L161) **cast_expression** `(void*)&result`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L162) **return_statement** `return result;`

### CWebBrowser2::SetWidth — [L165–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L165-L171)

`void CWebBrowser2::SetWidth(long nNewValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L167–168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L167-L168) **init_declarator** `parms[] = VTS_I4`
- [L169–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L169-L170) **call_expression** `InvokeHelper(0xd0, DISPATCH_PROPERTYPUT, VT_EMPTY, NULL, parms, nNewValue)`

### CWebBrowser2::GetHeight — [L173–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L173-L178)

`long CWebBrowser2::GetHeight()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L176) **call_expression** `InvokeHelper(0xd1, DISPATCH_PROPERTYGET, VT_I4, (void*)&result, NULL)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L176) **cast_expression** `(void*)&result`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L177) **return_statement** `return result;`

### CWebBrowser2::SetHeight — [L180–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L180-L186)

`void CWebBrowser2::SetHeight(long nNewValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L182–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L182-L183) **init_declarator** `parms[] = VTS_I4`
- [L184–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L184-L185) **call_expression** `InvokeHelper(0xd1, DISPATCH_PROPERTYPUT, VT_EMPTY, NULL, parms, nNewValue)`

### CWebBrowser2::GetLocationName — [L188–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L188-L193)

`CString CWebBrowser2::GetLocationName()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L191) **call_expression** `InvokeHelper(0xd2, DISPATCH_PROPERTYGET, VT_BSTR, (void*)&result, NULL)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L191) **cast_expression** `(void*)&result`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L192) **return_statement** `return result;`

### CWebBrowser2::GetLocationURL — [L195–200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L195-L200)

`CString CWebBrowser2::GetLocationURL()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L198) **call_expression** `InvokeHelper(0xd3, DISPATCH_PROPERTYGET, VT_BSTR, (void*)&result, NULL)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L198) **cast_expression** `(void*)&result`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L199) **return_statement** `return result;`

### CWebBrowser2::GetBusy — [L202–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L202-L207)

`BOOL CWebBrowser2::GetBusy()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L205) **call_expression** `InvokeHelper(0xd4, DISPATCH_PROPERTYGET, VT_BOOL, (void*)&result, NULL)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L205) **cast_expression** `(void*)&result`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L206) **return_statement** `return result;`

### CWebBrowser2::Quit — [L209–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L209-L212)

`void CWebBrowser2::Quit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L211) **call_expression** `InvokeHelper(0x12c, DISPATCH_METHOD, VT_EMPTY, NULL, NULL)`

### CWebBrowser2::ClientToWindow — [L214–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L214-L220)

`void CWebBrowser2::ClientToWindow(long* pcx, long* pcy)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L216–217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L216-L217) **init_declarator** `parms[] = VTS_PI4`
- [L218–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L218-L219) **call_expression** `InvokeHelper(0x12d, DISPATCH_METHOD, VT_EMPTY, NULL, parms, pcx, pcy)`

### CWebBrowser2::PutProperty — [L222–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L222-L228)

`void CWebBrowser2::PutProperty(LPCTSTR Property_, const VARIANT& vtValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L224–225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L224-L225) **init_declarator** `parms[] = VTS_BSTR VTS_VARIANT`
- [L226–227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L226-L227) **call_expression** `InvokeHelper(0x12e, DISPATCH_METHOD, VT_EMPTY, NULL, parms, Property_, &vtValue)`

### CWebBrowser2::GetProperty_ — [L230–238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L230-L238)

`VARIANT CWebBrowser2::GetProperty_(LPCTSTR Property_)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L233–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L233-L234) **init_declarator** `parms[] = VTS_BSTR`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L235) **cast_expression** `(void*)&result`
- [L235–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L235-L236) **call_expression** `InvokeHelper(0x12f, DISPATCH_METHOD, VT_VARIANT, (void*)&result, parms, Property_)`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L237) **return_statement** `return result;`

### CWebBrowser2::GetName — [L240–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L240-L245)

`CString CWebBrowser2::GetName()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L243) **call_expression** `InvokeHelper(0x0, DISPATCH_PROPERTYGET, VT_BSTR, (void*)&result, NULL)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L243) **cast_expression** `(void*)&result`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L244) **return_statement** `return result;`

### CWebBrowser2::GetHwnd — [L247–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L247-L252)

`long CWebBrowser2::GetHwnd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L250) **call_expression** `InvokeHelper(DISPID_HWND, DISPATCH_PROPERTYGET, VT_I4, (void*)&result, NULL)`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L250) **cast_expression** `(void*)&result`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L251) **return_statement** `return result;`

### CWebBrowser2::GetFullName — [L254–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L254-L259)

`CString CWebBrowser2::GetFullName()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L257) **call_expression** `InvokeHelper(0x190, DISPATCH_PROPERTYGET, VT_BSTR, (void*)&result, NULL)`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L257) **cast_expression** `(void*)&result`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L258) **return_statement** `return result;`

### CWebBrowser2::GetPath — [L261–266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L261-L266)

`CString CWebBrowser2::GetPath()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L264) **call_expression** `InvokeHelper(0x191, DISPATCH_PROPERTYGET, VT_BSTR, (void*)&result, NULL)`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L264) **cast_expression** `(void*)&result`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L265) **return_statement** `return result;`

### CWebBrowser2::GetVisible — [L268–273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L268-L273)

`BOOL CWebBrowser2::GetVisible()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L271) **call_expression** `InvokeHelper(0x192, DISPATCH_PROPERTYGET, VT_BOOL, (void*)&result, NULL)`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L271) **cast_expression** `(void*)&result`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L272) **return_statement** `return result;`

### CWebBrowser2::SetVisible — [L275–281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L275-L281)

`void CWebBrowser2::SetVisible(BOOL bNewValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L277–278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L277-L278) **init_declarator** `parms[] = VTS_BOOL`
- [L279–280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L279-L280) **call_expression** `InvokeHelper(0x192, DISPATCH_PROPERTYPUT, VT_EMPTY, NULL, parms, bNewValue)`

### CWebBrowser2::GetStatusBar — [L283–288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L283-L288)

`BOOL CWebBrowser2::GetStatusBar()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L286) **call_expression** `InvokeHelper(0x193, DISPATCH_PROPERTYGET, VT_BOOL, (void*)&result, NULL)`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L286) **cast_expression** `(void*)&result`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L287) **return_statement** `return result;`

### CWebBrowser2::SetStatusBar — [L290–296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L290-L296)

`void CWebBrowser2::SetStatusBar(BOOL bNewValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L292–293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L292-L293) **init_declarator** `parms[] = VTS_BOOL`
- [L294–295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L294-L295) **call_expression** `InvokeHelper(0x193, DISPATCH_PROPERTYPUT, VT_EMPTY, NULL, parms, bNewValue)`

### CWebBrowser2::GetStatusText — [L298–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L298-L303)

`CString CWebBrowser2::GetStatusText()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L301) **call_expression** `InvokeHelper(0x194, DISPATCH_PROPERTYGET, VT_BSTR, (void*)&result, NULL)`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L301) **cast_expression** `(void*)&result`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L302) **return_statement** `return result;`

### CWebBrowser2::SetStatusText — [L305–311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L305-L311)

`void CWebBrowser2::SetStatusText(LPCTSTR lpszNewValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L307–308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L307-L308) **init_declarator** `parms[] = VTS_BSTR`
- [L309–310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L309-L310) **call_expression** `InvokeHelper(0x194, DISPATCH_PROPERTYPUT, VT_EMPTY, NULL, parms, lpszNewValue)`

### CWebBrowser2::GetToolBar — [L313–318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L313-L318)

`long CWebBrowser2::GetToolBar()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L316) **call_expression** `InvokeHelper(0x195, DISPATCH_PROPERTYGET, VT_I4, (void*)&result, NULL)`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L316) **cast_expression** `(void*)&result`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L317) **return_statement** `return result;`

### CWebBrowser2::SetToolBar — [L320–326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L320-L326)

`void CWebBrowser2::SetToolBar(long nNewValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L322–323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L322-L323) **init_declarator** `parms[] = VTS_I4`
- [L324–325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L324-L325) **call_expression** `InvokeHelper(0x195, DISPATCH_PROPERTYPUT, VT_EMPTY, NULL, parms, nNewValue)`

### CWebBrowser2::GetMenuBar — [L328–333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L328-L333)

`BOOL CWebBrowser2::GetMenuBar()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L331) **call_expression** `InvokeHelper(0x196, DISPATCH_PROPERTYGET, VT_BOOL, (void*)&result, NULL)`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L331) **cast_expression** `(void*)&result`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L332) **return_statement** `return result;`

### CWebBrowser2::SetMenuBar — [L335–341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L335-L341)

`void CWebBrowser2::SetMenuBar(BOOL bNewValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L337–338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L337-L338) **init_declarator** `parms[] = VTS_BOOL`
- [L339–340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L339-L340) **call_expression** `InvokeHelper(0x196, DISPATCH_PROPERTYPUT, VT_EMPTY, NULL, parms, bNewValue)`

### CWebBrowser2::GetFullScreen — [L343–348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L343-L348)

`BOOL CWebBrowser2::GetFullScreen()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L346) **call_expression** `InvokeHelper(0x197, DISPATCH_PROPERTYGET, VT_BOOL, (void*)&result, NULL)`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L346) **cast_expression** `(void*)&result`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L347) **return_statement** `return result;`

### CWebBrowser2::SetFullScreen — [L350–356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L350-L356)

`void CWebBrowser2::SetFullScreen(BOOL bNewValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L352–353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L352-L353) **init_declarator** `parms[] = VTS_BOOL`
- [L354–355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L354-L355) **call_expression** `InvokeHelper(0x197, DISPATCH_PROPERTYPUT, VT_EMPTY, NULL, parms, bNewValue)`

### CWebBrowser2::Navigate2 — [L358–364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L358-L364)

`void CWebBrowser2::Navigate2(VARIANT* URL, VARIANT* Flags, VARIANT* TargetFrameName, VARIANT* PostData, VARIANT* Headers)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L360–361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L360-L361) **init_declarator** `parms[] = VTS_PVARIANT`
- [L362–363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L362-L363) **call_expression** `InvokeHelper(0x1f4, DISPATCH_METHOD, VT_EMPTY, NULL, parms, URL, Flags, TargetFrameName, PostData, Headers)`

### CWebBrowser2::QueryStatusWB — [L366–374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L366-L374)

`long CWebBrowser2::QueryStatusWB(long cmdID)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L369–370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L369-L370) **init_declarator** `parms[] = VTS_I4`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L371) **cast_expression** `(void*)&result`
- [L371–372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L371-L372) **call_expression** `InvokeHelper(0x1f5, DISPATCH_METHOD, VT_I4, (void*)&result, parms, cmdID)`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L373) **return_statement** `return result;`

### CWebBrowser2::ExecWB — [L376–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L376-L382)

`void CWebBrowser2::ExecWB(long cmdID, long cmdexecopt, VARIANT* pvaIn, VARIANT* pvaOut)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L378–379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L378-L379) **init_declarator** `parms[] = VTS_I4 VTS_I4 VTS_PVARIANT VTS_PVARIANT`
- [L380–381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L380-L381) **call_expression** `InvokeHelper(0x1f6, DISPATCH_METHOD, VT_EMPTY, NULL, parms, cmdID, cmdexecopt, pvaIn, pvaOut)`

### CWebBrowser2::ShowBrowserBar — [L384–390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L384-L390)

`void CWebBrowser2::ShowBrowserBar(VARIANT* pvaClsid, VARIANT* pvarShow, VARIANT* pvarSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L386–387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L386-L387) **init_declarator** `parms[] = VTS_PVARIANT`
- [L388–389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L388-L389) **call_expression** `InvokeHelper(0x1f7, DISPATCH_METHOD, VT_EMPTY, NULL, parms, pvaClsid, pvarShow, pvarSize)`

### CWebBrowser2::GetReadyState — [L392–397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L392-L397)

`long CWebBrowser2::GetReadyState()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L395) **call_expression** `InvokeHelper(DISPID_READYSTATE, DISPATCH_PROPERTYGET, VT_I4, (void*)&result, NULL)`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L395) **cast_expression** `(void*)&result`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L396) **return_statement** `return result;`

### CWebBrowser2::GetOffline — [L399–404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L399-L404)

`BOOL CWebBrowser2::GetOffline()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L402) **call_expression** `InvokeHelper(0x226, DISPATCH_PROPERTYGET, VT_BOOL, (void*)&result, NULL)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L402) **cast_expression** `(void*)&result`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L403) **return_statement** `return result;`

### CWebBrowser2::SetOffline — [L406–412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L406-L412)

`void CWebBrowser2::SetOffline(BOOL bNewValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L408–409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L408-L409) **init_declarator** `parms[] = VTS_BOOL`
- [L410–411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L410-L411) **call_expression** `InvokeHelper(0x226, DISPATCH_PROPERTYPUT, VT_EMPTY, NULL, parms, bNewValue)`

### CWebBrowser2::GetSilent — [L414–419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L414-L419)

`BOOL CWebBrowser2::GetSilent()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L417) **call_expression** `InvokeHelper(0x227, DISPATCH_PROPERTYGET, VT_BOOL, (void*)&result, NULL)`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L417) **cast_expression** `(void*)&result`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L418) **return_statement** `return result;`

### CWebBrowser2::SetSilent — [L421–427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L421-L427)

`void CWebBrowser2::SetSilent(BOOL bNewValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L423–424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L423-L424) **init_declarator** `parms[] = VTS_BOOL`
- [L425–426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L425-L426) **call_expression** `InvokeHelper(0x227, DISPATCH_PROPERTYPUT, VT_EMPTY, NULL, parms, bNewValue)`

### CWebBrowser2::GetRegisterAsBrowser — [L429–434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L429-L434)

`BOOL CWebBrowser2::GetRegisterAsBrowser()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L432) **call_expression** `InvokeHelper(0x228, DISPATCH_PROPERTYGET, VT_BOOL, (void*)&result, NULL)`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L432) **cast_expression** `(void*)&result`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L433) **return_statement** `return result;`

### CWebBrowser2::SetRegisterAsBrowser — [L436–442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L436-L442)

`void CWebBrowser2::SetRegisterAsBrowser(BOOL bNewValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L438–439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L438-L439) **init_declarator** `parms[] = VTS_BOOL`
- [L440–441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L440-L441) **call_expression** `InvokeHelper(0x228, DISPATCH_PROPERTYPUT, VT_EMPTY, NULL, parms, bNewValue)`

### CWebBrowser2::GetRegisterAsDropTarget — [L444–449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L444-L449)

`BOOL CWebBrowser2::GetRegisterAsDropTarget()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L447) **call_expression** `InvokeHelper(0x229, DISPATCH_PROPERTYGET, VT_BOOL, (void*)&result, NULL)`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L447) **cast_expression** `(void*)&result`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L448) **return_statement** `return result;`

### CWebBrowser2::SetRegisterAsDropTarget — [L451–457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L451-L457)

`void CWebBrowser2::SetRegisterAsDropTarget(BOOL bNewValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L453–454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L453-L454) **init_declarator** `parms[] = VTS_BOOL`
- [L455–456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L455-L456) **call_expression** `InvokeHelper(0x229, DISPATCH_PROPERTYPUT, VT_EMPTY, NULL, parms, bNewValue)`

### CWebBrowser2::GetTheaterMode — [L459–464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L459-L464)

`BOOL CWebBrowser2::GetTheaterMode()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L462) **call_expression** `InvokeHelper(0x22a, DISPATCH_PROPERTYGET, VT_BOOL, (void*)&result, NULL)`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L462) **cast_expression** `(void*)&result`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L463) **return_statement** `return result;`

### CWebBrowser2::SetTheaterMode — [L466–472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L466-L472)

`void CWebBrowser2::SetTheaterMode(BOOL bNewValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L468–469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L468-L469) **init_declarator** `parms[] = VTS_BOOL`
- [L470–471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L470-L471) **call_expression** `InvokeHelper(0x22a, DISPATCH_PROPERTYPUT, VT_EMPTY, NULL, parms, bNewValue)`

### CWebBrowser2::GetAddressBar — [L474–479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L474-L479)

`BOOL CWebBrowser2::GetAddressBar()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L477) **call_expression** `InvokeHelper(0x22b, DISPATCH_PROPERTYGET, VT_BOOL, (void*)&result, NULL)`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L477) **cast_expression** `(void*)&result`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L478) **return_statement** `return result;`

### CWebBrowser2::SetAddressBar — [L481–487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L481-L487)

`void CWebBrowser2::SetAddressBar(BOOL bNewValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L483–484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L483-L484) **init_declarator** `parms[] = VTS_BOOL`
- [L485–486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L485-L486) **call_expression** `InvokeHelper(0x22b, DISPATCH_PROPERTYPUT, VT_EMPTY, NULL, parms, bNewValue)`

### CWebBrowser2::GetResizable — [L489–494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L489-L494)

`BOOL CWebBrowser2::GetResizable()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L492) **call_expression** `InvokeHelper(0x22c, DISPATCH_PROPERTYGET, VT_BOOL, (void*)&result, NULL)`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L492) **cast_expression** `(void*)&result`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L493) **return_statement** `return result;`

### CWebBrowser2::SetResizable — [L496–502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L496-L502)

`void CWebBrowser2::SetResizable(BOOL bNewValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L498–499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L498-L499) **init_declarator** `parms[] = VTS_BOOL`
- [L500–501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L500-L501) **call_expression** `InvokeHelper(0x22c, DISPATCH_PROPERTYPUT, VT_EMPTY, NULL, parms, bNewValue)`

### CWebBrowser2::OnDocumentComplete — [L504–508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L504-L508)

`void CWebBrowser2::OnDocumentComplete(LPDISPATCH pDisp, VARIANT FAR* URL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L506) **assignment_expression** `m_bIsLoad = true`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L507) **call_expression** `::SetFocus( NULL )`

## Global, member initializer and inline expression evidence
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L17) **call_expression** `IMPLEMENT_DYNCREATE(CWebBrowser2, CWnd)`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L25) **call_expression** `BEGIN_EVENTSINK_MAP(CWebBrowser2, CWnd)`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L27) **binary_expression** `(INT)AFX_IDW_PANE_FIRST + 1`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L27) **call_expression** `ON_EVENT(CWebBrowser2, (INT)AFX_IDW_PANE_FIRST + 1, 259 /* DocumentComplete */, OnDocumentComplete, VTS_DISPATCH VTS_PVARIANT)`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L27) **cast_expression** `(INT)AFX_IDW_PANE_FIRST`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L29) **call_expression** `END_EVENTSINK_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_EVENTSINK_MAP`](../../../symbols/f5.md#sym-f57bf8e59b69925a282fa9b268b5504eea187f5f): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L25)
- [`END_EVENTSINK_MAP`](../../../symbols/1d.md#sym-1d563423e3a9d3bbb41ee37be21f8cb5bcee29c8): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L29)
- [`IMPLEMENT_DYNCREATE`](../../../symbols/84.md#sym-84e042df9ce13fe2986194bc04575c885c2e6d36): [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L17)
- [`InvokeHelper`](../../../symbols/72.md#sym-72a752e4697878d8fb9c3df24db4744ba19b361c): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L42), [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L47), [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L52), [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L57), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L64), [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L70), [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L77), [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L83), [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L89), [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L96), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L103), [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L110), [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L117), [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L124), [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L131), [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L139), [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L146), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L154), [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L161), [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L169), [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L176), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L184), [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L191), [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L198), [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L205), [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L211), [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L218), [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L226), [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L235), [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L243), [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L250), [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L257), [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L264), [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L271), [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L279), [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L286), [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L294), [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L301), [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L309), [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L316), [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L324), [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L331), [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L339), [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L346), [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L354), [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L362), [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L371), [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L380), [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L388), [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L395), [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L402), [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L410), [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L417), [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L425), [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L432), [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L440), [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L447), [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L455), [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L462), [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L470), [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L477), [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L485), [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L492), [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L500)
- [`ON_EVENT`](../../../symbols/1e.md#sym-1ed42a06e04f3dad3f43967eb700f73084ed0e6a): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L27)
- [`SetFocus`](../../../symbols/25.md#sym-257131b2e80b223452e051eff924288f63c742e1): [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L507)

## Lexical fallback (review macro or parser coverage)
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L60) `void CWebBrowser2::Navigate(LPCTSTR URL, VARIANT* Flags, VARIANT* TargetFrameName, VARIANT* PostData, VARIANT* Headers)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L73) `void CWebBrowser2::Refresh2(VARIANT* Level)`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L214) `void CWebBrowser2::ClientToWindow(long* pcx, long* pcy)`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L358) `void CWebBrowser2::Navigate2(VARIANT* URL, VARIANT* Flags, VARIANT* TargetFrameName, VARIANT* PostData, VARIANT* Headers)`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L376) `void CWebBrowser2::ExecWB(long cmdID, long cmdexecopt, VARIANT* pvaIn, VARIANT* pvaOut)`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L384) `void CWebBrowser2::ShowBrowserBar(VARIANT* pvaClsid, VARIANT* pvarShow, VARIANT* pvarSize)`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L504) `void CWebBrowser2::OnDocumentComplete(LPDISPATCH pDisp, VARIANT FAR* URL)`

## Parser issue locations
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L63) ERROR
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L217) ERROR
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L225) ERROR
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L361) ERROR
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L379) ERROR
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L387) ERROR
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp#L504) ERROR
