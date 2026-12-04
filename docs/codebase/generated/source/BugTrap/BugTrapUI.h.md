# RanSource/BugTrap/BugTrapUI.h

Source: [RanSource/BugTrap/BugTrapUI.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h)

- Encoding: `utf-8-sig`; lines: 205
- Parsed function definitions: 11; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L16) `HyperLink.h` — relative-exact: [RanSource/BugTrap/HyperLink.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L18) `TransferProgressDlg.h` — relative-exact: [RanSource/BugTrap/TransferProgressDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.h)

## Types, fields, declarations, enumerators and macros
- [L21–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L21-L100) **class_specifier** `CTransferThreadParams`
- [L25–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L25-L45) **enum_specifier** `INTERNET_CONTEXT`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L28) **enumerator** `IC_ERROR = -1`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L30) **enumerator** `IC_UNDEFINED = 0`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L32) **enumerator** `IC_INTERNETCONNECT = +1`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L34) **enumerator** `IC_OPENREQUEST = +2`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L36) **enumerator** `IC_SENDREQUEST = +3`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L38) **enumerator** `IC_WRITEFILE = +4`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L40) **enumerator** `IC_ENDREQUEST = +5`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L42) **enumerator** `IC_RECEIVINGRESPONSE = +6`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L44) **enumerator** `IC_CLOSEHANDLE = +7`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L49) **declaration** `CTransferThreadParams(HWND hwndSink = NULL);`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L51) **declaration** `~CTransferThreadParams(void);`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L53) **field_declaration** `HWND GetSinkWnd(void) const;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L55) **field_declaration** `void SetSinkWnd(HWND hwndSink);`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L57) **field_declaration** `INTERNET_CONTEXT GetContext(void) const;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L59) **field_declaration** `void SetContext(INTERNET_CONTEXT eContext);`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L61) **field_declaration** `DWORD GetCallbackResult(void) const;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L63) **field_declaration** `void SetCallbackResult(DWORD dwCallbackResult);`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L65) **field_declaration** `HANDLE GetCancellationEvent(void) const;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L67) **field_declaration** `HANDLE GetCompletionEvent(void) const;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L69) **field_declaration** `void SetErrorCode(DWORD dwErrorCode);`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L71) **field_declaration** `void SetErrorCode(DWORD dwErrorCode, PTSTR pszMessageBuffer);`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L73) **field_declaration** `DWORD GetErrorCode(void) const;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L75) **field_declaration** `PCTSTR GetErrorMessage(void) const;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L77) **field_declaration** `void PostCompletionMessage(void);`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L81) **declaration** `CTransferThreadParams(const CTransferThreadParams& rParams);`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L83) **field_declaration** `CTransferThreadParams& operator=(const CTransferThreadParams& rParams);`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L86) **field_declaration** `HANDLE m_hCancellationEvent;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L88) **field_declaration** `HANDLE m_hCompletionEvent;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L90) **field_declaration** `HWND m_hwndSink;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L92) **field_declaration** `PTSTR m_pszMessageBuffer;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L94) **field_declaration** `DWORD m_dwErrorCode;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L96) **field_declaration** `INTERNET_CONTEXT m_eContext;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L98) **field_declaration** `DWORD m_dwCallbackResult;`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L188) **declaration** `HANDLE StartTransferThread(CTransferThreadParams* pTransferThreadParams);`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L189) **declaration** `DWORD CloseTransferThread(HANDLE hTransferThread);`
- [L191–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L191-L192) **preproc_def** `#define IDM_ABOUTBOX 0x0010`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L193) **declaration** `void GetDefaultMailSubject(PTSTR pszSubject, DWORD dwSubjectSize);`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L194) **declaration** `void GetDefaultMailURL(PTSTR pszURLString, DWORD dwURLSize);`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L195) **declaration** `BOOL SendEMail(HWND hwndParent, PCTSTR pszSubject, PCTSTR pszMessage);`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L196) **declaration** `BOOL MailTempReportEx(HWND hwndParent);`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L197) **declaration** `BOOL SendTempReport(HWND hwndParent);`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L198) **declaration** `BOOL SubmitTempReport(HWND hwndParent);`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L199) **declaration** `BOOL SendReport(void);`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L200) **declaration** `BOOL MailReport(void);`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L201) **declaration** `BOOL SaveReport(PCTSTR pszFileName);`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L202) **declaration** `void InitIntro(HWND hwnd, CHyperLink& hlURL);`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L203) **declaration** `void InitAbout(HWND hwnd);`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L204) **declaration** `void StartHandlerThread(void);`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L205) **declaration** `LONG InternalFilter(PEXCEPTION_POINTERS pExceptionPointers);`

## Conditional compilation and directives
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L191) `#define IDM_ABOUTBOX 0x0010`

## Function list
- [L105–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L105-L108) `inline CTransferThreadParams::INTERNET_CONTEXT CTransferThreadParams::GetContext(void) const` → [`GetContext`](../../symbols/93.md#sym-93753b1443640cd199a789334cca6b9292089a27)
- [L113–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L113-L116) `inline void CTransferThreadParams::SetContext(CTransferThreadParams::INTERNET_CONTEXT eContext)` → [`SetContext`](../../symbols/ab.md#sym-abe4476ce7ad76689f415c236017877d125c2277)
- [L121–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L121-L124) `inline DWORD CTransferThreadParams::GetCallbackResult(void) const` → [`GetCallbackResult`](../../symbols/e3.md#sym-e3589ed1b388daa786037567ac8b5d14b8af7906)
- [L129–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L129-L132) `inline void CTransferThreadParams::SetCallbackResult(DWORD dwCallbackResult)` → [`SetCallbackResult`](../../symbols/06.md#sym-0654fe70abdd0b79d69c22116599541d1db17dd9)
- [L137–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L137-L140) `inline HWND CTransferThreadParams::GetSinkWnd(void) const` → [`GetSinkWnd`](../../symbols/02.md#sym-02d5dd3561c5850fd96d66583fae96a82c4dd794)
- [L145–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L145-L148) `inline void CTransferThreadParams::SetSinkWnd(HWND hwndSink)` → [`SetSinkWnd`](../../symbols/c4.md#sym-c49a618bb369dc54e2326e56afef55ddee9f236a)
- [L153–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L153-L156) `inline HANDLE CTransferThreadParams::GetCancellationEvent(void) const` → [`GetCancellationEvent`](../../symbols/55.md#sym-5549714beb37873e22ffd8f219251fa7b117ef33)
- [L161–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L161-L164) `inline HANDLE CTransferThreadParams::GetCompletionEvent(void) const` → [`GetCompletionEvent`](../../symbols/44.md#sym-4455d15468ae98a5abc50b6b70ac6f5b2ec726b6)
- [L169–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L169-L172) `inline DWORD CTransferThreadParams::GetErrorCode(void) const` → [`GetErrorCode`](../../symbols/b9.md#sym-b9d1a747b8ca0559534892984f58b56850f261fc)
- [L177–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L177-L180) `inline PCTSTR CTransferThreadParams::GetErrorMessage(void) const` → [`GetErrorMessage`](../../symbols/63.md#sym-6310da54b9435d8290eb4434f495bcdf7f30bcd7)
- [L182–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L182-L186) `inline void CTransferThreadParams::PostCompletionMessage(void)` → [`PostCompletionMessage`](../../symbols/93.md#sym-9350b90e59e55d3ff7e6726cbfe86a529f92118f)

### CTransferThreadParams::GetContext — [L105–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L105-L108)

`inline CTransferThreadParams::INTERNET_CONTEXT CTransferThreadParams::GetContext(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L107) **return_statement** `return m_eContext;`

### CTransferThreadParams::SetContext — [L113–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L113-L116)

`inline void CTransferThreadParams::SetContext(CTransferThreadParams::INTERNET_CONTEXT eContext)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L115) **assignment_expression** `m_eContext = eContext`

### CTransferThreadParams::GetCallbackResult — [L121–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L121-L124)

`inline DWORD CTransferThreadParams::GetCallbackResult(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L123) **return_statement** `return m_dwCallbackResult;`

### CTransferThreadParams::SetCallbackResult — [L129–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L129-L132)

`inline void CTransferThreadParams::SetCallbackResult(DWORD dwCallbackResult)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L131) **assignment_expression** `m_dwCallbackResult = dwCallbackResult`

### CTransferThreadParams::GetSinkWnd — [L137–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L137-L140)

`inline HWND CTransferThreadParams::GetSinkWnd(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L139) **return_statement** `return m_hwndSink;`

### CTransferThreadParams::SetSinkWnd — [L145–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L145-L148)

`inline void CTransferThreadParams::SetSinkWnd(HWND hwndSink)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L147) **assignment_expression** `m_hwndSink = hwndSink`

### CTransferThreadParams::GetCancellationEvent — [L153–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L153-L156)

`inline HANDLE CTransferThreadParams::GetCancellationEvent(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L155) **return_statement** `return m_hCancellationEvent;`

### CTransferThreadParams::GetCompletionEvent — [L161–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L161-L164)

`inline HANDLE CTransferThreadParams::GetCompletionEvent(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L163) **return_statement** `return m_hCompletionEvent;`

### CTransferThreadParams::GetErrorCode — [L169–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L169-L172)

`inline DWORD CTransferThreadParams::GetErrorCode(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L171) **return_statement** `return m_dwErrorCode;`

### CTransferThreadParams::GetErrorMessage — [L177–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L177-L180)

`inline PCTSTR CTransferThreadParams::GetErrorMessage(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L179) **return_statement** `return m_pszMessageBuffer;`

### CTransferThreadParams::PostCompletionMessage — [L182–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L182-L186)

`inline void CTransferThreadParams::PostCompletionMessage(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L184) **if_statement** `if (m_hwndSink)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L185) **call_expression** `PostMessage(m_hwndSink, UM_TRANSFERCOMPLETE, m_dwErrorCode, 0)`

## Call-name cross-reference candidates
- [`PostMessage`](../../symbols/97.md#sym-97a5da78c32cce53487e67066f0527558231a139): [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L185)

## Lexical fallback (review macro or parser coverage)
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L28) `IC_ERROR = -1,`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L30) `IC_UNDEFINED = 0,`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L32) `IC_INTERNETCONNECT = +1,`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L34) `IC_OPENREQUEST = +2,`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L36) `IC_SENDREQUEST = +3,`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L38) `IC_WRITEFILE = +4,`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L40) `IC_ENDREQUEST = +5,`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L42) `IC_RECEIVINGRESPONSE = +6,`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L44) `IC_CLOSEHANDLE = +7`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L49) `CTransferThreadParams(HWND hwndSink = NULL);`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h#L188) `HANDLE StartTransferThread(CTransferThreadParams* pTransferThreadParams);`
