# RanSource/Lib_Helper/CoolDialogBar.cpp

Source: [RanSource/Lib_Helper/CoolDialogBar.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp)

- Encoding: `utf-8-sig`; lines: 630
- Parsed function definitions: 24; syntax errors: 2
- Project membership: [RanSource/Lib_Helper/Lib_Helper.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Lib_Helper.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L5) `afxpriv.h` — external/unresolved
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L6) `CoolDialogBar.h` — relative-exact: [RanSource/Lib_Helper/CoolDialogBar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.h)

## Types, fields, declarations, enumerators and macros
- [L9–10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L9-L10) **preproc_def** `#define new DEBUG_NEW`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L63) **class_specifier** `CFrameWnd`

## Conditional compilation and directives
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L8) `#ifdef _DEBUG`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L9) `#define new DEBUG_NEW`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L10) `#endif`

## Function list
- [L15–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L15-L36) `CCoolDialogBar::CCoolDialogBar() : m_clrBtnHilight(::GetSysColor(COLOR_BTNHILIGHT)), m_clrBtnShadow(::GetSysColor(COLOR_BTNSHADOW))` → [`CCoolDialogBar`](../../symbols/b6.md#sym-b6fdade84d59be777f1dfb211fc03274f10f7ecf)
- [L38–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L38-L40) `CCoolDialogBar::~CCoolDialogBar()` → [`~CCoolDialogBar`](../../symbols/97.md#sym-974d8f490585451fe150f9f3bc6a1d4fcb2d6fd5)
- [L63–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L63-L66) `void CCoolDialogBar::OnUpdateCmdUI(class CFrameWnd *pTarget, int bDisableIfNoHndler)` → [`OnUpdateCmdUI`](../../symbols/e5.md#sym-e55993deb5065e38710ef273f2323fb6290e50f5)
- [L68–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L68-L95) `BOOL CCoolDialogBar::Create(CWnd* pParentWnd, CDialog *pDialog, CString &pTitle, UINT nID, DWORD dwStyle)` → [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064)
- [L97–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L97-L112) `CSize CCoolDialogBar::CalcFixedLayout(BOOL bStretch, BOOL bHorz)` → [`CalcFixedLayout`](../../symbols/77.md#sym-77fb4b561fd984b1598b329af9a9032f01195a94)
- [L114–196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L114-L196) `CSize CCoolDialogBar::CalcDynamicLayout(int nLength, DWORD dwMode)` → [`CalcDynamicLayout`](../../symbols/33.md#sym-33b1d1450504cc8fb2f26a81008fa6a74373b327)
- [L198–230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L198-L230) `void CCoolDialogBar::OnWindowPosChanged(WINDOWPOS FAR* lpwndpos)` → [`OnWindowPosChanged`](../../symbols/03.md#sym-03d40f7f2462187eabd8dca7552000771d333698)
- [L232–242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L232-L242) `BOOL CCoolDialogBar::OnSetCursor(CWnd* pWnd, UINT nHitTest, UINT message)` → [`OnSetCursor`](../../symbols/f4.md#sym-f4fa4cbc679af9c7ec8345824d9e2c26fc47f246)
- [L247–256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L247-L256) `void CCoolDialogBar::OnLButtonUp(UINT nFlags, CPoint point)` → [`OnLButtonUp`](../../symbols/fd.md#sym-fdad8c702551068c02ee879bb2de18eb3dd1f267)
- [L258–288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L258-L288) `void CCoolDialogBar::OnMouseMove(UINT nFlags, CPoint point)` → [`OnMouseMove`](../../symbols/8e.md#sym-8e355ca5ee4cc8298f634fa33c4d68201af06211)
- [L290–339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L290-L339) `void CCoolDialogBar::OnNcCalcSize(BOOL bCalcValidRects, NCCALCSIZE_PARAMS FAR* lpncsp)` → [`OnNcCalcSize`](../../symbols/45.md#sym-45f165ff2f5c16066594a6bb8f721ce07a6b88f6)
- [L341–354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L341-L354) `void CCoolDialogBar::OnNcPaint()` → [`OnNcPaint`](../../symbols/6e.md#sym-6ecb91c6841ebf3773052bab522887035fcefa23)
- [L356–374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L356-L374) `void CCoolDialogBar::OnNcLButtonDown(UINT nHitTest, CPoint point)` → [`OnNcLButtonDown`](../../symbols/17.md#sym-179bbfbcdfc920e60216342544e7f8ef962c6d11)
- [L376–394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L376-L394) `LRESULT CCoolDialogBar::OnNcHitTest(CPoint point)` → [`OnNcHitTest`](../../symbols/aa.md#sym-aadf57f4620470fe00c0985c172cd6c50970fe12)
- [L396–410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L396-L410) `void CCoolDialogBar::OnLButtonDown(UINT nFlags, CPoint point)` → [`OnLButtonDown`](../../symbols/3e.md#sym-3eebe818e6401b6b5488490a3ab7ec5d1caaf94e)
- [L412–425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L412-L425) `void CCoolDialogBar::OnLButtonDblClk(UINT nFlags, CPoint point)` → [`OnLButtonDblClk`](../../symbols/31.md#sym-31270fd5a4f03c0111a0e9e61829c634c85fffb8)
- [L427–442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L427-L442) `void CCoolDialogBar::StartTracking()` → [`StartTracking`](../../symbols/84.md#sym-841880bbe86bc2588605066af0eeeacc67db46b3)
- [L444–450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L444-L450) `void CCoolDialogBar::OnCaptureChanged(CWnd *pWnd)` → [`OnCaptureChanged`](../../symbols/ee.md#sym-eee654cab1eebfe9a017c45e5704a1a8ae73c7a0)
- [L452–490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L452-L490) `void CCoolDialogBar::StopTracking(BOOL bAccept)` → [`StopTracking`](../../symbols/3f.md#sym-3f39972e807a4a613c98d653b19dd068608488d1)
- [L492–519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L492-L519) `void CCoolDialogBar::OnInvertTracker(const CRect& rect)` → [`OnInvertTracker`](../../symbols/d1.md#sym-d1b867330ba6d80a7c88c7ba9f0a55819cbffd73)
- [L521–525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L521-L525) `BOOL CCoolDialogBar::IsHorz() const` → [`IsHorz`](../../symbols/b7.md#sym-b75d0adb106dfc401439226735e82c633b30b1b1)
- [L527–535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L527-L535) `CPoint& CCoolDialogBar::ClientToWnd(CPoint& point)` → [`ClientToWnd`](../../symbols/18.md#sym-18888b750ad93bdf913acaa02bdaf3d2fcf8e2f9)
- [L537–615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L537-L615) `void CCoolDialogBar::DrawGripper(CDC & dc)` → [`DrawGripper`](../../symbols/f0.md#sym-f00b6a7f00f1488987ea3ecf0dfa3322af127c6c)
- [L617–630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L617-L630) `void CCoolDialogBar::OnNcLButtonDblClk(UINT nHitTest, CPoint point)` → [`OnNcLButtonDblClk`](../../symbols/c4.md#sym-c4562e3751b0ade78d85b1579b6f05b9b67da1f4)

### CCoolDialogBar::CCoolDialogBar — [L15–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L15-L36)

`CCoolDialogBar::CCoolDialogBar() : m_clrBtnHilight(::GetSysColor(COLOR_BTNHILIGHT)), m_clrBtnShadow(::GetSysColor(COLOR_BTNSHADOW))`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L16) **call_expression** `::GetSysColor(COLOR_BTNHILIGHT)`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L17) **call_expression** `::GetSysColor(COLOR_BTNSHADOW)`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L19) **assignment_expression** `m_sizeMin = CSize(32, 32)`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L19) **call_expression** `CSize(32, 32)`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L20) **assignment_expression** `m_sizeHorz = CSize(200, 200)`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L20) **call_expression** `CSize(200, 200)`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L21) **assignment_expression** `m_sizeVert = CSize(200, 200)`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L21) **call_expression** `CSize(200, 200)`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L22) **assignment_expression** `m_sizeFloat = CSize(200, 200)`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L22) **call_expression** `CSize(200, 200)`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L23) **assignment_expression** `m_bTracking = FALSE`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L24) **assignment_expression** `m_bInRecalcNC = FALSE`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L25) **assignment_expression** `m_cxEdge = 6`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L26) **assignment_expression** `m_cxBorder = 3`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L27) **assignment_expression** `m_cxGripper = 20`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L28) **assignment_expression** `m_cDialog = NULL`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L29) **call_expression** `GetSysColor(COLOR_BTNFACE)`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L29) **call_expression** `m_brushBkgd.CreateSolidBrush(GetSysColor(COLOR_BTNFACE))`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L32) **assignment_expression** `m_cyBorder = 3`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L33) **assignment_expression** `m_cCaptionSize = GetSystemMetrics(SM_CYSMCAPTION)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L33) **call_expression** `GetSystemMetrics(SM_CYSMCAPTION)`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L34) **assignment_expression** `m_cMinWidth = GetSystemMetrics(SM_CXMIN)`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L34) **call_expression** `GetSystemMetrics(SM_CXMIN)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L35) **assignment_expression** `m_cMinHeight = GetSystemMetrics(SM_CYMIN)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L35) **call_expression** `GetSystemMetrics(SM_CYMIN)`

### CCoolDialogBar::~CCoolDialogBar — [L38–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L38-L40)

`CCoolDialogBar::~CCoolDialogBar()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CCoolDialogBar::OnUpdateCmdUI — [L63–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L63-L66)

`void CCoolDialogBar::OnUpdateCmdUI(class CFrameWnd *pTarget, int bDisableIfNoHndler)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L65) **call_expression** `UpdateDialogControls(pTarget, bDisableIfNoHndler)`

### CCoolDialogBar::Create — [L68–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L68-L95)

`BOOL CCoolDialogBar::Create(CWnd* pParentWnd, CDialog *pDialog, CString &pTitle, UINT nID, DWORD dwStyle)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L70) **call_expression** `ASSERT_VALID(pParentWnd)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L71) **binary_expression** `(dwStyle & CBRS_SIZE_FIXED) && (dwStyle & CBRS_SIZE_DYNAMIC)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L71) **binary_expression** `dwStyle & CBRS_SIZE_DYNAMIC`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L71) **binary_expression** `dwStyle & CBRS_SIZE_FIXED`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L71) **call_expression** `ASSERT (!((dwStyle & CBRS_SIZE_FIXED) && (dwStyle & CBRS_SIZE_DYNAMIC)))`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L71) **unary_expression** `!((dwStyle & CBRS_SIZE_FIXED) && (dwStyle & CBRS_SIZE_DYNAMIC))`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L74) **assignment_expression** `m_dwStyle = dwStyle & CBRS_ALL`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L74) **binary_expression** `dwStyle & CBRS_ALL`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L77) **call_expression** `LoadCursor(NULL, IDC_ARROW)`
- [L77–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L77-L78) **call_expression** `AfxRegisterWndClass(CS_DBLCLKS, LoadCursor(NULL, IDC_ARROW), m_brushBkgd, 0)`
- [L77–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L77-L78) **init_declarator** `wndclass = AfxRegisterWndClass(CS_DBLCLKS, LoadCursor(NULL, IDC_ARROW), m_brushBkgd, 0)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L79) **call_expression** `CRect(0,0,0,0)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L79) **if_statement** `if (!CWnd::Create(wndclass, pTitle, dwStyle, CRect(0,0,0,0), pParentWnd, 0))`
- [L79–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L79-L80) **call_expression** `CWnd::Create(wndclass, pTitle, dwStyle, CRect(0,0,0,0), pParentWnd, 0)`
- [L79–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L79-L80) **unary_expression** `!CWnd::Create(wndclass, pTitle, dwStyle, CRect(0,0,0,0), pParentWnd, 0)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L81) **return_statement** `return FALSE;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L84) **assignment_expression** `m_cDialog = pDialog`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L85) **call_expression** `m_cDialog->Create(nID, this)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L89) **call_expression** `m_cDialog->GetWindowRect(rc)`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L90) **assignment_expression** `m_sizeFloat = rc.Size()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L90) **assignment_expression** `m_sizeHorz = m_sizeVert = m_sizeFloat = rc.Size()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L90) **assignment_expression** `m_sizeVert = m_sizeFloat = rc.Size()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L90) **call_expression** `rc.Size()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L91) **assignment_expression** `m_sizeHorz.cy += m_cxEdge + m_cxBorder`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L91) **binary_expression** `m_cxEdge + m_cxBorder`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L92) **assignment_expression** `m_sizeVert.cx += m_cxEdge + m_cxBorder`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L92) **binary_expression** `m_cxEdge + m_cxBorder`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L94) **return_statement** `return TRUE;`

### CCoolDialogBar::CalcFixedLayout — [L97–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L97-L112)

`CSize CCoolDialogBar::CalcFixedLayout(BOOL bStretch, BOOL bHorz)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L101) **call_expression** `m_pDockSite->GetControlBar(AFX_IDW_DOCKBAR_TOP)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L101) **call_expression** `m_pDockSite->GetControlBar(AFX_IDW_DOCKBAR_TOP)->GetWindowRect(rc)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L102) **binary_expression** `rc.Width() + 4`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L102) **call_expression** `rc.Width()`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L102) **conditional_expression** `bStretch ? 32767 : rc.Width() + 4`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L102) **init_declarator** `nHorzDockBarWidth = bStretch ? 32767 : rc.Width() + 4`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L103) **call_expression** `m_pDockSite->GetControlBar(AFX_IDW_DOCKBAR_LEFT)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L103) **call_expression** `m_pDockSite->GetControlBar(AFX_IDW_DOCKBAR_LEFT)->GetWindowRect(rc)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L104) **binary_expression** `rc.Height() + 4`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L104) **call_expression** `rc.Height()`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L104) **conditional_expression** `bStretch ? 32767 : rc.Height() + 4`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L104) **init_declarator** `nVertDockBarHeight = bStretch ? 32767 : rc.Height() + 4`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L106) **call_expression** `IsFloating()`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L106) **if_statement** `if(IsFloating())`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L107) **return_statement** `return m_sizeFloat;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L108) **if_statement** `if (bHorz)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L109) **call_expression** `CSize(nHorzDockBarWidth, m_sizeHorz.cy)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L109) **return_statement** `return CSize(nHorzDockBarWidth, m_sizeHorz.cy);`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L111) **call_expression** `CSize(m_sizeVert.cx, nVertDockBarHeight)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L111) **return_statement** `return CSize(m_sizeVert.cx, nVertDockBarHeight);`

### CCoolDialogBar::CalcDynamicLayout — [L114–196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L114-L196)

`CSize CCoolDialogBar::CalcDynamicLayout(int nLength, DWORD dwMode)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L117) **call_expression** `IsFloating()`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L117) **if_statement** `if (IsFloating())`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L120) **call_expression** `GetParent()`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L120) **call_expression** `GetParent()->GetParent()`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L120) **call_expression** `GetParent()->GetParent()->ModifyStyle(MFS_4THICKFRAME,0)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L122) **binary_expression** `LM_HORZDOCK \| LM_VERTDOCK`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L122) **binary_expression** `dwMode & (LM_HORZDOCK \| LM_VERTDOCK)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L122) **if_statement** `if (dwMode & (LM_HORZDOCK \| LM_VERTDOCK))`
- [L124–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L124-L126) **call_expression** `SetWindowPos(NULL, 0, 0, 0, 0, SWP_NOSIZE \| SWP_NOMOVE \| SWP_NOZORDER \| SWP_NOACTIVATE \| SWP_FRAMECHANGED)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L125) **binary_expression** `SWP_NOSIZE \| SWP_NOMOVE`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L125) **binary_expression** `SWP_NOSIZE \| SWP_NOMOVE \| SWP_NOZORDER`
- [L125–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L125-L126) **binary_expression** `SWP_NOSIZE \| SWP_NOMOVE \| SWP_NOZORDER \| SWP_NOACTIVATE`
- [L125–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L125-L126) **binary_expression** `SWP_NOSIZE \| SWP_NOMOVE \| SWP_NOZORDER \| SWP_NOACTIVATE \| SWP_FRAMECHANGED`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L127) **call_expression** `m_pDockSite->RecalcLayout()`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L128) **call_expression** `CControlBar::CalcDynamicLayout(nLength,dwMode)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L128) **return_statement** `return CControlBar::CalcDynamicLayout(nLength,dwMode);`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L131) **binary_expression** `dwMode & LM_MRUWIDTH`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L131) **if_statement** `if (dwMode & LM_MRUWIDTH)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L132) **return_statement** `return m_sizeFloat;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L134) **binary_expression** `dwMode & LM_COMMIT`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L134) **if_statement** `if (dwMode & LM_COMMIT)`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L136) **assignment_expression** `m_sizeFloat.cx = nLength`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L137) **return_statement** `return m_sizeFloat;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L141) **call_expression** `IsFloating()`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L141) **if_statement** `if (IsFloating())`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L146) **call_expression** `GetCursorPos(&cursor_pt)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L147) **call_expression** `GetParent()`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L147) **call_expression** `GetParent()->GetParent()`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L147) **call_expression** `GetParent()->GetParent()->GetWindowRect(&window_rect)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L149) **switch_statement** `switch (m_pDockContext->m_nHitTest)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L151) **case_statement** `case HTTOPLEFT`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L152) **binary_expression** `window_rect.right - cursor_pt.x`
- [L152–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L152-L153) **assignment_expression** `m_sizeFloat.cx = max(window_rect.right - cursor_pt.x, m_cMinWidth) - m_cxBorder`
- [L152–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L152-L153) **binary_expression** `max(window_rect.right - cursor_pt.x, m_cMinWidth) - m_cxBorder`
- [L152–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L152-L153) **call_expression** `max(window_rect.right - cursor_pt.x, m_cMinWidth)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L154) **binary_expression** `window_rect.bottom - m_cCaptionSize`
- [L154–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L154-L155) **assignment_expression** `m_sizeFloat.cy = max(window_rect.bottom - m_cCaptionSize - cursor_pt.y,m_cMinHeight) - 1`
- [L154–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L154-L155) **binary_expression** `max(window_rect.bottom - m_cCaptionSize - cursor_pt.y,m_cMinHeight) - 1`
- [L154–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L154-L155) **binary_expression** `window_rect.bottom - m_cCaptionSize - cursor_pt.y`
- [L154–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L154-L155) **call_expression** `max(window_rect.bottom - m_cCaptionSize - cursor_pt.y,m_cMinHeight)`
- [L156–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L156-L157) **call_expression** `min(cursor_pt.y, window_rect.bottom - m_cCaptionSize - m_cMinHeight)`
- [L156–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L156-L158) **assignment_expression** `m_pDockContext->m_rectFrameDragHorz.top = min(cursor_pt.y, window_rect.bottom - m_cCaptionSize - m_cMinHeight) - m_cyBorder`
- [L156–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L156-L158) **binary_expression** `min(cursor_pt.y, window_rect.bottom - m_cCaptionSize - m_cMinHeight) - m_cyBorder`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L157) **binary_expression** `window_rect.bottom - m_cCaptionSize`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L157) **binary_expression** `window_rect.bottom - m_cCaptionSize - m_cMinHeight`
- [L159–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L159-L160) **assignment_expression** `m_pDockContext->m_rectFrameDragHorz.left = min(cursor_pt.x, window_rect.right - m_cMinWidth) - 1`
- [L159–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L159-L160) **binary_expression** `min(cursor_pt.x, window_rect.right - m_cMinWidth) - 1`
- [L159–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L159-L160) **call_expression** `min(cursor_pt.x, window_rect.right - m_cMinWidth)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L160) **binary_expression** `window_rect.right - m_cMinWidth`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L161) **return_statement** `return m_sizeFloat;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L163) **case_statement** `case HTTOPRIGHT`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L164) **binary_expression** `cursor_pt.x - window_rect.left`
- [L164–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L164-L165) **assignment_expression** `m_sizeFloat.cx = max(cursor_pt.x - window_rect.left, m_cMinWidth)`
- [L164–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L164-L165) **call_expression** `max(cursor_pt.x - window_rect.left, m_cMinWidth)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L166) **binary_expression** `window_rect.bottom - m_cCaptionSize`
- [L166–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L166-L167) **assignment_expression** `m_sizeFloat.cy = max(window_rect.bottom - m_cCaptionSize - cursor_pt.y,m_cMinHeight) - 1`
- [L166–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L166-L167) **binary_expression** `max(window_rect.bottom - m_cCaptionSize - cursor_pt.y,m_cMinHeight) - 1`
- [L166–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L166-L167) **binary_expression** `window_rect.bottom - m_cCaptionSize - cursor_pt.y`
- [L166–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L166-L167) **call_expression** `max(window_rect.bottom - m_cCaptionSize - cursor_pt.y,m_cMinHeight)`
- [L168–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L168-L169) **call_expression** `min(cursor_pt.y, window_rect.bottom - m_cCaptionSize - m_cMinHeight)`
- [L168–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L168-L170) **assignment_expression** `m_pDockContext->m_rectFrameDragHorz.top = min(cursor_pt.y, window_rect.bottom - m_cCaptionSize - m_cMinHeight) - m_cyBorder`
- [L168–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L168-L170) **binary_expression** `min(cursor_pt.y, window_rect.bottom - m_cCaptionSize - m_cMinHeight) - m_cyBorder`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L169) **binary_expression** `window_rect.bottom - m_cCaptionSize`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L169) **binary_expression** `window_rect.bottom - m_cCaptionSize - m_cMinHeight`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L171) **return_statement** `return m_sizeFloat;`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L173) **case_statement** `case HTBOTTOMLEFT`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L174) **binary_expression** `window_rect.right - cursor_pt.x`
- [L174–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L174-L175) **assignment_expression** `m_sizeFloat.cx = max(window_rect.right - cursor_pt.x, m_cMinWidth) - m_cxBorder`
- [L174–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L174-L175) **binary_expression** `max(window_rect.right - cursor_pt.x, m_cMinWidth) - m_cxBorder`
- [L174–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L174-L175) **call_expression** `max(window_rect.right - cursor_pt.x, m_cMinWidth)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L176) **binary_expression** `cursor_pt.y - window_rect.top`
- [L176–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L176-L177) **assignment_expression** `m_sizeFloat.cy = max(cursor_pt.y - window_rect.top - m_cCaptionSize,m_cMinHeight)`
- [L176–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L176-L177) **binary_expression** `cursor_pt.y - window_rect.top - m_cCaptionSize`
- [L176–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L176-L177) **call_expression** `max(cursor_pt.y - window_rect.top - m_cCaptionSize,m_cMinHeight)`
- [L178–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L178-L179) **assignment_expression** `m_pDockContext->m_rectFrameDragHorz.left = min(cursor_pt.x, window_rect.right - m_cMinWidth) - 1`
- [L178–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L178-L179) **binary_expression** `min(cursor_pt.x, window_rect.right - m_cMinWidth) - 1`
- [L178–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L178-L179) **call_expression** `min(cursor_pt.x, window_rect.right - m_cMinWidth)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L179) **binary_expression** `window_rect.right - m_cMinWidth`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L180) **return_statement** `return m_sizeFloat;`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L182) **case_statement** `case HTBOTTOMRIGHT`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L183) **binary_expression** `cursor_pt.x - window_rect.left`
- [L183–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L183-L184) **assignment_expression** `m_sizeFloat.cx = max(cursor_pt.x - window_rect.left, m_cMinWidth)`
- [L183–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L183-L184) **call_expression** `max(cursor_pt.x - window_rect.left, m_cMinWidth)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L185) **binary_expression** `cursor_pt.y - window_rect.top`
- [L185–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L185-L186) **assignment_expression** `m_sizeFloat.cy = max(cursor_pt.y - window_rect.top - m_cCaptionSize,m_cMinHeight)`
- [L185–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L185-L186) **binary_expression** `cursor_pt.y - window_rect.top - m_cCaptionSize`
- [L185–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L185-L186) **call_expression** `max(cursor_pt.y - window_rect.top - m_cCaptionSize,m_cMinHeight)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L187) **return_statement** `return m_sizeFloat;`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L191) **binary_expression** `dwMode & LM_LENGTHY`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L191) **if_statement** `if (dwMode & LM_LENGTHY)`
- [L192–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L192-L193) **call_expression** `CSize(m_sizeFloat.cx, m_sizeFloat.cy = max(m_sizeMin.cy, nLength))`
- [L192–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L192-L193) **return_statement** `return CSize(m_sizeFloat.cx, m_sizeFloat.cy = max(m_sizeMin.cy, nLength));`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L193) **assignment_expression** `m_sizeFloat.cy = max(m_sizeMin.cy, nLength)`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L193) **call_expression** `max(m_sizeMin.cy, nLength)`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L195) **call_expression** `CSize(max(m_sizeMin.cx, nLength), m_sizeFloat.cy)`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L195) **call_expression** `max(m_sizeMin.cx, nLength)`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L195) **return_statement** `return CSize(max(m_sizeMin.cx, nLength), m_sizeFloat.cy);`

### CCoolDialogBar::OnWindowPosChanged — [L198–230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L198-L230)

`void CCoolDialogBar::OnWindowPosChanged(WINDOWPOS FAR* lpwndpos)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L200) **call_expression** `CControlBar::OnWindowPosChanged(lpwndpos)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L202) **binary_expression** `!::IsWindow(m_hWnd) \|\| m_cDialog==NULL`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L202) **binary_expression** `m_cDialog==NULL`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L202) **call_expression** `::IsWindow(m_hWnd)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L202) **if_statement** `if(!::IsWindow(m_hWnd) \|\| m_cDialog==NULL)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L202) **unary_expression** `!::IsWindow(m_hWnd)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L203) **return_statement** `return;`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L204) **call_expression** `::IsWindow(m_cDialog->m_hWnd)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L204) **if_statement** `if(!::IsWindow(m_cDialog->m_hWnd))`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L204) **unary_expression** `!::IsWindow(m_cDialog->m_hWnd)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L205) **return_statement** `return;`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L206) **if_statement** `if (m_bInRecalcNC)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L209) **call_expression** `GetClientRect(rc)`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L210) **call_expression** `m_cDialog->MoveWindow(rc)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L211) **return_statement** `return;`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L215) **call_expression** `GetParent()`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L215) **call_expression** `GetParent()->GetDlgCtrlID()`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L215) **init_declarator** `nDockBarID = GetParent()->GetDlgCtrlID()`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L218) **binary_expression** `nDockBarID == m_nDockBarID`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L218) **if_statement** `if (nDockBarID == m_nDockBarID // no docking side change && (lpwndpos->flags & SWP_NOSIZE) // no size change && ((m_dwStyle & CBRS_BORDER_ANY) != CBRS_BORDER_ANY))`
- [L218–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L218-L219) **binary_expression** `nDockBarID == m_nDockBarID // no docking side change && (lpwndpos->flags & SWP_NOSIZE)`
- [L218–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L218-L220) **binary_expression** `nDockBarID == m_nDockBarID // no docking side change && (lpwndpos->flags & SWP_NOSIZE) // no size change && ((m_dwStyle & CBRS_BORDER_ANY) != CBRS_BORDER_ANY)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L219) **binary_expression** `lpwndpos->flags & SWP_NOSIZE`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L220) **binary_expression** `(m_dwStyle & CBRS_BORDER_ANY) != CBRS_BORDER_ANY`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L220) **binary_expression** `m_dwStyle & CBRS_BORDER_ANY`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L221) **return_statement** `return;`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L223) **assignment_expression** `m_nDockBarID = nDockBarID`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L226) **assignment_expression** `m_bInRecalcNC = TRUE`
- [L227–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L227-L228) **call_expression** `SetWindowPos(NULL, 0,0,0,0, SWP_NOSIZE \| SWP_NOMOVE \| SWP_NOZORDER \| SWP_FRAMECHANGED)`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L228) **binary_expression** `SWP_NOSIZE \| SWP_NOMOVE`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L228) **binary_expression** `SWP_NOSIZE \| SWP_NOMOVE \| SWP_NOZORDER`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L228) **binary_expression** `SWP_NOSIZE \| SWP_NOMOVE \| SWP_NOZORDER \| SWP_FRAMECHANGED`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L229) **assignment_expression** `m_bInRecalcNC = FALSE`

### CCoolDialogBar::OnSetCursor — [L232–242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L232-L242)

`BOOL CCoolDialogBar::OnSetCursor(CWnd* pWnd, UINT nHitTest, UINT message)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L234) **binary_expression** `(nHitTest != HTSIZE) \|\| m_bTracking`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L234) **binary_expression** `nHitTest != HTSIZE`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L234) **if_statement** `if ((nHitTest != HTSIZE) \|\| m_bTracking)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L235) **call_expression** `CControlBar::OnSetCursor(pWnd, nHitTest, message)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L235) **return_statement** `return CControlBar::OnSetCursor(pWnd, nHitTest, message);`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L237) **call_expression** `IsHorz()`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L237) **if_statement** `if (IsHorz())`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L238) **call_expression** `LoadCursor(NULL, IDC_SIZENS)`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L238) **call_expression** `SetCursor(LoadCursor(NULL, IDC_SIZENS))`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L240) **call_expression** `LoadCursor(NULL, IDC_SIZEWE)`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L240) **call_expression** `SetCursor(LoadCursor(NULL, IDC_SIZEWE))`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L241) **return_statement** `return TRUE;`

### CCoolDialogBar::OnLButtonUp — [L247–256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L247-L256)

`void CCoolDialogBar::OnLButtonUp(UINT nFlags, CPoint point)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L249) **if_statement** `if (!m_bTracking)`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L249) **unary_expression** `!m_bTracking`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L250) **call_expression** `CControlBar::OnLButtonUp(nFlags, point)`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L253) **call_expression** `ClientToWnd(point)`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L254) **call_expression** `StopTracking(TRUE)`

### CCoolDialogBar::OnMouseMove — [L258–288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L258-L288)

`void CCoolDialogBar::OnMouseMove(UINT nFlags, CPoint point)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L260) **binary_expression** `IsFloating() \|\| !m_bTracking`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L260) **call_expression** `IsFloating()`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L260) **if_statement** `if (IsFloating() \|\| !m_bTracking)`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L260) **unary_expression** `!m_bTracking`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L262) **call_expression** `CControlBar::OnMouseMove(nFlags, point)`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L263) **return_statement** `return;`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L266) **call_expression** `m_rectTracker.CenterPoint()`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L266) **init_declarator** `cpt = m_rectTracker.CenterPoint()`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L268) **call_expression** `ClientToWnd(point)`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L270) **call_expression** `IsHorz()`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L270) **if_statement** `if (IsHorz())`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L272) **binary_expression** `cpt.y != point.y`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L272) **if_statement** `if (cpt.y != point.y)`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L274) **call_expression** `OnInvertTracker(m_rectTracker)`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L275) **binary_expression** `point.y - cpt.y`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L275) **call_expression** `m_rectTracker.OffsetRect(0, point.y - cpt.y)`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L276) **call_expression** `OnInvertTracker(m_rectTracker)`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L281) **binary_expression** `cpt.x != point.x`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L281) **if_statement** `if (cpt.x != point.x)`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L283) **call_expression** `OnInvertTracker(m_rectTracker)`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L284) **binary_expression** `point.x - cpt.x`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L284) **call_expression** `m_rectTracker.OffsetRect(point.x - cpt.x, 0)`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L285) **call_expression** `OnInvertTracker(m_rectTracker)`

### CCoolDialogBar::OnNcCalcSize — [L290–339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L290-L339)

`void CCoolDialogBar::OnNcCalcSize(BOOL bCalcValidRects, NCCALCSIZE_PARAMS FAR* lpncsp)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L293) **call_expression** `GetWindowRect(m_rectBorder)`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L294) **assignment_expression** `m_rectBorder = CRect(0, 0, m_rectBorder.Width(), m_rectBorder.Height())`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L294) **call_expression** `CRect(0, 0, m_rectBorder.Width(), m_rectBorder.Height())`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L294) **call_expression** `m_rectBorder.Height()`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L294) **call_expression** `m_rectBorder.Width()`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L296) **binary_expression** `m_dwStyle \| CBRS_BORDER_ANY`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L296) **init_declarator** `dwBorderStyle = m_dwStyle \| CBRS_BORDER_ANY`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L298) **switch_statement** `switch(m_nDockBarID)`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L300) **case_statement** `case AFX_IDW_DOCKBAR_TOP`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L301) **assignment_expression** `dwBorderStyle &= ~CBRS_BORDER_BOTTOM`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L301) **unary_expression** `~CBRS_BORDER_BOTTOM`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L302) **assignment_expression** `lpncsp->rgrc[0].left += m_cxGripper`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L303) **assignment_expression** `lpncsp->rgrc[0].bottom += -m_cxEdge`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L303) **unary_expression** `-m_cxEdge`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L304) **assignment_expression** `lpncsp->rgrc[0].top += m_cxBorder`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L305) **assignment_expression** `lpncsp->rgrc[0].right += -m_cxBorder`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L305) **unary_expression** `-m_cxBorder`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L306) **assignment_expression** `m_rectBorder.top = m_rectBorder.bottom - m_cxEdge`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L306) **binary_expression** `m_rectBorder.bottom - m_cxEdge`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L307) **break_statement** `break;`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L309) **case_statement** `case AFX_IDW_DOCKBAR_BOTTOM`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L310) **assignment_expression** `dwBorderStyle &= ~CBRS_BORDER_TOP`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L310) **unary_expression** `~CBRS_BORDER_TOP`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L311) **assignment_expression** `lpncsp->rgrc[0].left += m_cxGripper`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L312) **assignment_expression** `lpncsp->rgrc[0].top += m_cxEdge`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L313) **assignment_expression** `lpncsp->rgrc[0].bottom += -m_cxBorder`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L313) **unary_expression** `-m_cxBorder`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L314) **assignment_expression** `lpncsp->rgrc[0].right += -m_cxBorder`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L314) **unary_expression** `-m_cxBorder`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L315) **assignment_expression** `m_rectBorder.bottom = m_rectBorder.top + m_cxEdge`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L315) **binary_expression** `m_rectBorder.top + m_cxEdge`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L316) **break_statement** `break;`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L317) **case_statement** `case AFX_IDW_DOCKBAR_LEFT`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L318) **assignment_expression** `dwBorderStyle &= ~CBRS_BORDER_RIGHT`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L318) **unary_expression** `~CBRS_BORDER_RIGHT`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L319) **assignment_expression** `lpncsp->rgrc[0].right += -m_cxEdge`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L319) **unary_expression** `-m_cxEdge`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L320) **assignment_expression** `lpncsp->rgrc[0].left += m_cxBorder`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L321) **assignment_expression** `lpncsp->rgrc[0].bottom += -m_cxBorder`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L321) **unary_expression** `-m_cxBorder`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L322) **assignment_expression** `lpncsp->rgrc[0].top += m_cxGripper`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L323) **assignment_expression** `m_rectBorder.left = m_rectBorder.right - m_cxEdge`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L323) **binary_expression** `m_rectBorder.right - m_cxEdge`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L324) **break_statement** `break;`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L325) **case_statement** `case AFX_IDW_DOCKBAR_RIGHT`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L326) **assignment_expression** `dwBorderStyle &= ~CBRS_BORDER_LEFT`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L326) **unary_expression** `~CBRS_BORDER_LEFT`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L327) **assignment_expression** `lpncsp->rgrc[0].left += m_cxEdge`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L328) **assignment_expression** `lpncsp->rgrc[0].right += -m_cxBorder`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L328) **unary_expression** `-m_cxBorder`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L329) **assignment_expression** `lpncsp->rgrc[0].bottom += -m_cxBorder`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L329) **unary_expression** `-m_cxBorder`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L330) **assignment_expression** `lpncsp->rgrc[0].top += m_cxGripper`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L331) **assignment_expression** `m_rectBorder.right = m_rectBorder.left + m_cxEdge`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L331) **binary_expression** `m_rectBorder.left + m_cxEdge`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L332) **break_statement** `break;`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L333) **case_statement** `default`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L334) **call_expression** `m_rectBorder.SetRectEmpty()`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L335) **break_statement** `break;`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L338) **call_expression** `SetBarStyle(dwBorderStyle)`

### CCoolDialogBar::OnNcPaint — [L341–354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L341-L354)

`void CCoolDialogBar::OnNcPaint()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L343) **call_expression** `EraseNonClient()`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L345) **init_declarator** `dc(this)`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L346) **call_expression** `GetSysColor(COLOR_BTNHIGHLIGHT)`
- [L346–347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L346-L347) **call_expression** `dc.Draw3dRect(m_rectBorder, GetSysColor(COLOR_BTNHIGHLIGHT), GetSysColor(COLOR_BTNSHADOW))`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L347) **call_expression** `GetSysColor(COLOR_BTNSHADOW)`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L349) **call_expression** `DrawGripper(dc)`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L352) **call_expression** `GetClientRect( &pRect )`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L353) **call_expression** `InvalidateRect( &pRect, TRUE )`

### CCoolDialogBar::OnNcLButtonDown — [L356–374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L356-L374)

`void CCoolDialogBar::OnNcLButtonDown(UINT nHitTest, CPoint point)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L358) **if_statement** `if (m_bTracking)`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L358) **return_statement** `return;`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L360) **binary_expression** `(nHitTest == HTSYSMENU) && !IsFloating()`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L360) **binary_expression** `nHitTest == HTSYSMENU`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L360) **call_expression** `IsFloating()`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L360) **if_statement** `if((nHitTest == HTSYSMENU) && !IsFloating())`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L360) **unary_expression** `!IsFloating()`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L361) **call_expression** `GetDockingFrame()`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L361) **call_expression** `GetDockingFrame()->ShowControlBar(this, FALSE, FALSE)`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L362) **binary_expression** `(nHitTest == HTMINBUTTON) && !IsFloating()`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L362) **binary_expression** `nHitTest == HTMINBUTTON`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L362) **call_expression** `IsFloating()`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L362) **if_statement** `if ((nHitTest == HTMINBUTTON) && !IsFloating())`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L362) **unary_expression** `!IsFloating()`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L363) **call_expression** `m_pDockContext->ToggleDocking()`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L364) **binary_expression** `(nHitTest == HTCAPTION) && !IsFloating()`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L364) **binary_expression** `(nHitTest == HTCAPTION) && !IsFloating() && (m_pDockBar != NULL)`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L364) **binary_expression** `m_pDockBar != NULL`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L364) **binary_expression** `nHitTest == HTCAPTION`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L364) **call_expression** `IsFloating()`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L364) **if_statement** `if ((nHitTest == HTCAPTION) && !IsFloating() && (m_pDockBar != NULL))`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L364) **unary_expression** `!IsFloating()`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L367) **binary_expression** `m_pDockContext != NULL`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L367) **call_expression** `ASSERT(m_pDockContext != NULL)`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L368) **call_expression** `m_pDockContext->StartDrag(point)`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L370) **binary_expression** `(nHitTest == HTSIZE) && !IsFloating()`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L370) **binary_expression** `nHitTest == HTSIZE`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L370) **call_expression** `IsFloating()`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L370) **if_statement** `if ((nHitTest == HTSIZE) && !IsFloating())`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L370) **unary_expression** `!IsFloating()`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L371) **call_expression** `StartTracking()`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L373) **call_expression** `CControlBar::OnNcLButtonDown(nHitTest, point)`

### CCoolDialogBar::OnNcHitTest — [L376–394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L376-L394)

`LRESULT CCoolDialogBar::OnNcHitTest(CPoint point)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L378) **call_expression** `IsFloating()`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L378) **if_statement** `if (IsFloating())`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L379) **call_expression** `CControlBar::OnNcHitTest(point)`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L379) **return_statement** `return CControlBar::OnNcHitTest(point);`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L382) **call_expression** `GetWindowRect(rc)`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L383) **call_expression** `point.Offset(-rc.left, -rc.top)`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L383) **unary_expression** `-rc.left`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L383) **unary_expression** `-rc.top`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L384) **call_expression** `m_rectClose.PtInRect(point)`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L384) **if_statement** `if(m_rectClose.PtInRect(point))`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L385) **return_statement** `return HTSYSMENU;`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L386) **call_expression** `m_rectUndock.PtInRect(point)`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L386) **if_statement** `if (m_rectUndock.PtInRect(point))`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L387) **return_statement** `return HTMINBUTTON;`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L388) **call_expression** `m_rectGripper.PtInRect(point)`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L388) **if_statement** `if (m_rectGripper.PtInRect(point))`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L389) **return_statement** `return HTCAPTION;`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L390) **call_expression** `m_rectBorder.PtInRect(point)`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L390) **if_statement** `if (m_rectBorder.PtInRect(point))`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L391) **return_statement** `return HTSIZE;`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L393) **call_expression** `CControlBar::OnNcHitTest(point)`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L393) **return_statement** `return CControlBar::OnNcHitTest(point);`

### CCoolDialogBar::OnLButtonDown — [L396–410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L396-L410)

`void CCoolDialogBar::OnLButtonDown(UINT nFlags, CPoint point)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L399) **binary_expression** `m_pDockBar != NULL`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L399) **if_statement** `if (m_pDockBar != NULL)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L402) **binary_expression** `m_pDockContext != NULL`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L402) **call_expression** `ASSERT(m_pDockContext != NULL)`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L403) **call_expression** `ClientToScreen(&point)`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L404) **call_expression** `m_pDockContext->StartDrag(point)`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L408) **call_expression** `CWnd::OnLButtonDown(nFlags, point)`

### CCoolDialogBar::OnLButtonDblClk — [L412–425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L412-L425)

`void CCoolDialogBar::OnLButtonDblClk(UINT nFlags, CPoint point)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L415) **binary_expression** `m_pDockBar != NULL`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L415) **if_statement** `if (m_pDockBar != NULL)`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L418) **binary_expression** `m_pDockContext != NULL`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L418) **call_expression** `ASSERT(m_pDockContext != NULL)`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L419) **call_expression** `m_pDockContext->ToggleDocking()`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L423) **call_expression** `CWnd::OnLButtonDblClk(nFlags, point)`

### CCoolDialogBar::StartTracking — [L427–442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L427-L442)

`void CCoolDialogBar::StartTracking()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L429) **call_expression** `SetCapture()`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L432) **binary_expression** `RDW_ALLCHILDREN \| RDW_UPDATENOW`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L432) **call_expression** `RedrawWindow(NULL, NULL, RDW_ALLCHILDREN \| RDW_UPDATENOW)`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L433) **call_expression** `m_pDockSite->LockWindowUpdate()`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L435) **assignment_expression** `m_ptOld = m_rectBorder.CenterPoint()`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L435) **call_expression** `m_rectBorder.CenterPoint()`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L436) **assignment_expression** `m_bTracking = TRUE`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L438) **assignment_expression** `m_rectTracker = m_rectBorder`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L439) **assignment_expression** `m_rectTracker.bottom -= 4`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L439) **call_expression** `IsHorz()`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L439) **if_statement** `if (!IsHorz())`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L439) **unary_expression** `!IsHorz()`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L441) **call_expression** `OnInvertTracker(m_rectTracker)`

### CCoolDialogBar::OnCaptureChanged — [L444–450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L444-L450)

`void CCoolDialogBar::OnCaptureChanged(CWnd *pWnd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L446) **binary_expression** `m_bTracking && pWnd != this`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L446) **binary_expression** `pWnd != this`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L446) **if_statement** `if (m_bTracking && pWnd != this)`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L447) **call_expression** `StopTracking(FALSE)`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L449) **call_expression** `CControlBar::OnCaptureChanged(pWnd)`

### CCoolDialogBar::StopTracking — [L452–490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L452-L490)

`void CCoolDialogBar::StopTracking(BOOL bAccept)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L454) **call_expression** `OnInvertTracker(m_rectTracker)`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L455) **call_expression** `m_pDockSite->UnlockWindowUpdate()`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L456) **assignment_expression** `m_bTracking = FALSE`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L457) **call_expression** `ReleaseCapture()`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L459) **if_statement** `if (!bAccept)`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L459) **return_statement** `return;`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L459) **unary_expression** `!bAccept`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L463) **call_expression** `m_pDockSite->GetWindowRect(rcc)`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L465) **assignment_expression** `newsize = IsHorz() ? m_sizeHorz.cy : m_sizeVert.cx`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L465) **call_expression** `IsHorz()`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L465) **conditional_expression** `IsHorz() ? m_sizeHorz.cy : m_sizeVert.cx`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L466) **assignment_expression** `maxsize = newsize + (IsHorz() ? rcc.Height() : rcc.Width())`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L466) **binary_expression** `newsize + (IsHorz() ? rcc.Height() : rcc.Width())`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L466) **call_expression** `IsHorz()`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L466) **call_expression** `rcc.Height()`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L466) **call_expression** `rcc.Width()`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L466) **conditional_expression** `IsHorz() ? rcc.Height() : rcc.Width()`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L467) **assignment_expression** `minsize = IsHorz() ? m_sizeMin.cy : m_sizeMin.cx`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L467) **call_expression** `IsHorz()`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L467) **conditional_expression** `IsHorz() ? m_sizeMin.cy : m_sizeMin.cx`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L469) **call_expression** `m_rectTracker.CenterPoint()`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L469) **init_declarator** `point = m_rectTracker.CenterPoint()`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L470) **switch_statement** `switch (m_nDockBarID)`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L472) **case_statement** `case AFX_IDW_DOCKBAR_TOP`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L473) **assignment_expression** `newsize += point.y - m_ptOld.y`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L473) **binary_expression** `point.y - m_ptOld.y`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L473) **break_statement** `break;`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L474) **case_statement** `case AFX_IDW_DOCKBAR_BOTTOM`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L475) **assignment_expression** `newsize += -point.y + m_ptOld.y`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L475) **binary_expression** `-point.y + m_ptOld.y`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L475) **break_statement** `break;`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L475) **unary_expression** `-point.y`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L476) **case_statement** `case AFX_IDW_DOCKBAR_LEFT`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L477) **assignment_expression** `newsize += point.x - m_ptOld.x`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L477) **binary_expression** `point.x - m_ptOld.x`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L477) **break_statement** `break;`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L478) **case_statement** `case AFX_IDW_DOCKBAR_RIGHT`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L479) **assignment_expression** `newsize += -point.x + m_ptOld.x`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L479) **binary_expression** `-point.x + m_ptOld.x`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L479) **break_statement** `break;`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L479) **unary_expression** `-point.x`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L482) **assignment_expression** `newsize = max(minsize, min(maxsize, newsize))`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L482) **call_expression** `max(minsize, min(maxsize, newsize))`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L482) **call_expression** `min(maxsize, newsize)`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L484) **call_expression** `IsHorz()`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L484) **if_statement** `if (IsHorz())`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L485) **assignment_expression** `m_sizeHorz.cy = newsize`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L487) **assignment_expression** `m_sizeVert.cx = newsize`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L489) **call_expression** `m_pDockSite->RecalcLayout()`

### CCoolDialogBar::OnInvertTracker — [L492–519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L492-L519)

`void CCoolDialogBar::OnInvertTracker(const CRect& rect)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L494) **call_expression** `ASSERT_VALID(this)`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L495) **call_expression** `ASSERT(!rect.IsRectEmpty())`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L495) **call_expression** `rect.IsRectEmpty()`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L495) **unary_expression** `!rect.IsRectEmpty()`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L496) **call_expression** `ASSERT(m_bTracking)`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L498) **init_declarator** `rct = rect`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L499) **call_expression** `GetWindowRect(rcc)`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L500) **call_expression** `m_pDockSite->GetWindowRect(rcf)`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L502) **binary_expression** `rcc.left - rcf.left`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L502) **binary_expression** `rcc.top - rcf.top`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L502) **call_expression** `rct.OffsetRect(rcc.left - rcf.left, rcc.top - rcf.top)`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L503) **call_expression** `rct.DeflateRect(1, 1)`
- [L505–506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L505-L506) **call_expression** `m_pDockSite->GetDCEx(NULL, DCX_WINDOW\|DCX_CACHE\|DCX_LOCKWINDOWUPDATE)`
- [L505–506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L505-L506) **init_declarator** `*pDC = m_pDockSite->GetDCEx(NULL, DCX_WINDOW\|DCX_CACHE\|DCX_LOCKWINDOWUPDATE)`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L506) **binary_expression** `DCX_WINDOW\|DCX_CACHE`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L506) **binary_expression** `DCX_WINDOW\|DCX_CACHE\|DCX_LOCKWINDOWUPDATE`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L508) **call_expression** `CDC::GetHalftoneBrush()`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L508) **init_declarator** `* pBrush = CDC::GetHalftoneBrush()`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L509) **init_declarator** `hOldBrush = NULL`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L510) **binary_expression** `pBrush != NULL`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L510) **if_statement** `if (pBrush != NULL)`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L511) **assignment_expression** `hOldBrush = (HBRUSH)SelectObject(pDC->m_hDC, pBrush->m_hObject)`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L511) **call_expression** `SelectObject(pDC->m_hDC, pBrush->m_hObject)`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L511) **cast_expression** `(HBRUSH)SelectObject(pDC->m_hDC, pBrush->m_hObject)`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L513) **call_expression** `pDC->PatBlt(rct.left, rct.top, rct.Width(), rct.Height(), PATINVERT)`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L513) **call_expression** `rct.Height()`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L513) **call_expression** `rct.Width()`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L515) **binary_expression** `hOldBrush != NULL`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L515) **if_statement** `if (hOldBrush != NULL)`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L516) **call_expression** `SelectObject(pDC->m_hDC, hOldBrush)`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L518) **call_expression** `m_pDockSite->ReleaseDC(pDC)`

### CCoolDialogBar::IsHorz — [L521–525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L521-L525)

`BOOL CCoolDialogBar::IsHorz() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L523) **binary_expression** `m_nDockBarID == AFX_IDW_DOCKBAR_TOP`
- [L523–524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L523-L524) **binary_expression** `m_nDockBarID == AFX_IDW_DOCKBAR_TOP \|\| m_nDockBarID == AFX_IDW_DOCKBAR_BOTTOM`
- [L523–524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L523-L524) **return_statement** `return (m_nDockBarID == AFX_IDW_DOCKBAR_TOP \|\| m_nDockBarID == AFX_IDW_DOCKBAR_BOTTOM);`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L524) **binary_expression** `m_nDockBarID == AFX_IDW_DOCKBAR_BOTTOM`

### CCoolDialogBar::ClientToWnd — [L527–535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L527-L535)

`CPoint& CCoolDialogBar::ClientToWnd(CPoint& point)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L529) **binary_expression** `m_nDockBarID == AFX_IDW_DOCKBAR_BOTTOM`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L529) **if_statement** `if (m_nDockBarID == AFX_IDW_DOCKBAR_BOTTOM)`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L530) **assignment_expression** `point.y += m_cxEdge`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L531) **binary_expression** `m_nDockBarID == AFX_IDW_DOCKBAR_RIGHT`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L531) **if_statement** `if (m_nDockBarID == AFX_IDW_DOCKBAR_RIGHT)`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L532) **assignment_expression** `point.x += m_cxEdge`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L534) **return_statement** `return point;`

### CCoolDialogBar::DrawGripper — [L537–615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L537-L615)

`void CCoolDialogBar::DrawGripper(CDC & dc)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L540) **binary_expression** `m_dwStyle & CBRS_FLOATING`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L540) **if_statement** `if( m_dwStyle & CBRS_FLOATING )`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L541) **return_statement** `return;`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L546) **call_expression** `m_pDockSite->RecalcLayout()`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L550) **call_expression** `GetWindowRect( gripper )`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L551) **call_expression** `ScreenToClient( gripper )`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L552) **call_expression** `gripper.OffsetRect( -gripper.left, -gripper.top )`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L552) **unary_expression** `-gripper.left`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L552) **unary_expression** `-gripper.top`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L554) **binary_expression** `m_dwStyle & CBRS_ORIENT_HORZ`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L554) **if_statement** `if( m_dwStyle & CBRS_ORIENT_HORZ )`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L557) **assignment_expression** `m_rectGripper.top = gripper.top + 40`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L557) **binary_expression** `gripper.top + 40`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L558) **assignment_expression** `m_rectGripper.bottom = gripper.bottom`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L559) **assignment_expression** `m_rectGripper.left = gripper.left`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L560) **assignment_expression** `m_rectGripper.right = gripper.left + 20`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L560) **binary_expression** `gripper.left + 20`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L563) **assignment_expression** `m_rectClose.left = gripper.left + 7`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L563) **binary_expression** `gripper.left + 7`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L564) **assignment_expression** `m_rectClose.right = m_rectClose.left + 12`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L564) **binary_expression** `m_rectClose.left + 12`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L565) **assignment_expression** `m_rectClose.top = gripper.top + 10`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L565) **binary_expression** `gripper.top + 10`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L566) **assignment_expression** `m_rectClose.bottom = m_rectClose.top + 12`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L566) **binary_expression** `m_rectClose.top + 12`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L567) **call_expression** `dc.DrawFrameControl(m_rectClose, DFC_CAPTION, DFCS_CAPTIONCLOSE)`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L570) **assignment_expression** `m_rectUndock = m_rectClose`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L571) **call_expression** `m_rectUndock.OffsetRect(0,13)`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L572) **call_expression** `dc.DrawFrameControl(m_rectUndock, DFC_CAPTION, DFCS_CAPTIONMAX)`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L574) **assignment_expression** `gripper.top += 38`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L575) **assignment_expression** `gripper.bottom -= 10`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L576) **assignment_expression** `gripper.left += 10`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L577) **assignment_expression** `gripper.right = gripper.left+3`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L577) **binary_expression** `gripper.left+3`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L578) **call_expression** `dc.Draw3dRect( gripper, m_clrBtnHilight, m_clrBtnShadow )`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L580) **call_expression** `gripper.OffsetRect(4, 0)`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L581) **call_expression** `dc.Draw3dRect( gripper, m_clrBtnHilight, m_clrBtnShadow )`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L587) **assignment_expression** `m_rectGripper.top = gripper.top`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L588) **assignment_expression** `m_rectGripper.bottom = gripper.top + 20`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L588) **binary_expression** `gripper.top + 20`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L589) **assignment_expression** `m_rectGripper.left = gripper.left`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L590) **assignment_expression** `m_rectGripper.right = gripper.right - 40`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L590) **binary_expression** `gripper.right - 40`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L593) **assignment_expression** `m_rectClose.right = gripper.right - 10`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L593) **binary_expression** `gripper.right - 10`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L594) **assignment_expression** `m_rectClose.left = m_rectClose.right - 11`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L594) **binary_expression** `m_rectClose.right - 11`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L595) **assignment_expression** `m_rectClose.top = gripper.top + 7`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L595) **binary_expression** `gripper.top + 7`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L596) **assignment_expression** `m_rectClose.bottom = m_rectClose.top + 11`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L596) **binary_expression** `m_rectClose.top + 11`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L597) **call_expression** `dc.DrawFrameControl(m_rectClose, DFC_CAPTION, DFCS_CAPTIONCLOSE)`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L601) **assignment_expression** `m_rectUndock = m_rectClose`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L602) **call_expression** `m_rectUndock.OffsetRect(-13,0)`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L603) **call_expression** `dc.DrawFrameControl(m_rectUndock, DFC_CAPTION, DFCS_CAPTIONMAX)`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L605) **assignment_expression** `gripper.right -= 38`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L606) **assignment_expression** `gripper.left += 10`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L607) **assignment_expression** `gripper.top += 10`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L608) **assignment_expression** `gripper.bottom = gripper.top+3`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L608) **binary_expression** `gripper.top+3`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L609) **call_expression** `dc.Draw3dRect( gripper, m_clrBtnHilight, m_clrBtnShadow )`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L611) **call_expression** `gripper.OffsetRect(0, 4)`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L612) **call_expression** `dc.Draw3dRect( gripper, m_clrBtnHilight, m_clrBtnShadow )`

### CCoolDialogBar::OnNcLButtonDblClk — [L617–630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L617-L630)

`void CCoolDialogBar::OnNcLButtonDblClk(UINT nHitTest, CPoint point)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L620) **binary_expression** `(m_pDockBar != NULL) && (nHitTest == HTCAPTION)`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L620) **binary_expression** `m_pDockBar != NULL`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L620) **binary_expression** `nHitTest == HTCAPTION`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L620) **if_statement** `if ((m_pDockBar != NULL) && (nHitTest == HTCAPTION))`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L623) **binary_expression** `m_pDockContext != NULL`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L623) **call_expression** `ASSERT(m_pDockContext != NULL)`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L624) **call_expression** `m_pDockContext->ToggleDocking()`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L628) **call_expression** `CWnd::OnNcLButtonDblClk(nHitTest, point)`

## Global, member initializer and inline expression evidence
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L42) **call_expression** `BEGIN_MESSAGE_MAP(CCoolDialogBar, CControlBar)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L44) **call_expression** `ON_WM_LBUTTONUP()`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L45) **call_expression** `ON_WM_MOUSEMOVE()`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L46) **call_expression** `ON_WM_SETCURSOR()`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L47) **call_expression** `ON_WM_WINDOWPOSCHANGED()`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L48) **call_expression** `ON_WM_NCPAINT()`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L49) **call_expression** `ON_WM_NCLBUTTONDOWN()`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L50) **call_expression** `ON_WM_NCHITTEST()`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L51) **call_expression** `ON_WM_NCCALCSIZE()`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L52) **call_expression** `ON_WM_LBUTTONDOWN()`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L53) **call_expression** `ON_WM_CAPTURECHANGED()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L54) **call_expression** `ON_WM_LBUTTONDBLCLK()`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L55) **call_expression** `ON_WM_NCLBUTTONDBLCLK()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L56) **call_expression** `ON_WM_SIZE()`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L58) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`ASSERT`](../../symbols/a3.md#sym-a3a5eee11eff02ce7d4eb6baf308a0819841a071): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L71), [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L367), [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L402), [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L418), [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L495), [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L496), [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L623)
- [`ASSERT_VALID`](../../symbols/29.md#sym-29e45f3e0e8c8c73bb59d7566865240313bc394d): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L70), [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L494)
- [`AfxRegisterWndClass`](../../symbols/f2.md#sym-f2ebc7a9f55d52fc46b9eb0dbdb0048b4a853d0b): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L77)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L42)
- [`CRect`](../../symbols/22.md#sym-22f8a48c52a7fb1603722f020c236538219e76a8): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L79), [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L294)
- [`CSize`](../../symbols/06.md#sym-066363f762e399c732848700263a21650f470940): [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L19), [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L20), [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L21), [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L22), [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L109), [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L111), [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L192), [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L195)
- [`CalcDynamicLayout`](../../symbols/33.md#sym-33b1d1450504cc8fb2f26a81008fa6a74373b327): [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L128)
- [`CenterPoint`](../../symbols/dd.md#sym-ddc8e95e96cb2aaf6bc0cc449643693dc2284629): [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L266), [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L435), [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L469)
- [`ClientToScreen`](../../symbols/dd.md#sym-ddb3107244e4a687a50346a3c89a564fc609af1e): [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L403)
- [`ClientToWnd`](../../symbols/18.md#sym-18888b750ad93bdf913acaa02bdaf3d2fcf8e2f9): [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L253), [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L268)
- [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L79), [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L85)
- [`CreateSolidBrush`](../../symbols/2e.md#sym-2ebe55b10b7afdb6cb2a1106955b0468290e048a): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L29)
- [`DeflateRect`](../../symbols/a8.md#sym-a8416285cdb3b86ba8507899628e37cef62bed3a): [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L503)
- [`Draw3dRect`](../../symbols/d4.md#sym-d44a84766ffcd9b440d0f4378e3140d1e5526f13): [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L346), [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L578), [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L581), [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L609), [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L612)
- [`DrawFrameControl`](../../symbols/c4.md#sym-c43924d3e6eda50b57a56a5b4825876356ccc210): [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L567), [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L572), [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L597), [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L603)
- [`DrawGripper`](../../symbols/f0.md#sym-f00b6a7f00f1488987ea3ecf0dfa3322af127c6c): [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L349)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L58)
- [`EraseNonClient`](../../symbols/74.md#sym-748caebbf014ad3c7bff8243e243e86b624fb417): [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L343)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L209), [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L352)
- [`GetControlBar`](../../symbols/4d.md#sym-4d0513eb3a8d21ddececd5a54701806c6fcea8cd): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L101), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L103)
- [`GetCursorPos`](../../symbols/81.md#sym-81f3f8a2657253af724c79eb18f319bc3148237d): [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L146)
- [`GetDCEx`](../../symbols/04.md#sym-047da63c451ceb2a30dcbfd84de01a9db0628e3f): [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L505)
- [`GetDlgCtrlID`](../../symbols/90.md#sym-90560121e7ea663c3c1acd7f94ff0031e314d00b): [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L215)
- [`GetDockingFrame`](../../symbols/16.md#sym-166d994453ad404f53e9addf601ac2513947f460): [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L361)
- [`GetHalftoneBrush`](../../symbols/e6.md#sym-e626d6b2a52888ccedb1b0734df195db8e1c1d0d): [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L508)
- [`GetParent`](../../symbols/7f.md#sym-7f3ad117787a4da60ab94bbb28a9a48439a095cf): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L120), [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L147), [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L215)
- [`GetSysColor`](../../symbols/08.md#sym-086c0232928f6ffe608babae68f89709b3d1ea2c): [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L16), [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L17), [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L29), [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L346), [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L347)
- [`GetSystemMetrics`](../../symbols/65.md#sym-65bc621d9277c6960c961a2cf0670eb4aa0592c6): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L33), [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L34), [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L35)
- [`GetWindowRect`](../../symbols/38.md#sym-3851c543b6c0d0d098e6529865ed42cdb49ef3ae): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L89), [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L101), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L103), [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L147), [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L293), [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L382), [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L463), [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L499), [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L500), [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L550)
- [`Height`](../../symbols/3f.md#sym-3f608b4935ead643d43b2642dc4ec863d170aa1d): [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L104), [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L294), [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L466), [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L513)
- [`InvalidateRect`](../../symbols/00.md#sym-008d7ffdaae610b8a5008f8d13c2529038ea85b9): [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L353)
- [`IsFloating`](../../symbols/4e.md#sym-4e6fca36a99caad4aae833901164bbc305e70e98): [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L106), [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L117), [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L141), [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L260), [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L360), [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L362), [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L364), [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L370), [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L378)
- [`IsHorz`](../../symbols/b7.md#sym-b75d0adb106dfc401439226735e82c633b30b1b1): [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L237), [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L270), [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L439), [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L465), [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L466), [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L467), [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L484)
- [`IsRectEmpty`](../../symbols/06.md#sym-06bbeea560547783fff77a6fd10caec57b57ddfd): [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L495)
- [`IsWindow`](../../symbols/47.md#sym-479815d152ad101a76e515f09ffeddae1f0f2a0d): [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L202), [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L204)
- [`LoadCursor`](../../symbols/60.md#sym-608bede2fb1f8ec565fb9811a29bbb366d163ebe): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L77), [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L238), [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L240)
- [`LockWindowUpdate`](../../symbols/ab.md#sym-abd1ddd948816dcb2c21deb08188f0d015fd6b27): [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L433)
- [`ModifyStyle`](../../symbols/2b.md#sym-2bfd231da7596d5b2206e412d3e696216e003b01): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L120)
- [`MoveWindow`](../../symbols/02.md#sym-020f8c0805540df8241b41730dfec4326d9b8287): [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L210)
- [`ON_WM_CAPTURECHANGED`](../../symbols/bd.md#sym-bd8bb6a8e6215b1661cbc5a9a9bba486aeacb75b): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L53)
- [`ON_WM_LBUTTONDBLCLK`](../../symbols/50.md#sym-50b5772e6fab328e98aa17b6a99fd1d5e89f134f): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L54)
- [`ON_WM_LBUTTONDOWN`](../../symbols/07.md#sym-07a956f8f3452c79aaecfc46881176d82b0b68f3): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L52)
- [`ON_WM_LBUTTONUP`](../../symbols/a8.md#sym-a8301b95aab059020dcf591cfed7e059addbdb1a): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L44)
- [`ON_WM_MOUSEMOVE`](../../symbols/8b.md#sym-8bdb4bc243473ffefcb3ed17230a1be087bb327a): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L45)
- [`ON_WM_NCCALCSIZE`](../../symbols/63.md#sym-6327c26caa4209b215556ed1c9fb58e7bdec3a0c): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L51)
- [`ON_WM_NCHITTEST`](../../symbols/3f.md#sym-3fa8258f43ddc61a3102eee425a78bd9b7759f84): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L50)
- [`ON_WM_NCLBUTTONDBLCLK`](../../symbols/d5.md#sym-d51c933e58f69d35901e1e29b953127f6cc41094): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L55)
- [`ON_WM_NCLBUTTONDOWN`](../../symbols/1c.md#sym-1cc4d3adb8a021048406b8cda0b0f7d0a8f6d810): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L49)
- [`ON_WM_NCPAINT`](../../symbols/00.md#sym-00abc327057abe6f5403fb339938d80d0be1cd71): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L48)
- [`ON_WM_SETCURSOR`](../../symbols/ea.md#sym-eadb7a39f6ef5343fc11ec51ebb9b25a10cfde14): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L46)
- [`ON_WM_SIZE`](../../symbols/ab.md#sym-ab0e7cb0de2c9c0ff4ec86a02c1a58da17b74d2f): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L56)
- [`ON_WM_WINDOWPOSCHANGED`](../../symbols/d4.md#sym-d473bf98b8600ca92999b982de99de8b81c6aedd): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L47)
- [`Offset`](../../symbols/ce.md#sym-ce667716547fa82bc8795ad7ef205e9410193ed0): [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L383)
- [`OffsetRect`](../../symbols/63.md#sym-6343db0fb94bcbc28524acc9b2e308b7a622e39d): [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L275), [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L284), [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L502), [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L552), [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L571), [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L580), [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L602), [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L611)
- [`OnCaptureChanged`](../../symbols/ee.md#sym-eee654cab1eebfe9a017c45e5704a1a8ae73c7a0): [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L449)
- [`OnInvertTracker`](../../symbols/d1.md#sym-d1b867330ba6d80a7c88c7ba9f0a55819cbffd73): [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L274), [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L276), [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L283), [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L285), [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L441), [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L454)
- [`OnLButtonDblClk`](../../symbols/31.md#sym-31270fd5a4f03c0111a0e9e61829c634c85fffb8): [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L423)
- [`OnLButtonDown`](../../symbols/3e.md#sym-3eebe818e6401b6b5488490a3ab7ec5d1caaf94e): [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L408)
- [`OnLButtonUp`](../../symbols/fd.md#sym-fdad8c702551068c02ee879bb2de18eb3dd1f267): [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L250)
- [`OnMouseMove`](../../symbols/8e.md#sym-8e355ca5ee4cc8298f634fa33c4d68201af06211): [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L262)
- [`OnNcHitTest`](../../symbols/aa.md#sym-aadf57f4620470fe00c0985c172cd6c50970fe12): [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L379), [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L393)
- [`OnNcLButtonDblClk`](../../symbols/c4.md#sym-c4562e3751b0ade78d85b1579b6f05b9b67da1f4): [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L628)
- [`OnNcLButtonDown`](../../symbols/17.md#sym-179bbfbcdfc920e60216342544e7f8ef962c6d11): [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L373)
- [`OnSetCursor`](../../symbols/f4.md#sym-f4fa4cbc679af9c7ec8345824d9e2c26fc47f246): [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L235)
- [`OnWindowPosChanged`](../../symbols/03.md#sym-03d40f7f2462187eabd8dca7552000771d333698): [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L200)
- [`PatBlt`](../../symbols/2a.md#sym-2a9c03de48d6d2a1f2702419beb3b4b7eae1f748): [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L513)
- [`PtInRect`](../../symbols/0a.md#sym-0a3d0b05f4d49362f35798fa81f05e6139748f4a): [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L384), [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L386), [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L388), [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L390)
- [`RecalcLayout`](../../symbols/fd.md#sym-fd0e9db44175ba25046db07b9ec49e02abafaa85): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L127), [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L489), [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L546)
- [`RedrawWindow`](../../symbols/50.md#sym-5051f1c8c5360d01d6f68cb6ecaab42de668c47e): [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L432)
- [`ReleaseCapture`](../../symbols/d0.md#sym-d07f04818289ad3cfb38f9d5a93f3d16c6beb05f): [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L457)
- [`ReleaseDC`](../../symbols/3b.md#sym-3b9755e62695388a7284cbc7a067ae3a3f1b23d0): [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L518)
- [`ScreenToClient`](../../symbols/c8.md#sym-c877fea9c93bd11e62daf11f622f5b3c3e93b7a6): [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L551)
- [`SelectObject`](../../symbols/a1.md#sym-a1febeacddc26412a79f1f9ea7f225f5cf2835f9): [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L511), [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L516)
- [`SetBarStyle`](../../symbols/fa.md#sym-fa838f90f53fe47dc7365ad837b02e59649ceff2): [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L338)
- [`SetCapture`](../../symbols/8e.md#sym-8e8543b6d80698cbd372b19493a1b8b0cd939154): [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L429)
- [`SetCursor`](../../symbols/f2.md#sym-f25decfd013a6d0b3dba29a72244c591fe21b7f5): [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L238), [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L240)
- [`SetRectEmpty`](../../symbols/69.md#sym-69f73224fd5169557d04ed313ff461fc3f7c742d): [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L334)
- [`SetWindowPos`](../../symbols/6a.md#sym-6a363a78b76687678ba719627a0c707cb56d28ac): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L124), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L227)
- [`ShowControlBar`](../../symbols/0b.md#sym-0b2353b9ebc31da8bbae191f5fe890bb6ca88840): [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L361)
- [`Size`](../../symbols/b7.md#sym-b7152342a267362add3c0d7f69f720f7a9c76c9e): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L90)
- [`StartDrag`](../../symbols/82.md#sym-828ebaf9f85406a651b99d671a3f43600fbbcc73): [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L368), [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L404)
- [`StartTracking`](../../symbols/84.md#sym-841880bbe86bc2588605066af0eeeacc67db46b3): [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L371)
- [`StopTracking`](../../symbols/3f.md#sym-3f39972e807a4a613c98d653b19dd068608488d1): [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L254), [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L447)
- [`ToggleDocking`](../../symbols/75.md#sym-75e47e840bbdf0bc6ebc2262700682dee97d2d05): [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L363), [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L419), [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L624)
- [`UnlockWindowUpdate`](../../symbols/db.md#sym-dbf2e88cb6b425924f59c94a5572ca397d56d78e): [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L455)
- [`UpdateDialogControls`](../../symbols/49.md#sym-498be8a2c238801a8f0dda4c12b542ed031901f1): [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L65)
- [`Width`](../../symbols/a5.md#sym-a58ddf50c5ea5c03802da919dd5953bbf82ebd74): [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L102), [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L294), [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L466), [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L513)
- [`max`](../../symbols/07.md#sym-0706025b2bbcec1ed8d64822f4eccd96314938d0): [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L152), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L154), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L164), [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L166), [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L174), [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L176), [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L183), [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L185), [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L193), [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L195), [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L482)
- [`min`](../../symbols/b6.md#sym-b6c935d4f3c7b220fa038613a1f9c1b56b255a86): [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L156), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L159), [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L168), [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L178), [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L482)

## Lexical fallback (review macro or parser coverage)
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L63) `void CCoolDialogBar::OnUpdateCmdUI(class CFrameWnd *pTarget, int bDisableIfNoHndler)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L68) `BOOL CCoolDialogBar::Create(CWnd* pParentWnd, CDialog *pDialog, CString &pTitle, UINT nID, DWORD dwStyle)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L110) `else`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L194) `else`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L198) `void CCoolDialogBar::OnWindowPosChanged(WINDOWPOS FAR* lpwndpos)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L232) `BOOL CCoolDialogBar::OnSetCursor(CWnd* pWnd, UINT nHitTest, UINT message)`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L239) `else`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L251) `else`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L279) `else`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L290) `void CCoolDialogBar::OnNcCalcSize(BOOL bCalcValidRects, NCCALCSIZE_PARAMS FAR* lpncsp)`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L372) `else`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L392) `else`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L406) `else`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L421) `else`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L444) `void CCoolDialogBar::OnCaptureChanged(CWnd *pWnd)`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L486) `else`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L584) `else {`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L626) `else`

## Parser issue locations
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L198) ERROR
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CoolDialogBar.cpp#L290) ERROR
