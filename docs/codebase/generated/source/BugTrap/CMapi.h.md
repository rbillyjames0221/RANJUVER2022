# RanSource/BugTrap/CMapi.h

Source: [RanSource/BugTrap/CMapi.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h)

- Encoding: `utf-8-sig`; lines: 293
- Parsed function definitions: 19; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L18) `Array.h` — relative-exact: [RanSource/BugTrap/Array.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L20) `StrHolder.h` — relative-exact: [RanSource/BugTrap/StrHolder.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h)

## Types, fields, declarations, enumerators and macros
- [L23–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L23-L76) **class_specifier** `CMapiMessage`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L27) **field_declaration** `const CStrHolder& GetSubject(void) const;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L29) **field_declaration** `void SetSubject(PCTSTR pszSubject);`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L31) **field_declaration** `const CStrHolder& GetBody(void) const;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L33) **field_declaration** `void SetBody(PCTSTR pszBody);`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L35) **field_declaration** `const CStrHolder& GetFrom(void) const;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L37) **field_declaration** `void SetFrom(PCTSTR pszFrom);`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L39) **field_declaration** `CArray<CStrHolder>& GetTo(void);`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L41) **field_declaration** `const CArray<CStrHolder>& GetTo(void) const;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L43) **field_declaration** `CArray<CStrHolder>& GetCC(void);`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L45) **field_declaration** `const CArray<CStrHolder>& GetCC(void) const;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L47) **field_declaration** `CArray<CStrHolder>& GetBCC(void);`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L49) **field_declaration** `const CArray<CStrHolder>& GetBCC(void) const;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L51) **field_declaration** `CArray<CStrHolder>& GetAttachments(void);`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L53) **field_declaration** `const CArray<CStrHolder>& GetAttachments(void) const;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L55) **field_declaration** `CArray<CStrHolder>& GetAttachmentTitles(void);`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L57) **field_declaration** `const CArray<CStrHolder>& GetAttachmentTitles(void) const;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L61) **field_declaration** `CStrHolder m_pszSubject;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L63) **field_declaration** `CStrHolder m_pszBody;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L65) **field_declaration** `CStrHolder m_pszFrom;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L67) **field_declaration** `CArray<CStrHolder> m_arrTo;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L69) **field_declaration** `CArray<CStrHolder> m_arrCC;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L71) **field_declaration** `CArray<CStrHolder> m_arrBCC;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L73) **field_declaration** `CArray<CStrHolder> m_arrAttachments;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L75) **field_declaration** `CArray<CStrHolder> m_arrAttachmentTitles;`
- [L79–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L79-L141) **class_specifier** `CMapiSession`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L83) **declaration** `CMapiSession(void);`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L85) **declaration** `~CMapiSession(void);`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L88) **field_declaration** `BOOL Logon(void);`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L90) **field_declaration** `BOOL Logon(PCTSTR pszProfileName, PCTSTR pszPassword = NULL, BOOL bNewSession = FALSE);`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L92) **field_declaration** `BOOL Logon(HWND hwndParent, BOOL bNewSession = FALSE);`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L94) **field_declaration** `BOOL Logoff(void);`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L96) **field_declaration** `BOOL LoggedOn(void) const;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L99) **field_declaration** `BOOL Send(const CMapiMessage& rMessage, BOOL bShowMessageEditor, HWND hwndParent = NULL, BOOL bNewSession = FALSE);`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L101) **field_declaration** `BOOL MapiInstalled(void) const;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L104) **field_declaration** `ULONG GetLastError(void) const;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L108) **declaration** `CMapiSession(const CMapiSession& rMapiSession);`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L110) **field_declaration** `CMapiSession& operator=(const CMapiSession& rMapiSession);`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L113) **field_declaration** `void Initialise(void);`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L115) **field_declaration** `void Deinitialise(void);`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L117) **field_declaration** `BOOL Resolve(const CStrHolder& strName, lpMapiRecipDesc& lpRecip);`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L119) **field_declaration** `BOOL FreeBuffer(PVOID pBuffer);`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L121) **field_declaration** `void InitRecipient(ULONG ulRecipClass, MapiRecipDesc& rRecipDesc, const CStrHolder& strName);`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L123) **field_declaration** `void InitRecipients(ULONG ulRecipClass, lpMapiRecipDesc lpRecips, size_t& nRecipIndex, const CArray<CStrHolder>& arrRecipients);`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L126) **field_declaration** `LHANDLE m_hSession;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L128) **field_declaration** `ULONG m_ulLastError;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L130) **field_declaration** `HINSTANCE m_hMapi;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L132) **field_declaration** `LPMAPILOGON m_pfnMAPILogon;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L134) **field_declaration** `LPMAPILOGOFF m_pfnMAPILogoff;`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L136) **field_declaration** `LPMAPISENDMAIL m_pfnMAPISendMail;`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L138) **field_declaration** `LPMAPIRESOLVENAME m_pfnMAPIResolveName;`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L140) **field_declaration** `LPMAPIFREEBUFFER m_pfnMAPIFreeBuffer;`

## Function list
- [L146–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L146-L149) `inline const CStrHolder& CMapiMessage::GetSubject(void) const` → [`GetSubject`](../../symbols/cc.md#sym-cce22397333e94a6b18a49a7415b1dbb8a7c3d22)
- [L154–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L154-L157) `inline void CMapiMessage::SetSubject(PCTSTR pszSubject)` → [`SetSubject`](../../symbols/14.md#sym-144827656b8033e92de59f2adcff12ecd529de42)
- [L162–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L162-L165) `inline const CStrHolder& CMapiMessage::GetBody(void) const` → [`GetBody`](../../symbols/8d.md#sym-8d874a942a4034f6e232fcbd35340a5185f4bc32)
- [L170–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L170-L173) `inline void CMapiMessage::SetBody(PCTSTR pszBody)` → [`SetBody`](../../symbols/2b.md#sym-2b826dc1df50391fa530c0b295d4a42dfbd7d3d7)
- [L178–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L178-L181) `inline const CStrHolder& CMapiMessage::GetFrom(void) const` → [`GetFrom`](../../symbols/ba.md#sym-ba8540803b79e753be8d2fe8a0e97088a90e907d)
- [L186–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L186-L189) `inline void CMapiMessage::SetFrom(PCTSTR pszFrom)` → [`SetFrom`](../../symbols/8e.md#sym-8e6c46f4845f5db22a7b2e313b16d256f2fd57f0)
- [L194–197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L194-L197) `inline CArray<CStrHolder>& CMapiMessage::GetTo(void)` → [`GetTo`](../../symbols/fd.md#sym-fdd9f225e27e57514178d8238853accb65b259bd)
- [L202–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L202-L205) `inline const CArray<CStrHolder>& CMapiMessage::GetTo(void) const` → [`GetTo`](../../symbols/fd.md#sym-fdd9f225e27e57514178d8238853accb65b259bd)
- [L210–213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L210-L213) `inline CArray<CStrHolder>& CMapiMessage::GetCC(void)` → [`GetCC`](../../symbols/df.md#sym-dfe40989bc46a356a5a88f9488276713e8ba0ad4)
- [L218–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L218-L221) `inline const CArray<CStrHolder>& CMapiMessage::GetCC(void) const` → [`GetCC`](../../symbols/df.md#sym-dfe40989bc46a356a5a88f9488276713e8ba0ad4)
- [L226–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L226-L229) `inline CArray<CStrHolder>& CMapiMessage::GetBCC(void)` → [`GetBCC`](../../symbols/6c.md#sym-6cbf7bd313f0acea9215efc008a225f4561f25e4)
- [L234–237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L234-L237) `inline const CArray<CStrHolder>& CMapiMessage::GetBCC(void) const` → [`GetBCC`](../../symbols/6c.md#sym-6cbf7bd313f0acea9215efc008a225f4561f25e4)
- [L242–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L242-L245) `inline CArray<CStrHolder>& CMapiMessage::GetAttachments(void)` → [`GetAttachments`](../../symbols/7e.md#sym-7e2e538acb6d20370e6fcadbbf6cc1dfd3e43dc6)
- [L250–253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L250-L253) `inline const CArray<CStrHolder>& CMapiMessage::GetAttachments(void) const` → [`GetAttachments`](../../symbols/7e.md#sym-7e2e538acb6d20370e6fcadbbf6cc1dfd3e43dc6)
- [L258–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L258-L261) `inline CArray<CStrHolder>& CMapiMessage::GetAttachmentTitles(void)` → [`GetAttachmentTitles`](../../symbols/c3.md#sym-c35d47857dac2a33bc2011ec117b3cd9d82596e6)
- [L266–269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L266-L269) `inline const CArray<CStrHolder>& CMapiMessage::GetAttachmentTitles(void) const` → [`GetAttachmentTitles`](../../symbols/c3.md#sym-c35d47857dac2a33bc2011ec117b3cd9d82596e6)
- [L274–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L274-L277) `inline BOOL CMapiSession::LoggedOn(void) const` → [`LoggedOn`](../../symbols/cd.md#sym-cd2a5a69995fe4fd7ea76860606c335d7976b91f)
- [L282–285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L282-L285) `inline BOOL CMapiSession::MapiInstalled(void) const` → [`MapiInstalled`](../../symbols/43.md#sym-438e0f13ac3c7ce84c003a75e3076ea26d174438)
- [L290–293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L290-L293) `inline ULONG CMapiSession::GetLastError(void) const` → [`GetLastError`](../../symbols/01.md#sym-014f95e7fe494efb615cafb9df74edca26637353)

### CMapiMessage::GetSubject — [L146–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L146-L149)

`inline const CStrHolder& CMapiMessage::GetSubject(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L148) **return_statement** `return m_pszSubject;`

### CMapiMessage::SetSubject — [L154–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L154-L157)

`inline void CMapiMessage::SetSubject(PCTSTR pszSubject)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L156) **assignment_expression** `m_pszSubject = pszSubject`

### CMapiMessage::GetBody — [L162–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L162-L165)

`inline const CStrHolder& CMapiMessage::GetBody(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L164) **return_statement** `return m_pszBody;`

### CMapiMessage::SetBody — [L170–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L170-L173)

`inline void CMapiMessage::SetBody(PCTSTR pszBody)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L172) **assignment_expression** `m_pszBody = pszBody`

### CMapiMessage::GetFrom — [L178–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L178-L181)

`inline const CStrHolder& CMapiMessage::GetFrom(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L180) **return_statement** `return m_pszFrom;`

### CMapiMessage::SetFrom — [L186–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L186-L189)

`inline void CMapiMessage::SetFrom(PCTSTR pszFrom)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L188) **assignment_expression** `m_pszFrom = pszFrom`

### CMapiMessage::GetTo — [L194–197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L194-L197)

`inline CArray<CStrHolder>& CMapiMessage::GetTo(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L196) **return_statement** `return m_arrTo;`

### CMapiMessage::GetTo — [L202–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L202-L205)

`inline const CArray<CStrHolder>& CMapiMessage::GetTo(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L204) **return_statement** `return m_arrTo;`

### CMapiMessage::GetCC — [L210–213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L210-L213)

`inline CArray<CStrHolder>& CMapiMessage::GetCC(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L212) **return_statement** `return m_arrCC;`

### CMapiMessage::GetCC — [L218–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L218-L221)

`inline const CArray<CStrHolder>& CMapiMessage::GetCC(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L220) **return_statement** `return m_arrCC;`

### CMapiMessage::GetBCC — [L226–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L226-L229)

`inline CArray<CStrHolder>& CMapiMessage::GetBCC(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L228) **return_statement** `return m_arrBCC;`

### CMapiMessage::GetBCC — [L234–237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L234-L237)

`inline const CArray<CStrHolder>& CMapiMessage::GetBCC(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L236) **return_statement** `return m_arrBCC;`

### CMapiMessage::GetAttachments — [L242–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L242-L245)

`inline CArray<CStrHolder>& CMapiMessage::GetAttachments(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L244) **return_statement** `return m_arrAttachments;`

### CMapiMessage::GetAttachments — [L250–253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L250-L253)

`inline const CArray<CStrHolder>& CMapiMessage::GetAttachments(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L252) **return_statement** `return m_arrAttachments;`

### CMapiMessage::GetAttachmentTitles — [L258–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L258-L261)

`inline CArray<CStrHolder>& CMapiMessage::GetAttachmentTitles(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L260) **return_statement** `return m_arrAttachmentTitles;`

### CMapiMessage::GetAttachmentTitles — [L266–269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L266-L269)

`inline const CArray<CStrHolder>& CMapiMessage::GetAttachmentTitles(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L268) **return_statement** `return m_arrAttachmentTitles;`

### CMapiSession::LoggedOn — [L274–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L274-L277)

`inline BOOL CMapiSession::LoggedOn(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L276) **binary_expression** `m_hSession != NULL`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L276) **return_statement** `return (m_hSession != NULL);`

### CMapiSession::MapiInstalled — [L282–285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L282-L285)

`inline BOOL CMapiSession::MapiInstalled(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L284) **binary_expression** `m_hMapi != NULL`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L284) **return_statement** `return (m_hMapi != NULL);`

### CMapiSession::GetLastError — [L290–293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L290-L293)

`inline ULONG CMapiSession::GetLastError(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L292) **return_statement** `return m_ulLastError;`

## Lexical fallback (review macro or parser coverage)
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L90) `BOOL Logon(PCTSTR pszProfileName, PCTSTR pszPassword = NULL, BOOL bNewSession = FALSE);`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L92) `BOOL Logon(HWND hwndParent, BOOL bNewSession = FALSE);`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h#L99) `BOOL Send(const CMapiMessage& rMessage, BOOL bShowMessageEditor, HWND hwndParent = NULL, BOOL bNewSession = FALSE);`
