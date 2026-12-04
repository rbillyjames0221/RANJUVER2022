# RanSource/BugTrap/Splitter.cpp

Source: [RanSource/BugTrap/Splitter.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp)

- Encoding: `utf-8-sig`; lines: 474
- Parsed function definitions: 20; syntax errors: 1
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L1) `stdafx.h` — relative-exact: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L16) `Splitter.h` — relative-exact: [RanSource/BugTrap/Splitter.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L17) `BugTrapUtils.h` — relative-exact: [RanSource/BugTrap/BugTrapUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L18) `Globals.h` — relative-exact: [RanSource/BugTrap/Globals.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Globals.h)

## Types, fields, declarations, enumerators and macros
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L21-L22) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L20) `#ifdef _DEBUG`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L21) `#define new DEBUG_NEW`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L22) `#endif`

## Function list
- [L28–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L28-L35) `CSplitter::CSplitter(SPLITTER_DIRECTION eDirection, bool bProportionalMode)` → [`CSplitter`](../../symbols/98.md#sym-9883686bf2779a9436ed57fe9510db51431f45b2)
- [L40–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L40-L47) `void CSplitter::SetDirection(SPLITTER_DIRECTION eDirection)` → [`SetDirection`](../../symbols/fb.md#sym-fb194d8f58cdb30948e443302e765017b3353801)
- [L49–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L49-L55) `void CSplitter::ResetSplitterPos(void)` → [`ResetSplitterPos`](../../symbols/e1.md#sym-e1656f37ace07b27a28cc90effc6bf723924ad1e)
- [L60–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L60-L78) `void CSplitter::GetSplitterBarRect(RECT& rect) const` → [`GetSplitterBarRect`](../../symbols/9c.md#sym-9c7eedd1ef3d75b057991095023b57bc114e8b24)
- [L84–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L84-L90) `BOOL CSplitter::HitTest(const POINT& point) const` → [`HitTest`](../../symbols/05.md#sym-05b3b8af3c7b0dc8e5023ef55fd8d6d7e1ea2ea8)
- [L97–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L97-L103) `BOOL CSplitter::HitTest(int x, int y) const` → [`HitTest`](../../symbols/05.md#sym-05b3b8af3c7b0dc8e5023ef55fd8d6d7e1ea2ea8)
- [L110–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L110-L131) `BOOL CSplitter::DrawPanel(HDC hdc, int iPanel) const` → [`DrawPanel`](../../symbols/a8.md#sym-a833564ccb0f42fd366ad67d1db3cf76fe9e88bd)
- [L136–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L136-L142) `void CSplitter::DrawSplitter(HDC hdc) const` → [`DrawSplitter`](../../symbols/c3.md#sym-c3279f694efa6edf8870ea82c320d9d767e2adea)
- [L147–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L147-L154) `void CSplitter::DrawSplitterBar(HDC hdc) const` → [`DrawSplitterBar`](../../symbols/18.md#sym-182d729af1c629f7f361bba2ce597b5c82a1e94a)
- [L161–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L161-L178) `BOOL CSplitter::SetPanel(int iPanel, HWND hwndPanel)` → [`SetPanel`](../../symbols/04.md#sym-043a9d2872f5f25f5bb602b465b787edcc5fd0c7)
- [L186–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L186-L236) `BOOL CSplitter::CalcPanelRect(int iPanel, RECT& rect, bool bShrinkRect) const` → [`CalcPanelRect`](../../symbols/6b.md#sym-6b2b6f8f23a94c8a91f7aca3fca5a1029753282f)
- [L238–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L238-L259) `void CSplitter::UpdateLayout(void)` → [`UpdateLayout`](../../symbols/31.md#sym-310a4e53fd5159d7cc4140f342c318e12c1c94a9)
- [L264–290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L264-L290) `void CSplitter::ResizeSplitter(int nSplitterSize)` → [`ResizeSplitter`](../../symbols/e2.md#sym-e28fb6934c7e6a510e380f39e42f52c8af26b2c5)
- [L295–310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L295-L310) `void CSplitter::SetSplitterPos(int nSplitterPos)` → [`SetSplitterPos`](../../symbols/e6.md#sym-e629571e38aa1fd0dd0c1d4e5e0e985e3cc15e55)
- [L318–405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L318-L405) `LRESULT CALLBACK CSplitter::SplitterWndProc(HWND hwnd, UINT uMsg, WPARAM wParam, LPARAM lParam)` → [`SplitterWndProc`](../../symbols/9d.md#sym-9d9e8ceb868f6a8105e8f45b176e5533efab0804)
- [L410–419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L410-L419) `void CSplitter::Attach(HWND hwnd)` → [`Attach`](../../symbols/1a.md#sym-1afff0157ce3602cca97d4aee826ff3bb0a1d284)
- [L421–433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L421-L433) `void CSplitter::Detach(void)` → [`Detach`](../../symbols/3a.md#sym-3a095fef14a405d511c23851e4cbef7c3d327c1e)
- [L435–438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L435-L438) `void CSplitter::ClearSplitterPos(void)` → [`ClearSplitterPos`](../../symbols/8a.md#sym-8a7c92d57365b4920b4195b60628752f9a078db1)
- [L440–444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L440-L444) `void CSplitter::ClearPanels(void)` → [`ClearPanels`](../../symbols/38.md#sym-38d0a3ada0c70ea79feb8f4b7bb80155759bc53c)
- [L449–474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L449-L474) `int CSplitter::CalcSplitterSize(void) const` → [`CalcSplitterSize`](../../symbols/0d.md#sym-0df7338559048efd1ae8b64205e28367bb264f51)

### CSplitter::CSplitter — [L28–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L28-L35)

`CSplitter::CSplitter(SPLITTER_DIRECTION eDirection, bool bProportionalMode)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L30) **call_expression** `ClearPanels()`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L31) **assignment_expression** `m_pfnOldSplitterWndProc = NULL`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L32) **assignment_expression** `m_bProportionalMode = bProportionalMode`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L33) **call_expression** `SetDirection(eDirection)`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L34) **assignment_expression** `m_nSplitterSize = 0`

### CSplitter::SetDirection — [L40–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L40-L47)

`void CSplitter::SetDirection(SPLITTER_DIRECTION eDirection)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L42) **assignment_expression** `m_eDirection = eDirection`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L43) **if_statement** `if (m_hwnd)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L44) **call_expression** `ResetSplitterPos()`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L46) **call_expression** `ClearSplitterPos()`

### CSplitter::ResetSplitterPos — [L49–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L49-L55)

`void CSplitter::ResetSplitterPos(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L51) **binary_expression** `m_hwnd != NULL`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L51) **call_expression** `_ASSERTE(m_hwnd != NULL)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L52) **assignment_expression** `m_nSplitterSize = CalcSplitterSize()`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L52) **call_expression** `CalcSplitterSize()`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L53) **assignment_expression** `m_nIdealPos = m_nSplitterSize / 2`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L53) **assignment_expression** `m_nSplitterPos = m_nIdealPos = m_nSplitterSize / 2`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L53) **binary_expression** `m_nSplitterSize / 2`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L54) **call_expression** `UpdateLayout()`

### CSplitter::GetSplitterBarRect — [L60–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L60-L78)

`void CSplitter::GetSplitterBarRect(RECT& rect) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L62) **binary_expression** `m_hwnd != NULL`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L62) **call_expression** `_ASSERTE(m_hwnd != NULL)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L63) **call_expression** `GetClientRect(m_hwnd, &rect)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L64) **binary_expression** `m_eDirection == SD_VERTICAL`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L64) **call_expression** `GetSystemMetrics(m_eDirection == SD_VERTICAL ? SM_CYFRAME : SM_CXFRAME)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L64) **conditional_expression** `m_eDirection == SD_VERTICAL ? SM_CYFRAME : SM_CXFRAME`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L64) **init_declarator** `nBarSize = GetSystemMetrics(m_eDirection == SD_VERTICAL ? SM_CYFRAME : SM_CXFRAME)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L65) **binary_expression** `m_nSplitterPos + nBarSize`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L65) **init_declarator** `nSplitterBarEnd = m_nSplitterPos + nBarSize`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L66) **binary_expression** `m_eDirection == SD_VERTICAL`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L66) **if_statement** `if (m_eDirection == SD_VERTICAL)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L68) **assignment_expression** `rect.top = m_nSplitterPos`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L69) **binary_expression** `rect.bottom > nSplitterBarEnd`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L69) **if_statement** `if (rect.bottom > nSplitterBarEnd)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L70) **assignment_expression** `rect.bottom = nSplitterBarEnd`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L74) **assignment_expression** `rect.left = m_nSplitterPos`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L75) **binary_expression** `rect.right > nSplitterBarEnd`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L75) **if_statement** `if (rect.right > nSplitterBarEnd)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L76) **assignment_expression** `rect.right = nSplitterBarEnd`

### CSplitter::HitTest — [L84–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L84-L90)

`BOOL CSplitter::HitTest(const POINT& point) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L86) **binary_expression** `m_hwnd != NULL`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L86) **call_expression** `_ASSERTE(m_hwnd != NULL)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L88) **call_expression** `GetSplitterBarRect(rect)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L89) **call_expression** `PtInRect(&rect, point)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L89) **return_statement** `return PtInRect(&rect, point);`

### CSplitter::HitTest — [L97–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L97-L103)

`BOOL CSplitter::HitTest(int x, int y) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L100) **assignment_expression** `point.x = x`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L101) **assignment_expression** `point.y = y`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L102) **call_expression** `HitTest(point)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L102) **return_statement** `return HitTest(point);`

### CSplitter::DrawPanel — [L110–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L110-L131)

`BOOL CSplitter::DrawPanel(HDC hdc, int iPanel) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L112) **binary_expression** `m_hwnd != NULL`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L112) **call_expression** `_ASSERTE(m_hwnd != NULL)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L113) **binary_expression** `g_pResManager != NULL`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L113) **call_expression** `_ASSERTE(g_pResManager != NULL)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L114) **binary_expression** `iPanel < NUM_PANELS`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L114) **binary_expression** `iPanel >= 0`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L114) **binary_expression** `iPanel >= 0 && iPanel < NUM_PANELS`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L114) **if_statement** `if (iPanel >= 0 && iPanel < NUM_PANELS)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L117) **call_expression** `CalcPanelRect(iPanel, rect, false)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L118) **init_declarator** `hwndPanel = m_arrPanels[iPanel]`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L119) **binary_expression** `(GetWindowLong(hwndPanel, GWL_EXSTYLE) & WS_EX_CLIENTEDGE) == 0`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L119) **binary_expression** `GetWindowLong(hwndPanel, GWL_EXSTYLE) & WS_EX_CLIENTEDGE`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L119) **binary_expression** `hwndPanel == NULL`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L119) **binary_expression** `hwndPanel == NULL \|\| (GetWindowLong(hwndPanel, GWL_EXSTYLE) & WS_EX_CLIENTEDGE) == 0`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L119) **call_expression** `GetWindowLong(hwndPanel, GWL_EXSTYLE)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L119) **if_statement** `if (hwndPanel == NULL \|\| (GetWindowLong(hwndPanel, GWL_EXSTYLE) & WS_EX_CLIENTEDGE) == 0)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L121) **binary_expression** `GetSystemMetrics(SM_CXEDGE) * 2`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L121) **call_expression** `GetSystemMetrics(SM_CXEDGE)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L121) **init_declarator** `nCXEdge = GetSystemMetrics(SM_CXEDGE) * 2`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L122) **binary_expression** `GetSystemMetrics(SM_CYEDGE) * 2`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L122) **call_expression** `GetSystemMetrics(SM_CYEDGE)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L122) **init_declarator** `nCYEdge = GetSystemMetrics(SM_CYEDGE) * 2`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L123) **binary_expression** `rect.bottom - rect.top`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L123) **binary_expression** `rect.bottom - rect.top >= nCYEdge`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L123) **binary_expression** `rect.right - rect.left`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L123) **binary_expression** `rect.right - rect.left >= nCXEdge`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L123) **binary_expression** `rect.right - rect.left >= nCXEdge && rect.bottom - rect.top >= nCYEdge`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L123) **if_statement** `if (rect.right - rect.left >= nCXEdge && rect.bottom - rect.top >= nCYEdge)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L124) **binary_expression** `BF_RECT \| BF_ADJUST`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L124) **call_expression** `DrawEdge(hdc, &rect, EDGE_SUNKEN, BF_RECT \| BF_ADJUST)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L126) **binary_expression** `hwndPanel == NULL`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L126) **if_statement** `if (hwndPanel == NULL)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L127) **call_expression** `FillRect(hdc, &rect, g_pResManager->m_hbrAppWorkspace)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L128) **return_statement** `return TRUE;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L130) **return_statement** `return FALSE;`

### CSplitter::DrawSplitter — [L136–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L136-L142)

`void CSplitter::DrawSplitter(HDC hdc) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L138) **binary_expression** `m_hwnd != NULL`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L138) **call_expression** `_ASSERTE(m_hwnd != NULL)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L139) **call_expression** `DrawSplitterBar(hdc)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L140) **call_expression** `DrawPanel(hdc, 0)`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L141) **call_expression** `DrawPanel(hdc, 1)`

### CSplitter::DrawSplitterBar — [L147–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L147-L154)

`void CSplitter::DrawSplitterBar(HDC hdc) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L149) **binary_expression** `m_hwnd != NULL`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L149) **call_expression** `_ASSERTE(m_hwnd != NULL)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L151) **call_expression** `GetSplitterBarRect(rect)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L152) **binary_expression** `g_pResManager != NULL`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L152) **call_expression** `_ASSERTE(g_pResManager != NULL)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L153) **call_expression** `FillRect(hdc, &rect, g_pResManager->m_hbrButtonFaceBrush)`

### CSplitter::SetPanel — [L161–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L161-L178)

`BOOL CSplitter::SetPanel(int iPanel, HWND hwndPanel)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L163) **binary_expression** `m_hwnd != NULL`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L163) **call_expression** `_ASSERTE(m_hwnd != NULL)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L164) **binary_expression** `iPanel < NUM_PANELS`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L164) **binary_expression** `iPanel >= 0`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L164) **binary_expression** `iPanel >= 0 && iPanel < NUM_PANELS`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L164) **if_statement** `if (iPanel >= 0 && iPanel < NUM_PANELS)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L166) **assignment_expression** `m_arrPanels[iPanel] = hwndPanel`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L167) **if_statement** `if (hwndPanel)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L170) **call_expression** `CalcPanelRect(iPanel, rect, true)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L171) **call_expression** `GetParent(hwndPanel)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L171) **init_declarator** `hwndPanelParent = GetParent(hwndPanel)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L172) **call_expression** `MapWindowRect(m_hwnd, hwndPanelParent, &rect)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L173) **binary_expression** `SWP_NOACTIVATE \| SWP_NOOWNERZORDER`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L173) **binary_expression** `SWP_NOACTIVATE \| SWP_NOOWNERZORDER \| SWP_NOZORDER`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L173) **binary_expression** `rect.bottom - rect.top`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L173) **binary_expression** `rect.right - rect.left`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L173) **call_expression** `SetWindowPos(hwndPanel, NULL, rect.left, rect.top, rect.right - rect.left, rect.bottom - rect.top, SWP_NOACTIVATE \| SWP_NOOWNERZORDER \| SWP_NOZORDER)`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L175) **return_statement** `return TRUE;`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L177) **return_statement** `return FALSE;`

### CSplitter::CalcPanelRect — [L186–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L186-L236)

`BOOL CSplitter::CalcPanelRect(int iPanel, RECT& rect, bool bShrinkRect) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L188) **binary_expression** `m_hwnd != NULL`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L188) **call_expression** `_ASSERTE(m_hwnd != NULL)`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L189) **binary_expression** `iPanel < NUM_PANELS`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L189) **binary_expression** `iPanel >= 0`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L189) **binary_expression** `iPanel >= 0 && iPanel < NUM_PANELS`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L189) **if_statement** `if (iPanel >= 0 && iPanel < NUM_PANELS)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L191) **call_expression** `GetClientRect(m_hwnd, &rect)`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L192) **binary_expression** `m_eDirection == SD_VERTICAL`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L192) **if_statement** `if (m_eDirection == SD_VERTICAL)`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L194) **binary_expression** `iPanel == 0`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L194) **if_statement** `if (iPanel == 0)`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L195) **assignment_expression** `rect.bottom = m_nSplitterPos`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L198) **call_expression** `GetSystemMetrics(SM_CYFRAME)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L198) **init_declarator** `nBarSize = GetSystemMetrics(SM_CYFRAME)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L199) **binary_expression** `m_nSplitterPos + nBarSize`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L199) **init_declarator** `nSplitterBarEnd = m_nSplitterPos + nBarSize`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L200) **assignment_expression** `rect.top = rect.bottom > nSplitterBarEnd ? nSplitterBarEnd : rect.bottom`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L200) **binary_expression** `rect.bottom > nSplitterBarEnd`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L200) **conditional_expression** `rect.bottom > nSplitterBarEnd ? nSplitterBarEnd : rect.bottom`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L205) **binary_expression** `iPanel == 0`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L205) **if_statement** `if (iPanel == 0)`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L206) **assignment_expression** `rect.right = m_nSplitterPos`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L209) **call_expression** `GetSystemMetrics(SM_CXFRAME)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L209) **init_declarator** `nBarSize = GetSystemMetrics(SM_CXFRAME)`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L210) **binary_expression** `m_nSplitterPos + nBarSize`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L210) **init_declarator** `nSplitterBarEnd = m_nSplitterPos + nBarSize`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L211) **assignment_expression** `rect.left = rect.right > nSplitterBarEnd ? nSplitterBarEnd : rect.right`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L211) **binary_expression** `rect.right > nSplitterBarEnd`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L211) **conditional_expression** `rect.right > nSplitterBarEnd ? nSplitterBarEnd : rect.right`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L214) **if_statement** `if (bShrinkRect)`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L216) **init_declarator** `hwndPanel = m_arrPanels[iPanel]`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L217) **binary_expression** `(GetWindowLong(hwndPanel, GWL_EXSTYLE) & WS_EX_CLIENTEDGE) == 0`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L217) **binary_expression** `GetWindowLong(hwndPanel, GWL_EXSTYLE) & WS_EX_CLIENTEDGE`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L217) **binary_expression** `hwndPanel == NULL`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L217) **binary_expression** `hwndPanel == NULL \|\| (GetWindowLong(hwndPanel, GWL_EXSTYLE) & WS_EX_CLIENTEDGE) == 0`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L217) **call_expression** `GetWindowLong(hwndPanel, GWL_EXSTYLE)`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L217) **if_statement** `if (hwndPanel == NULL \|\| (GetWindowLong(hwndPanel, GWL_EXSTYLE) & WS_EX_CLIENTEDGE) == 0)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L219) **call_expression** `GetSystemMetrics(SM_CXEDGE)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L219) **init_declarator** `nCXEdge = GetSystemMetrics(SM_CXEDGE)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L220) **call_expression** `GetSystemMetrics(SM_CYEDGE)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L220) **init_declarator** `nCYEdge = GetSystemMetrics(SM_CYEDGE)`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L221) **binary_expression** `nCXEdge * 2`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L221) **binary_expression** `rect.right - rect.left`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L221) **binary_expression** `rect.right - rect.left >= nCXEdge * 2`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L221) **if_statement** `if (rect.right - rect.left >= nCXEdge * 2)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L223) **assignment_expression** `rect.left += nCXEdge`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L224) **assignment_expression** `rect.right -= nCXEdge`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L226) **binary_expression** `nCYEdge * 2`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L226) **binary_expression** `rect.bottom - rect.top`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L226) **binary_expression** `rect.bottom - rect.top >= nCYEdge * 2`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L226) **if_statement** `if (rect.bottom - rect.top >= nCYEdge * 2)`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L228) **assignment_expression** `rect.top += nCYEdge`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L229) **assignment_expression** `rect.bottom -= nCYEdge`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L233) **return_statement** `return TRUE;`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L235) **return_statement** `return FALSE;`

### CSplitter::UpdateLayout — [L238–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L238-L259)

`void CSplitter::UpdateLayout(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L240) **binary_expression** `m_hwnd != NULL`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L240) **call_expression** `_ASSERTE(m_hwnd != NULL)`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L241) **call_expression** `InvalidateRect(m_hwnd, NULL, FALSE)`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L242) **call_expression** `BeginDeferWindowPos(NUM_PANELS)`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L242) **init_declarator** `hdwp = BeginDeferWindowPos(NUM_PANELS)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L243) **if_statement** `if (hdwp)`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L245) **binary_expression** `iPanel < NUM_PANELS`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L245) **for_statement** `for (int iPanel = 0; iPanel < NUM_PANELS; ++iPanel)`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L245) **init_declarator** `iPanel = 0`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L245) **update_expression** `++iPanel`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L247) **init_declarator** `hwndPanel = m_arrPanels[iPanel]`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L248) **if_statement** `if (hwndPanel)`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L251) **call_expression** `CalcPanelRect(iPanel, rect, true)`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L252) **call_expression** `GetParent(hwndPanel)`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L252) **init_declarator** `hwndPanelParent = GetParent(hwndPanel)`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L253) **call_expression** `MapWindowRect(m_hwnd, hwndPanelParent, &rect)`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L254) **binary_expression** `SWP_NOACTIVATE \| SWP_NOOWNERZORDER`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L254) **binary_expression** `SWP_NOACTIVATE \| SWP_NOOWNERZORDER \| SWP_NOZORDER`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L254) **binary_expression** `rect.bottom - rect.top`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L254) **binary_expression** `rect.right - rect.left`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L254) **call_expression** `DeferWindowPos(hdwp, hwndPanel, NULL, rect.left, rect.top, rect.right - rect.left, rect.bottom - rect.top, SWP_NOACTIVATE \| SWP_NOOWNERZORDER \| SWP_NOZORDER)`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L257) **call_expression** `EndDeferWindowPos(hdwp)`

### CSplitter::ResizeSplitter — [L264–290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L264-L290)

`void CSplitter::ResizeSplitter(int nSplitterSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L267) **binary_expression** `m_eDirection == SD_VERTICAL`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L267) **if_statement** `if (m_eDirection == SD_VERTICAL)`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L269) **assignment_expression** `nEdgeType = SM_CYEDGE`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L270) **assignment_expression** `nFrameType = SM_CYFRAME`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L274) **assignment_expression** `nEdgeType = SM_CXEDGE`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L275) **assignment_expression** `nFrameType = SM_CXFRAME`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L277) **call_expression** `GetSystemMetrics(nFrameType)`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L277) **init_declarator** `nBarSize = GetSystemMetrics(nFrameType)`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L278) **binary_expression** `GetSystemMetrics(nEdgeType) * 2`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L278) **call_expression** `GetSystemMetrics(nEdgeType)`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L278) **init_declarator** `nEdgeSize = GetSystemMetrics(nEdgeType) * 2`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L279) **assignment_expression** `nSplitterSize -= nBarSize`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L280) **assignment_expression** `nSplitterSize -= nEdgeSize`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L281) **binary_expression** `nSplitterSize < 0`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L281) **if_statement** `if (nSplitterSize < 0)`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L282) **assignment_expression** `nSplitterSize = 0`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L283) **if_statement** `if (m_bProportionalMode)`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L284) **assignment_expression** `m_nSplitterPos = m_nSplitterSize > 0 ? MulDiv(m_nIdealPos, nSplitterSize, m_nSplitterSize) : nSplitterSize / 2`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L284) **binary_expression** `m_nSplitterSize > 0`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L284) **binary_expression** `nSplitterSize / 2`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L284) **call_expression** `MulDiv(m_nIdealPos, nSplitterSize, m_nSplitterSize)`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L284) **conditional_expression** `m_nSplitterSize > 0 ? MulDiv(m_nIdealPos, nSplitterSize, m_nSplitterSize) : nSplitterSize / 2`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L285) **binary_expression** `m_nSplitterPos < nEdgeSize`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L285) **if_statement** `if (m_nSplitterPos < nEdgeSize)`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L286) **assignment_expression** `m_nSplitterPos = nEdgeSize`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L287) **binary_expression** `m_nSplitterPos > nSplitterSize`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L287) **if_statement** `if (m_nSplitterPos > nSplitterSize)`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L288) **assignment_expression** `m_nSplitterPos = nSplitterSize`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L289) **call_expression** `UpdateLayout()`

### CSplitter::SetSplitterPos — [L295–310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L295-L310)

`void CSplitter::SetSplitterPos(int nSplitterPos)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L297) **binary_expression** `m_hwnd != NULL`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L297) **call_expression** `_ASSERTE(m_hwnd != NULL)`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L298) **binary_expression** `GetSystemMetrics(m_eDirection == SD_VERTICAL ? SM_CYEDGE : SM_CXEDGE) * 2`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L298) **binary_expression** `m_eDirection == SD_VERTICAL`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L298) **call_expression** `GetSystemMetrics(m_eDirection == SD_VERTICAL ? SM_CYEDGE : SM_CXEDGE)`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L298) **conditional_expression** `m_eDirection == SD_VERTICAL ? SM_CYEDGE : SM_CXEDGE`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L298) **init_declarator** `nEdgeSize = GetSystemMetrics(m_eDirection == SD_VERTICAL ? SM_CYEDGE : SM_CXEDGE) * 2`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L299) **call_expression** `CalcSplitterSize()`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L299) **init_declarator** `nSplitterSize = CalcSplitterSize()`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L300) **binary_expression** `nSplitterPos < nEdgeSize`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L300) **if_statement** `if (nSplitterPos < nEdgeSize)`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L301) **assignment_expression** `nSplitterPos = nEdgeSize`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L302) **binary_expression** `nSplitterPos > nSplitterSize`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L302) **if_statement** `if (nSplitterPos > nSplitterSize)`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L303) **assignment_expression** `nSplitterPos = nSplitterSize`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L304) **binary_expression** `m_nSplitterPos != nSplitterPos`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L304) **if_statement** `if (m_nSplitterPos != nSplitterPos)`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L306) **assignment_expression** `m_nSplitterSize = nSplitterSize`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L307) **assignment_expression** `m_nIdealPos = m_nSplitterPos = nSplitterPos`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L307) **assignment_expression** `m_nSplitterPos = nSplitterPos`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L308) **call_expression** `UpdateLayout()`

### CSplitter::SplitterWndProc — [L318–405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L318-L405)

`LRESULT CALLBACK CSplitter::SplitterWndProc(HWND hwnd, UINT uMsg, WPARAM wParam, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L327) **call_expression** `GetWindowLongPtr(hwnd, GWLP_USERDATA)`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L327) **cast_expression** `(CSplitter*)GetWindowLongPtr(hwnd, GWLP_USERDATA)`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L327) **init_declarator** `* _this = (CSplitter*)GetWindowLongPtr(hwnd, GWLP_USERDATA)`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L328) **binary_expression** `_this != NULL`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L328) **call_expression** `_ASSERTE(_this != NULL)`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L329) **switch_statement** `switch(uMsg)`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L331) **case_statement** `case WM_NCHITTEST`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L332) **binary_expression** `GetCapture() == hwnd`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L332) **call_expression** `GetCapture()`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L332) **if_statement** `if (GetCapture() == hwnd)`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L333) **return_statement** `return HTCLIENT;`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L334) **assignment_expression** `point.x = GET_X_LPARAM(lParam)`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L334) **call_expression** `GET_X_LPARAM(lParam)`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L335) **assignment_expression** `point.y = GET_Y_LPARAM(lParam)`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L335) **call_expression** `GET_Y_LPARAM(lParam)`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L336) **call_expression** `ScreenToClient(hwnd, &point)`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L337) **call_expression** `_this->HitTest(point)`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L337) **conditional_expression** `_this->HitTest(point) ? HTCLIENT : HTTRANSPARENT`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L337) **return_statement** `return (_this->HitTest(point) ? HTCLIENT : HTTRANSPARENT);`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L338) **case_statement** `case WM_SETCURSOR`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L339) **binary_expression** `g_pResManager != NULL`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L339) **call_expression** `_ASSERTE(g_pResManager != NULL)`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L340) **assignment_expression** `dwResult = GetMessagePos()`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L340) **call_expression** `GetMessagePos()`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L341) **assignment_expression** `point.x = GET_X_LPARAM(dwResult)`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L341) **call_expression** `GET_X_LPARAM(dwResult)`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L342) **assignment_expression** `point.y = GET_Y_LPARAM(dwResult)`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L342) **call_expression** `GET_Y_LPARAM(dwResult)`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L343) **call_expression** `ScreenToClient(hwnd, &point)`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L344) **call_expression** `_this->HitTest(point)`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L344) **if_statement** `if (_this->HitTest(point))`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L345) **assignment_expression** `hCursor = _this->m_eDirection == SD_VERTICAL ? g_pResManager->m_hUpDownCursor : g_pResManager->m_hLeftRightCursor`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L345) **binary_expression** `_this->m_eDirection == SD_VERTICAL`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L345) **conditional_expression** `_this->m_eDirection == SD_VERTICAL ? g_pResManager->m_hUpDownCursor : g_pResManager->m_hLeftRightCursor`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L347) **assignment_expression** `hCursor = g_pResManager->m_hArrowCursor`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L348) **if_statement** `if (hCursor)`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L350) **call_expression** `SetCursor(hCursor)`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L351) **return_statement** `return TRUE;`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L353) **return_statement** `return FALSE;`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L354) **case_statement** `case WM_LBUTTONDOWN`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L355) **binary_expression** `GetCapture() != hwnd`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L355) **call_expression** `GetCapture()`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L355) **if_statement** `if (GetCapture() != hwnd)`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L357) **assignment_expression** `x = GET_X_LPARAM(lParam)`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L357) **call_expression** `GET_X_LPARAM(lParam)`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L358) **assignment_expression** `y = GET_Y_LPARAM(lParam)`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L358) **call_expression** `GET_Y_LPARAM(lParam)`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L359) **call_expression** `_this->HitTest(x, y)`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L359) **if_statement** `if (_this->HitTest(x, y))`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L360) **call_expression** `SetCapture(hwnd)`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L362) **return_statement** `return 0;`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L363) **case_statement** `case WM_MOUSEMOVE`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L364) **binary_expression** `GetCapture() == hwnd`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L364) **call_expression** `GetCapture()`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L364) **if_statement** `if (GetCapture() == hwnd)`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L366) **assignment_expression** `nSplitterPos = _this->m_eDirection == SD_VERTICAL ? GET_Y_LPARAM(lParam) : GET_X_LPARAM(lParam)`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L366) **binary_expression** `_this->m_eDirection == SD_VERTICAL`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L366) **call_expression** `GET_X_LPARAM(lParam)`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L366) **call_expression** `GET_Y_LPARAM(lParam)`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L366) **conditional_expression** `_this->m_eDirection == SD_VERTICAL ? GET_Y_LPARAM(lParam) : GET_X_LPARAM(lParam)`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L367) **call_expression** `_this->SetSplitterPos(nSplitterPos)`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L369) **return_statement** `return 0;`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L370) **case_statement** `case WM_LBUTTONUP`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L371) **binary_expression** `GetCapture() == hwnd`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L371) **call_expression** `GetCapture()`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L371) **if_statement** `if (GetCapture() == hwnd)`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L372) **call_expression** `ReleaseCapture()`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L373) **return_statement** `return 0;`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L374) **case_statement** `case WM_CAPTURECHANGED`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L375) **return_statement** `return 0;`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L376) **case_statement** `case WM_ERASEBKGND`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L377) **return_statement** `return TRUE;`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L378) **case_statement** `case WM_SIZE`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L379) **assignment_expression** `nSplitterSize = _this->m_eDirection == SD_VERTICAL ? GET_Y_LPARAM(lParam) : GET_X_LPARAM(lParam)`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L379) **binary_expression** `_this->m_eDirection == SD_VERTICAL`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L379) **call_expression** `GET_X_LPARAM(lParam)`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L379) **call_expression** `GET_Y_LPARAM(lParam)`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L379) **conditional_expression** `_this->m_eDirection == SD_VERTICAL ? GET_Y_LPARAM(lParam) : GET_X_LPARAM(lParam)`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L380) **call_expression** `_this->ResizeSplitter(nSplitterSize)`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L381) **return_statement** `return 0;`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L382) **case_statement** `case WM_PAINT`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L383) **assignment_expression** `hdc = (HDC)wParam`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L383) **cast_expression** `(HDC)wParam`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L384) **if_statement** `if (! hdc)`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L384) **unary_expression** `! hdc`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L386) **assignment_expression** `hdc = BeginPaint(hwnd, &ps)`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L386) **call_expression** `BeginPaint(hwnd, &ps)`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L387) **if_statement** `if (hdc)`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L389) **call_expression** `_this->DrawSplitter(hdc)`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L390) **call_expression** `EndPaint(hwnd, &ps)`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L394) **call_expression** `_this->DrawSplitter(hdc)`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L395) **return_statement** `return 0;`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L396) **case_statement** `case WM_PRINTCLIENT`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L397) **assignment_expression** `hdc = (HDC)wParam`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L397) **cast_expression** `(HDC)wParam`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L398) **call_expression** `_this->DrawSplitter(hdc)`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L399) **return_statement** `return 0;`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L400) **case_statement** `case WM_GETDLGCODE`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L401) **return_statement** `return DLGC_STATIC;`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L402) **case_statement** `default`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L403) **call_expression** `DefWindowProc(hwnd, uMsg, wParam, lParam)`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L403) **return_statement** `return DefWindowProc(hwnd, uMsg, wParam, lParam);`

### CSplitter::Attach — [L410–419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L410-L419)

`void CSplitter::Attach(HWND hwnd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L412) **binary_expression** `hwnd != NULL`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L412) **call_expression** `_ASSERTE(hwnd != NULL)`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L413) **binary_expression** `m_hwnd == NULL`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L413) **call_expression** `_ASSERTE(m_hwnd == NULL)`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L414) **assignment_expression** `m_hwnd = hwnd`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L415) **call_expression** `SetWindowLongPtr(hwnd, GWLP_USERDATA, (LONG_PTR)this)`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L415) **cast_expression** `(LONG_PTR)this`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L416) **assignment_expression** `m_pfnOldSplitterWndProc = SubclassWindow(hwnd, SplitterWndProc)`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L416) **call_expression** `SubclassWindow(hwnd, SplitterWndProc)`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L417) **call_expression** `ResetSplitterPos()`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L418) **call_expression** `InvalidateRect(hwnd, NULL, TRUE)`

### CSplitter::Detach — [L421–433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L421-L433)

`void CSplitter::Detach(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L423) **if_statement** `if (m_pfnOldSplitterWndProc)`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L425) **call_expression** `SubclassWindow(m_hwnd, m_pfnOldSplitterWndProc)`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L426) **call_expression** `SetWindowLongPtr(m_hwnd, GWLP_USERDATA, NULL)`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L427) **call_expression** `ClearSplitterPos()`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L428) **call_expression** `ClearPanels()`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L429) **call_expression** `InvalidateRect(m_hwnd, NULL, TRUE)`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L430) **assignment_expression** `m_pfnOldSplitterWndProc = NULL`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L431) **assignment_expression** `m_hwnd = NULL`

### CSplitter::ClearSplitterPos — [L435–438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L435-L438)

`void CSplitter::ClearSplitterPos(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L437) **assignment_expression** `m_nIdealPos = m_nSplitterPos = m_nSplitterSize = 0`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L437) **assignment_expression** `m_nSplitterPos = m_nSplitterSize = 0`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L437) **assignment_expression** `m_nSplitterSize = 0`

### CSplitter::ClearPanels — [L440–444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L440-L444)

`void CSplitter::ClearPanels(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L442) **assignment_expression** `m_arrPanels[0] = NULL`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L443) **assignment_expression** `m_arrPanels[1] = NULL`

### CSplitter::CalcSplitterSize — [L449–474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L449-L474)

`int CSplitter::CalcSplitterSize(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L451) **binary_expression** `m_hwnd != NULL`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L451) **call_expression** `_ASSERTE(m_hwnd != NULL)`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L453) **call_expression** `GetClientRect(m_hwnd, &rect)`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L455) **binary_expression** `m_eDirection == SD_VERTICAL`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L455) **if_statement** `if (m_eDirection == SD_VERTICAL)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L457) **assignment_expression** `nSplitterSize = rect.bottom`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L458) **assignment_expression** `nEdgeType = SM_CYEDGE`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L459) **assignment_expression** `nFrameType = SM_CYFRAME`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L463) **assignment_expression** `nSplitterSize = rect.right`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L464) **assignment_expression** `nEdgeType = SM_CXEDGE`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L465) **assignment_expression** `nFrameType = SM_CXFRAME`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L467) **binary_expression** `GetSystemMetrics(nEdgeType) * 2`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L467) **call_expression** `GetSystemMetrics(nEdgeType)`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L467) **init_declarator** `nEdgeSize = GetSystemMetrics(nEdgeType) * 2`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L468) **call_expression** `GetSystemMetrics(nFrameType)`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L468) **init_declarator** `nBarSize = GetSystemMetrics(nFrameType)`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L469) **assignment_expression** `nSplitterSize -= nBarSize`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L470) **assignment_expression** `nSplitterSize -= nEdgeSize`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L471) **binary_expression** `nSplitterSize < 0`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L471) **if_statement** `if (nSplitterSize < 0)`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L472) **assignment_expression** `nSplitterSize = 0`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L473) **return_statement** `return nSplitterSize;`

## Call-name cross-reference candidates
- [`BeginDeferWindowPos`](../../symbols/02.md#sym-02e5a801b25a3e6cd4725bf189cac29ee2ddeab4): [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L242)
- [`BeginPaint`](../../symbols/4f.md#sym-4f791d00ad7e9e397f3ea0a9a014f2b780b3eb06): [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L386)
- [`CalcPanelRect`](../../symbols/6b.md#sym-6b2b6f8f23a94c8a91f7aca3fca5a1029753282f): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L117), [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L170), [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L251)
- [`CalcSplitterSize`](../../symbols/0d.md#sym-0df7338559048efd1ae8b64205e28367bb264f51): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L52), [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L299)
- [`ClearPanels`](../../symbols/38.md#sym-38d0a3ada0c70ea79feb8f4b7bb80155759bc53c): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L30), [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L428)
- [`ClearSplitterPos`](../../symbols/8a.md#sym-8a7c92d57365b4920b4195b60628752f9a078db1): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L46), [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L427)
- [`DefWindowProc`](../../symbols/cc.md#sym-ccb6ab31064893bd4ee070155bf2d29ddab2c0e5): [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L403)
- [`DeferWindowPos`](../../symbols/06.md#sym-06c908e9f8f78ba543e17d4c1db3244becde4799): [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L254)
- [`DrawEdge`](../../symbols/b3.md#sym-b3833cb9ddb7be404faf9ba7d7ccf58671aca073): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L124)
- [`DrawPanel`](../../symbols/a8.md#sym-a833564ccb0f42fd366ad67d1db3cf76fe9e88bd): [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L140), [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L141)
- [`DrawSplitter`](../../symbols/c3.md#sym-c3279f694efa6edf8870ea82c320d9d767e2adea): [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L389), [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L394), [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L398)
- [`DrawSplitterBar`](../../symbols/18.md#sym-182d729af1c629f7f361bba2ce597b5c82a1e94a): [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L139)
- [`EndDeferWindowPos`](../../symbols/8d.md#sym-8ddd6264adbedf72032f9befcec5da53f40b150a): [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L257)
- [`EndPaint`](../../symbols/50.md#sym-50ddae5da05e39a228df4e581d7f40d61214edd7): [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L390)
- [`FillRect`](../../symbols/3e.md#sym-3e6845a88325da068c43c84b9f0ee34991c25134): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L127), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L153)
- [`GET_X_LPARAM`](../../symbols/8f.md#sym-8f667baca088345a7415709d354362d145d78797): [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L334), [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L341), [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L357), [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L366), [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L379)
- [`GET_Y_LPARAM`](../../symbols/60.md#sym-6053bd0ebac076ec14d933331d1d4f75f31c059d): [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L335), [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L342), [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L358), [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L366), [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L379)
- [`GetCapture`](../../symbols/53.md#sym-53542a59a3b31a32ba97ea822bb2c861da6f3b09): [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L332), [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L355), [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L364), [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L371)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L63), [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L191), [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L453)
- [`GetMessagePos`](../../symbols/58.md#sym-58dedf5bcbeb5cdf397a385c57fb1495c78d7d60): [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L340)
- [`GetParent`](../../symbols/7f.md#sym-7f3ad117787a4da60ab94bbb28a9a48439a095cf): [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L171), [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L252)
- [`GetSplitterBarRect`](../../symbols/9c.md#sym-9c7eedd1ef3d75b057991095023b57bc114e8b24): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L88), [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L151)
- [`GetSystemMetrics`](../../symbols/65.md#sym-65bc621d9277c6960c961a2cf0670eb4aa0592c6): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L64), [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L121), [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L122), [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L198), [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L209), [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L219), [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L220), [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L277), [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L278), [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L298), [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L467), [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L468)
- [`GetWindowLong`](../../symbols/5a.md#sym-5ada07b40b90c794e7ab5638a6859d763762fb66): [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L119), [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L217)
- [`GetWindowLongPtr`](../../symbols/3c.md#sym-3cd662b3e4d65d004c1b3376dfd35c69c298d967): [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L327)
- [`HitTest`](../../symbols/05.md#sym-05b3b8af3c7b0dc8e5023ef55fd8d6d7e1ea2ea8): [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L102), [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L337), [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L344), [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L359)
- [`InvalidateRect`](../../symbols/00.md#sym-008d7ffdaae610b8a5008f8d13c2529038ea85b9): [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L241), [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L418), [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L429)
- [`MapWindowRect`](../../symbols/4b.md#sym-4b276a066b4a3a4d7d5a4dcc4546e478dcd7cd0b): [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L172), [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L253)
- [`MulDiv`](../../symbols/44.md#sym-449caa17e7f0c2db3b64fc25e34ea000c963072d): [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L284)
- [`PtInRect`](../../symbols/0a.md#sym-0a3d0b05f4d49362f35798fa81f05e6139748f4a): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L89)
- [`ReleaseCapture`](../../symbols/d0.md#sym-d07f04818289ad3cfb38f9d5a93f3d16c6beb05f): [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L372)
- [`ResetSplitterPos`](../../symbols/e1.md#sym-e1656f37ace07b27a28cc90effc6bf723924ad1e): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L44), [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L417)
- [`ResizeSplitter`](../../symbols/e2.md#sym-e28fb6934c7e6a510e380f39e42f52c8af26b2c5): [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L380)
- [`ScreenToClient`](../../symbols/c8.md#sym-c877fea9c93bd11e62daf11f622f5b3c3e93b7a6): [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L336), [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L343)
- [`SetCapture`](../../symbols/8e.md#sym-8e8543b6d80698cbd372b19493a1b8b0cd939154): [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L360)
- [`SetCursor`](../../symbols/f2.md#sym-f25decfd013a6d0b3dba29a72244c591fe21b7f5): [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L350)
- [`SetDirection`](../../symbols/fb.md#sym-fb194d8f58cdb30948e443302e765017b3353801): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L33)
- [`SetSplitterPos`](../../symbols/e6.md#sym-e629571e38aa1fd0dd0c1d4e5e0e985e3cc15e55): [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L367)
- [`SetWindowLongPtr`](../../symbols/5f.md#sym-5f5b0d6f4765cb539d1bdc20440c8945d9e797f3): [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L415), [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L426)
- [`SetWindowPos`](../../symbols/6a.md#sym-6a363a78b76687678ba719627a0c707cb56d28ac): [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L173)
- [`SubclassWindow`](../../symbols/9a.md#sym-9a3e1d1131c510565b0f69c3be4963bde59959ba): [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L416), [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L425)
- [`UpdateLayout`](../../symbols/31.md#sym-310a4e53fd5159d7cc4140f342c318e12c1c94a9): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L54), [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L289), [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L308)
- [`_ASSERTE`](../../symbols/6a.md#sym-6ad00fc48b4947efa21f10cca3c49c9fdb7623ec): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L51), [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L62), [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L86), [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L112), [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L113), [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L138), [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L149), [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L152), [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L163), [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L188), [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L240), [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L297), [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L328), [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L339), [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L412), [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L413), [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L451)

## Lexical fallback (review macro or parser coverage)
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L45) `else`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L72) `else`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L196) `else`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L203) `else`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L207) `else`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L272) `else`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L346) `else`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L393) `else`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L461) `else`

## Parser issue locations
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp#L318) ERROR
