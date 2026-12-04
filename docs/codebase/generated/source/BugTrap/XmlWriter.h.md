# RanSource/BugTrap/XmlWriter.h

Source: [RanSource/BugTrap/XmlWriter.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h)

- Encoding: `utf-8-sig`; lines: 201
- Parsed function definitions: 8; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L16) `Encoding.h` — relative-exact: [RanSource/BugTrap/Encoding.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L18) `Array.h` — relative-exact: [RanSource/BugTrap/Array.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L19) `StrHolder.h` — relative-exact: [RanSource/BugTrap/StrHolder.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h)

## Types, fields, declarations, enumerators and macros
- [L22–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L22-L135) **class_specifier** `CXmlWriter`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L26) **declaration** `CXmlWriter(void);`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L28) **declaration** `explicit CXmlWriter(COutputStream* pOutputStream);`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L30) **field_declaration** `void SetOutputStream(COutputStream* pOutputStream);`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L32) **field_declaration** `COutputStream* GetOutputStream(void) const;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L34) **field_declaration** `void GetIndentation(CHAR& chIndentChar, DWORD& dwIndentation) const;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L36) **field_declaration** `void SetIndentation(CHAR chIndentChar, DWORD dwIndentation);`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L38) **field_declaration** `BOOL WriteAttributeString(PCTSTR pszLocalName, PCTSTR pszString);`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L40) **field_declaration** `BOOL WriteBase64(const BYTE* pBytes, DWORD dwNumBytes);`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L42) **field_declaration** `BOOL WriteBinHex(const BYTE* pBytes, DWORD dwNumBytes);`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L44) **field_declaration** `BOOL WriteCData(PCTSTR pszString);`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L46) **field_declaration** `BOOL WriteCharEntity(TCHAR ch);`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L48) **field_declaration** `BOOL WriteComment(PCTSTR pszString);`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L50) **field_declaration** `BOOL WriteDocType(PCTSTR pszName, PCTSTR pszPubID, PCTSTR pszSysID, PCTSTR pszSubset);`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L52) **field_declaration** `BOOL WriteElementString(PCTSTR pszLocalName, PCTSTR pszString);`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L54) **field_declaration** `BOOL WriteEndAttribute(void);`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L56) **field_declaration** `BOOL WriteEndDocument(void);`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L58) **field_declaration** `BOOL WriteEndElement(void);`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L60) **field_declaration** `BOOL WriteEntityRef(PCTSTR pszName);`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L62) **field_declaration** `BOOL WriteFullEndElement(void);`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L64) **field_declaration** `BOOL WriteProcessingInstruction(PCTSTR pszLocalName, PCTSTR pszString);`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L66) **field_declaration** `BOOL WriteRaw(PCTSTR pszString);`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L68) **field_declaration** `BOOL WriteStartAttribute(PCTSTR pszLocalName);`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L70) **field_declaration** `BOOL WriteStartDocument(void);`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L72) **field_declaration** `BOOL WriteStartElement(PCTSTR pszLocalName);`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L74) **field_declaration** `BOOL WriteString(PCTSTR pszString);`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L78) **declaration** `CXmlWriter(const CXmlWriter& rWriter);`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L80) **field_declaration** `CXmlWriter& operator=(const CXmlWriter& rWriter);`
- [L83–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L83-L91) **enum_specifier** `ESCAPE_FLAGS`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L86) **enumerator** `EF_ESCAPENONE = 0x00`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L88) **enumerator** `EF_ESCAPEQUOTMARKS = 0x01`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L90) **enumerator** `EF_ESCAPENONASCIICHARS = 0x02`
- [L94–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L94-L106) **enum_specifier** `WRITER_STATE`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L97) **enumerator** `WS_NODATA`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L99) **enumerator** `WS_DOCUMENT`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L101) **enumerator** `WS_TEXT`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L103) **enumerator** `WS_ELEMENT`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L105) **enumerator** `WS_ATTRUBUTE`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L109) **field_declaration** `void InitVars(void);`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L111) **field_declaration** `BOOL WriteTagIndent(void);`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L113) **field_declaration** `BOOL WriteIndent(void);`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L115) **field_declaration** `BOOL WriteNewLine(void);`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L117) **field_declaration** `BOOL WriteEscaped(PCTSTR pszString, DWORD dwEscapeFlags = EF_ESCAPENONE);`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L119) **field_declaration** `BOOL EnsureSize(DWORD dwSize);`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L121) **field_declaration** `BOOL FinalizeElement(void);`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L124) **field_declaration** `WRITER_STATE m_eWriterState;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L126) **field_declaration** `CArray<CStrHolder> m_arrOpenElements;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L128) **field_declaration** `DWORD m_dwIndentation;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L130) **field_declaration** `CHAR m_chIndentChar;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L132) **field_declaration** `BOOL m_bTopmostTag;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L134) **field_declaration** `CUTF8EncStream m_EncStream;`

## Function list
- [L137–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L137-L140) `inline CXmlWriter::CXmlWriter(void)` → [`CXmlWriter`](../../symbols/fc.md#sym-fc4be2e373e50eecc7da0585b92cbeef1bb1ff89)
- [L145–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L145-L148) `inline CXmlWriter::CXmlWriter(COutputStream* pOutputStream) : m_EncStream(pOutputStream)` → [`CXmlWriter`](../../symbols/fc.md#sym-fc4be2e373e50eecc7da0585b92cbeef1bb1ff89)
- [L153–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L153-L157) `inline void CXmlWriter::SetOutputStream(COutputStream* pOutputStream)` → [`SetOutputStream`](../../symbols/cd.md#sym-cded04cef481e123119560d74349fabd987015f3)
- [L162–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L162-L165) `inline COutputStream* CXmlWriter::GetOutputStream(void) const` → [`GetOutputStream`](../../symbols/53.md#sym-5315bcda0950ae7f0278341e7968e9b68edeb6c3)
- [L171–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L171-L175) `inline void CXmlWriter::GetIndentation(CHAR& chIndentChar, DWORD& dwIndentation) const` → [`GetIndentation`](../../symbols/4e.md#sym-4e879e75ae381a405634fbc2c8206ee4de235c20)
- [L181–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L181-L185) `inline void CXmlWriter::SetIndentation(CHAR chIndentChar, DWORD dwIndentation)` → [`SetIndentation`](../../symbols/3e.md#sym-3ecd26f9f583e43c7d1f6c99efe8a4ad4c9b0625)
- [L190–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L190-L193) `inline BOOL CXmlWriter::WriteNewLine(void)` → [`WriteNewLine`](../../symbols/5a.md#sym-5aaec9bfd26404cf9373d3a2452aaf2125d17760)
- [L198–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L198-L201) `inline BOOL CXmlWriter::WriteFullEndElement(void)` → [`WriteFullEndElement`](../../symbols/22.md#sym-226f1e0c4ad75b8db9fa941afdc5ddf4f5b9c5fe)

### CXmlWriter::CXmlWriter — [L137–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L137-L140)

`inline CXmlWriter::CXmlWriter(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L139) **call_expression** `InitVars()`

### CXmlWriter::CXmlWriter — [L145–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L145-L148)

`inline CXmlWriter::CXmlWriter(COutputStream* pOutputStream) : m_EncStream(pOutputStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L147) **call_expression** `InitVars()`

### CXmlWriter::SetOutputStream — [L153–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L153-L157)

`inline void CXmlWriter::SetOutputStream(COutputStream* pOutputStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L155) **call_expression** `InitVars()`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L156) **call_expression** `m_EncStream.SetOutputStream(pOutputStream)`

### CXmlWriter::GetOutputStream — [L162–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L162-L165)

`inline COutputStream* CXmlWriter::GetOutputStream(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L164) **call_expression** `m_EncStream.GetOutputStream()`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L164) **return_statement** `return m_EncStream.GetOutputStream();`

### CXmlWriter::GetIndentation — [L171–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L171-L175)

`inline void CXmlWriter::GetIndentation(CHAR& chIndentChar, DWORD& dwIndentation) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L173) **assignment_expression** `chIndentChar = m_chIndentChar`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L174) **assignment_expression** `dwIndentation = m_dwIndentation`

### CXmlWriter::SetIndentation — [L181–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L181-L185)

`inline void CXmlWriter::SetIndentation(CHAR chIndentChar, DWORD dwIndentation)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L183) **assignment_expression** `m_chIndentChar = chIndentChar`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L184) **assignment_expression** `m_dwIndentation = dwIndentation`

### CXmlWriter::WriteNewLine — [L190–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L190-L193)

`inline BOOL CXmlWriter::WriteNewLine(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L192) **binary_expression** `m_EncStream.WriteByte("<string>") && m_EncStream.WriteByte("<string>")`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L192) **call_expression** `m_EncStream.WriteByte("<string>")`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L192) **return_statement** `return (m_EncStream.WriteByte("<string>") && m_EncStream.WriteByte("<string>"));`

### CXmlWriter::WriteFullEndElement — [L198–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L198-L201)

`inline BOOL CXmlWriter::WriteFullEndElement(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L200) **binary_expression** `FinalizeElement() && WriteEndElement()`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L200) **call_expression** `FinalizeElement()`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L200) **call_expression** `WriteEndElement()`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L200) **return_statement** `return (FinalizeElement() && WriteEndElement());`

## Call-name cross-reference candidates
- [`FinalizeElement`](../../symbols/af.md#sym-afe347399e5759b692378defe4086030dab7faab): [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L200)
- [`GetOutputStream`](../../symbols/53.md#sym-5315bcda0950ae7f0278341e7968e9b68edeb6c3): [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L164)
- [`InitVars`](../../symbols/e8.md#sym-e85898c23538114de12aeb023964b1c62e9a900e): [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L139), [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L147), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L155)
- [`SetOutputStream`](../../symbols/cd.md#sym-cded04cef481e123119560d74349fabd987015f3): [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L156)
- [`WriteByte`](../../symbols/49.md#sym-49e5dfd437195309bc8234a1bc98376f93470ae4): [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L192)
- [`WriteEndElement`](../../symbols/3a.md#sym-3aed512b555f95a8801c28e63fb305d2e717fc0b): [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L200)

## Lexical fallback (review macro or parser coverage)
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L28) `explicit CXmlWriter(COutputStream* pOutputStream);`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L30) `void SetOutputStream(COutputStream* pOutputStream);`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L32) `COutputStream* GetOutputStream(void) const;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L40) `BOOL WriteBase64(const BYTE* pBytes, DWORD dwNumBytes);`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L42) `BOOL WriteBinHex(const BYTE* pBytes, DWORD dwNumBytes);`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L86) `EF_ESCAPENONE = 0x00,`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L88) `EF_ESCAPEQUOTMARKS = 0x01,`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L90) `EF_ESCAPENONASCIICHARS = 0x02`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L117) `BOOL WriteEscaped(PCTSTR pszString, DWORD dwEscapeFlags = EF_ESCAPENONE);`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L145) `inline CXmlWriter::CXmlWriter(COutputStream* pOutputStream) : m_EncStream(pOutputStream)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L153) `inline void CXmlWriter::SetOutputStream(COutputStream* pOutputStream)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h#L162) `inline COutputStream* CXmlWriter::GetOutputStream(void) const`
