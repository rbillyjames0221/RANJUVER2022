# RanSource/BugTrap/XmlWriter.cpp

Source: [RanSource/BugTrap/XmlWriter.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp)

- Encoding: `utf-8-sig`; lines: 614
- Parsed function definitions: 23; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L1) `stdafx.h` — relative-exact: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L16) `XmlWriter.h` — relative-exact: [RanSource/BugTrap/XmlWriter.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h)

## Types, fields, declarations, enumerators and macros
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L19-L20) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L18) `#ifdef _DEBUG`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L19) `#define new DEBUG_NEW`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L20) `#endif`

## Function list
- [L22–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L22-L28) `void CXmlWriter::InitVars(void)` → [`InitVars`](../../symbols/e8.md#sym-e85898c23538114de12aeb023964b1c62e9a900e)
- [L35–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L35-L54) `BOOL CXmlWriter::WriteBinHex(const BYTE* pBytes, DWORD dwNumBytes)` → [`WriteBinHex`](../../symbols/24.md#sym-249af359e7aca0a56c2033cfa254177be999781f)
- [L61–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L61-L130) `BOOL CXmlWriter::WriteEscaped(PCTSTR pszString, DWORD dwEscapeFlags)` → [`WriteEscaped`](../../symbols/3e.md#sym-3ef0c1cf5ac06bfdcc7658f0ee93367b8dbcbcbe)
- [L137–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L137-L207) `BOOL CXmlWriter::WriteBase64(const BYTE* pBytes, DWORD dwNumBytes)` → [`WriteBase64`](../../symbols/db.md#sym-db60c35c5018872f2716d5a1f6628e821e1984d8)
- [L212–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L212-L222) `BOOL CXmlWriter::WriteStartDocument(void)` → [`WriteStartDocument`](../../symbols/2b.md#sym-2b52b35c4c723876b066ff463614b99758a7c8d1)
- [L228–240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L228-L240) `BOOL CXmlWriter::WriteString(PCTSTR pszString)` → [`WriteString`](../../symbols/2f.md#sym-2fafa28d75b28a484b0d11704a5f73dc2a397a9b)
- [L245–253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L245-L253) `BOOL CXmlWriter::FinalizeElement(void)` → [`FinalizeElement`](../../symbols/af.md#sym-afe347399e5759b692378defe4086030dab7faab)
- [L262–308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L262-L308) `BOOL CXmlWriter::WriteDocType(PCTSTR pszName, PCTSTR pszPubID, PCTSTR pszSysID, PCTSTR pszSubset)` → [`WriteDocType`](../../symbols/47.md#sym-47c4ac30ceb2085cd0fc2333a8f9cc4d3a6bf2a2)
- [L314–332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L314-L332) `BOOL CXmlWriter::WriteStartElement(PCTSTR pszLocalName)` → [`WriteStartElement`](../../symbols/b1.md#sym-b1170ede1dca4af4502ea11d7ffdb91f55eab2d0)
- [L337–369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L337-L369) `BOOL CXmlWriter::WriteEndElement(void)` → [`WriteEndElement`](../../symbols/3a.md#sym-3aed512b555f95a8801c28e63fb305d2e717fc0b)
- [L375–389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L375-L389) `BOOL CXmlWriter::WriteStartAttribute(PCTSTR pszLocalName)` → [`WriteStartAttribute`](../../symbols/77.md#sym-77f3738cb94bede5ee2a0dde01d11bb8e672db78)
- [L394–403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L394-L403) `BOOL CXmlWriter::WriteEndAttribute(void)` → [`WriteEndAttribute`](../../symbols/a1.md#sym-a1db638f946e0b3c03e24828912856a16de2be83)
- [L408–418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L408-L418) `BOOL CXmlWriter::WriteTagIndent(void)` → [`WriteTagIndent`](../../symbols/0b.md#sym-0b93746e57705e5d9c71d0a517fbdbbfa63b84f2)
- [L423–428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L423-L428) `BOOL CXmlWriter::WriteIndent(void)` → [`WriteIndent`](../../symbols/af.md#sym-af86dcc80da7668c44980826d263ca68ab7f4e35)
- [L435–457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L435-L457) `BOOL CXmlWriter::WriteProcessingInstruction(PCTSTR pszLocalName, PCTSTR pszString)` → [`WriteProcessingInstruction`](../../symbols/34.md#sym-346081a06a3588376c80ee4824b58feb66f8eb81)
- [L463–481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L463-L481) `BOOL CXmlWriter::WriteCData(PCTSTR pszString)` → [`WriteCData`](../../symbols/13.md#sym-13a4b18bd0785b0104f3329dfab88c9b61b347f7)
- [L487–505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L487-L505) `BOOL CXmlWriter::WriteComment(PCTSTR pszString)` → [`WriteComment`](../../symbols/c9.md#sym-c91e69c9bdcfba4e0b5539677584bb06c803f2fb)
- [L511–525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L511-L525) `BOOL CXmlWriter::WriteCharEntity(TCHAR ch)` → [`WriteCharEntity`](../../symbols/5c.md#sym-5c60da51a16683ada2ba864d9edcaccbf5b7bdb1)
- [L531–544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L531-L544) `BOOL CXmlWriter::WriteEntityRef(PCTSTR pszName)` → [`WriteEntityRef`](../../symbols/e9.md#sym-e9f8010cbb228c8d3340bcc53db71a33d748252f)
- [L549–565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L549-L565) `BOOL CXmlWriter::WriteEndDocument(void)` → [`WriteEndDocument`](../../symbols/f5.md#sym-f5bc67134650f2fdf8ceeaf15812196070cf39d7)
- [L571–580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L571-L580) `BOOL CXmlWriter::WriteRaw(PCTSTR pszString)` → [`WriteRaw`](../../symbols/c4.md#sym-c4997917eafcaa238da978a69468fef1c1741c60)
- [L587–597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L587-L597) `BOOL CXmlWriter::WriteElementString(PCTSTR pszLocalName, PCTSTR pszString)` → [`WriteElementString`](../../symbols/8d.md#sym-8db34667414da9f7efc32d9ca1e525ed001f45e2)
- [L604–614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L604-L614) `BOOL CXmlWriter::WriteAttributeString(PCTSTR pszLocalName, PCTSTR pszString)` → [`WriteAttributeString`](../../symbols/e6.md#sym-e64ff8922a8e9506aebe99006350d31f42afbae2)

### CXmlWriter::InitVars — [L22–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L22-L28)

`void CXmlWriter::InitVars(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L24) **assignment_expression** `m_chIndentChar = "<string>"`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L25) **assignment_expression** `m_dwIndentation = 0`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L26) **assignment_expression** `m_eWriterState = WS_NODATA`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L27) **assignment_expression** `m_bTopmostTag = FALSE`

### CXmlWriter::WriteBinHex — [L35–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L35-L54)

`BOOL CXmlWriter::WriteBinHex(const BYTE* pBytes, DWORD dwNumBytes)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L37) **binary_expression** `dwNumBytes == 0`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L37) **binary_expression** `dwNumBytes == 0 \|\| pBytes != NULL`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L37) **binary_expression** `pBytes != NULL`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L37) **call_expression** `_ASSERTE(dwNumBytes == 0 \|\| pBytes != NULL)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L38) **binary_expression** `m_eWriterState == WS_ATTRUBUTE`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L38) **binary_expression** `m_eWriterState == WS_ELEMENT`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L38) **binary_expression** `m_eWriterState == WS_ELEMENT \|\| m_eWriterState == WS_ATTRUBUTE`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L38) **call_expression** `_ASSERTE(m_eWriterState == WS_ELEMENT \|\| m_eWriterState == WS_ATTRUBUTE)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L39) **binary_expression** `m_eWriterState != WS_ATTRUBUTE`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L39) **binary_expression** `m_eWriterState != WS_ELEMENT`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L39) **binary_expression** `m_eWriterState != WS_ELEMENT && m_eWriterState != WS_ATTRUBUTE`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L39) **if_statement** `if (m_eWriterState != WS_ELEMENT && m_eWriterState != WS_ATTRUBUTE)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L40) **return_statement** `return FALSE;`
- [L41–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L41-L44) **init_declarator** `s_arrHexChars[] = { "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>" }`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L45) **binary_expression** `dwByteNum < dwNumBytes`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L45) **for_statement** `for (DWORD dwByteNum = 0; dwByteNum < dwNumBytes; ++dwByteNum)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L45) **init_declarator** `dwByteNum = 0`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L45) **update_expression** `++dwByteNum`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L47) **init_declarator** `bValue = pBytes[dwByteNum]`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L48) **binary_expression** `(bValue >> 4) & 0x0F`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L48) **binary_expression** `bValue >> 4`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L48) **call_expression** `m_EncStream.WriteByte((bValue >> 4) & 0x0F)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L48) **if_statement** `if (! m_EncStream.WriteByte((bValue >> 4) & 0x0F))`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L48) **unary_expression** `! m_EncStream.WriteByte((bValue >> 4) & 0x0F)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L49) **return_statement** `return FALSE;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L50) **binary_expression** `bValue & 0x0F`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L50) **call_expression** `m_EncStream.WriteByte(bValue & 0x0F)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L50) **if_statement** `if (! m_EncStream.WriteByte(bValue & 0x0F))`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L50) **unary_expression** `! m_EncStream.WriteByte(bValue & 0x0F)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L51) **return_statement** `return FALSE;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L53) **return_statement** `return TRUE;`

### CXmlWriter::WriteEscaped — [L61–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L61-L130)

`BOOL CXmlWriter::WriteEscaped(PCTSTR pszString, DWORD dwEscapeFlags)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L63) **binary_expression** `pszString != NULL`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L63) **call_expression** `_ASSERTE(pszString != NULL)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L64) **init_declarator** `dwPosition = 0`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L65) **binary_expression** `pszString[dwPosition] != _T("<string>")`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L65) **call_expression** `_T("<string>")`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L65) **while_statement** `while (pszString[dwPosition] != _T("<string>"))`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L67) **switch_statement** `switch (pszString[dwPosition])`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L69) **call_expression** `_T("<string>")`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L69) **case_statement** `case _T("<string>")`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L70) **call_expression** `m_EncStream.WriteAscii("<string>")`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L70) **if_statement** `if (! m_EncStream.WriteAscii("<string>"))`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L70) **unary_expression** `! m_EncStream.WriteAscii("<string>")`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L71) **return_statement** `return FALSE;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L72) **update_expression** `++dwPosition`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L73) **break_statement** `break;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L74) **call_expression** `_T("<string>")`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L74) **case_statement** `case _T("<string>")`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L75) **call_expression** `m_EncStream.WriteAscii("<string>")`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L75) **if_statement** `if (! m_EncStream.WriteAscii("<string>"))`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L75) **unary_expression** `! m_EncStream.WriteAscii("<string>")`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L76) **return_statement** `return FALSE;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L77) **update_expression** `++dwPosition`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L78) **break_statement** `break;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L79) **call_expression** `_T("<string>")`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L79) **case_statement** `case _T("<string>")`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L80) **call_expression** `m_EncStream.WriteAscii("<string>")`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L80) **if_statement** `if (! m_EncStream.WriteAscii("<string>"))`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L80) **unary_expression** `! m_EncStream.WriteAscii("<string>")`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L81) **return_statement** `return FALSE;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L82) **update_expression** `++dwPosition`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L83) **break_statement** `break;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L84) **call_expression** `_T("<string>")`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L84) **case_statement** `case _T("<string>")`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L85) **binary_expression** `dwEscapeFlags & EF_ESCAPEQUOTMARKS`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L85) **if_statement** `if (dwEscapeFlags & EF_ESCAPEQUOTMARKS)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L87) **call_expression** `m_EncStream.WriteAscii("<string>")`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L87) **if_statement** `if (! m_EncStream.WriteAscii("<string>"))`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L87) **unary_expression** `! m_EncStream.WriteAscii("<string>")`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L88) **return_statement** `return FALSE;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L92) **call_expression** `m_EncStream.WriteByte("<string>")`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L92) **if_statement** `if (! m_EncStream.WriteByte("<string>"))`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L92) **unary_expression** `! m_EncStream.WriteByte("<string>")`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L93) **return_statement** `return FALSE;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L95) **update_expression** `++dwPosition`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L96) **break_statement** `break;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L97) **call_expression** `_T("<string>")`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L97) **case_statement** `case _T("<string>")`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L98) **binary_expression** `dwEscapeFlags & EF_ESCAPEQUOTMARKS`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L98) **if_statement** `if (dwEscapeFlags & EF_ESCAPEQUOTMARKS)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L100) **call_expression** `m_EncStream.WriteAscii("<string>")`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L100) **if_statement** `if (! m_EncStream.WriteAscii("<string>"))`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L100) **unary_expression** `! m_EncStream.WriteAscii("<string>")`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L101) **return_statement** `return FALSE;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L105) **call_expression** `m_EncStream.WriteByte("<string>")`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L105) **if_statement** `if (! m_EncStream.WriteByte("<string>"))`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L105) **unary_expression** `! m_EncStream.WriteByte("<string>")`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L106) **return_statement** `return FALSE;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L108) **update_expression** `++dwPosition`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L109) **break_statement** `break;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L110) **case_statement** `default`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L112) **binary_expression** `dwEscapeFlags & EF_ESCAPENONASCIICHARS`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L112) **if_statement** `if (dwEscapeFlags & EF_ESCAPENONASCIICHARS)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L114) **call_expression** `m_EncStream.WriteAscii("<string>")`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L114) **if_statement** `if (! m_EncStream.WriteAscii("<string>"))`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L114) **unary_expression** `! m_EncStream.WriteAscii("<string>")`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L115) **return_statement** `return FALSE;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L116) **binary_expression** `pszString + dwPosition`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L116) **call_expression** `m_EncStream.WriteUTF8Hex(pszString + dwPosition, nCharSize)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L116) **if_statement** `if (! m_EncStream.WriteUTF8Hex(pszString + dwPosition, nCharSize))`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L116) **unary_expression** `! m_EncStream.WriteUTF8Hex(pszString + dwPosition, nCharSize)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L117) **return_statement** `return FALSE;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L118) **call_expression** `m_EncStream.WriteByte("<string>")`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L118) **if_statement** `if (! m_EncStream.WriteByte("<string>"))`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L118) **unary_expression** `! m_EncStream.WriteByte("<string>")`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L119) **return_statement** `return FALSE;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L123) **binary_expression** `pszString + dwPosition`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L123) **call_expression** `m_EncStream.WriteUTF8Bin(pszString + dwPosition, nCharSize)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L123) **if_statement** `if (! m_EncStream.WriteUTF8Bin(pszString + dwPosition, nCharSize))`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L123) **unary_expression** `! m_EncStream.WriteUTF8Bin(pszString + dwPosition, nCharSize)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L124) **return_statement** `return FALSE;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L126) **assignment_expression** `dwPosition += (DWORD)nCharSize`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L126) **cast_expression** `(DWORD)nCharSize`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L129) **return_statement** `return TRUE;`

### CXmlWriter::WriteBase64 — [L137–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L137-L207)

`BOOL CXmlWriter::WriteBase64(const BYTE* pBytes, DWORD dwNumBytes)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L139) **binary_expression** `dwNumBytes == 0`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L139) **binary_expression** `dwNumBytes == 0 \|\| pBytes != NULL`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L139) **binary_expression** `pBytes != NULL`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L139) **call_expression** `_ASSERTE(dwNumBytes == 0 \|\| pBytes != NULL)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L140) **binary_expression** `m_eWriterState == WS_ATTRUBUTE`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L140) **binary_expression** `m_eWriterState == WS_ELEMENT`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L140) **binary_expression** `m_eWriterState == WS_ELEMENT \|\| m_eWriterState == WS_ATTRUBUTE`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L140) **call_expression** `_ASSERTE(m_eWriterState == WS_ELEMENT \|\| m_eWriterState == WS_ATTRUBUTE)`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L141) **binary_expression** `m_eWriterState != WS_ATTRUBUTE`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L141) **binary_expression** `m_eWriterState != WS_ELEMENT`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L141) **binary_expression** `m_eWriterState != WS_ELEMENT && m_eWriterState != WS_ATTRUBUTE`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L141) **if_statement** `if (m_eWriterState != WS_ELEMENT && m_eWriterState != WS_ATTRUBUTE)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L142) **return_statement** `return FALSE;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L143) **binary_expression** `dwNumBytes == 0`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L143) **if_statement** `if (dwNumBytes == 0)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L144) **return_statement** `return TRUE;`
- [L145–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L145-L151) **init_declarator** `s_arrBase64EncodingTable[] = { "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>" }`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L152) **binary_expression** `countof(s_arrBase64EncodingTable) == 64`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L152) **call_expression** `_ASSERTE(countof(s_arrBase64EncodingTable) == 64)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L152) **call_expression** `countof(s_arrBase64EncodingTable)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L153) **binary_expression** `m_chIndentChar != "<string>"`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L153) **binary_expression** `m_chIndentChar != "<string>" && m_eWriterState != WS_ATTRUBUTE`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L153) **binary_expression** `m_eWriterState != WS_ATTRUBUTE`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L153) **init_declarator** `bFormatOutput = m_chIndentChar != "<string>" && m_eWriterState != WS_ATTRUBUTE`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L154) **binary_expression** `dwNumBytes / 3`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L154) **binary_expression** `dwNumBytes / 3 * 4`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L154) **init_declarator** `dwNumQuartets = dwNumBytes / 3 * 4`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L155) **binary_expression** `dwNumQuartets / 76`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L155) **init_declarator** `dwNumLines = dwNumQuartets / 76`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L156) **binary_expression** `76 / 4`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L156) **init_declarator** `dwQuartetsPerLine = 76 / 4`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L157) **if_statement** `if (bFormatOutput)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L158) **assignment_expression** `m_bTopmostTag = FALSE`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L159) **binary_expression** `dwLineNum <= dwNumLines`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L159) **for_statement** `for (DWORD dwLineNum = 0; dwLineNum <= dwNumLines; ++dwLineNum)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L159) **init_declarator** `dwLineNum = 0`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L159) **update_expression** `++dwLineNum`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L161) **binary_expression** `bFormatOutput && dwLineNum > 0`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L161) **binary_expression** `bFormatOutput && dwLineNum > 0 && ! WriteTagIndent()`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L161) **binary_expression** `dwLineNum > 0`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L161) **call_expression** `WriteTagIndent()`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L161) **if_statement** `if (bFormatOutput && dwLineNum > 0 && ! WriteTagIndent())`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L161) **unary_expression** `! WriteTagIndent()`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L162) **return_statement** `return FALSE;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L163) **binary_expression** `dwLineNum == dwNumLines`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L163) **if_statement** `if (dwLineNum == dwNumLines)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L164) **assignment_expression** `dwQuartetsPerLine = (dwNumQuartets % 76) / 4`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L164) **binary_expression** `(dwNumQuartets % 76) / 4`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L164) **binary_expression** `dwNumQuartets % 76`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L165) **binary_expression** `dwQuarterNum < dwQuartetsPerLine`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L165) **for_statement** `for (DWORD dwQuarterNum = 0; dwQuarterNum < dwQuartetsPerLine; ++dwQuarterNum)`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L165) **init_declarator** `dwQuarterNum = 0`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L165) **update_expression** `++dwQuarterNum`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L167) **init_declarator** `dwAccumulator = 0`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L168) **binary_expression** `dwBytePos < 3`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L168) **for_statement** `for (DWORD dwBytePos = 0; dwBytePos < 3; ++dwBytePos)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L168) **init_declarator** `dwBytePos = 0`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L168) **update_expression** `++dwBytePos`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L170) **assignment_expression** `dwAccumulator \|= *pBytes++`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L170) **update_expression** `pBytes++`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L171) **assignment_expression** `dwAccumulator <<= 8`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L173) **binary_expression** `dwBytePos < 4`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L173) **for_statement** `for (DWORD dwBytePos = 0; dwBytePos < 4; ++dwBytePos)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L173) **init_declarator** `dwBytePos = 0`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L173) **update_expression** `++dwBytePos`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L175) **binary_expression** `dwAccumulator >> 26`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L175) **call_expression** `(BYTE)(dwAccumulator >> 26)`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L175) **init_declarator** `bValue = (BYTE)(dwAccumulator >> 26)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L176) **binary_expression** `bValue < countof(s_arrBase64EncodingTable)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L176) **binary_expression** `bValue >= 0`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L176) **binary_expression** `bValue >= 0 && bValue < countof(s_arrBase64EncodingTable)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L176) **call_expression** `_ASSERTE(bValue >= 0 && bValue < countof(s_arrBase64EncodingTable))`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L176) **call_expression** `countof(s_arrBase64EncodingTable)`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L177) **call_expression** `m_EncStream.WriteByte(s_arrBase64EncodingTable[bValue])`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L177) **if_statement** `if (! m_EncStream.WriteByte(s_arrBase64EncodingTable[bValue]))`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L177) **unary_expression** `! m_EncStream.WriteByte(s_arrBase64EncodingTable[bValue])`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L178) **return_statement** `return FALSE;`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L179) **assignment_expression** `dwAccumulator <<= 6`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L183) **binary_expression** `dwNumBytes % 3`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L183) **init_declarator** `dwRestBytes = dwNumBytes % 3`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L184) **if_statement** `if (dwRestBytes)`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L186) **binary_expression** `dwRestBytes + 1`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L186) **init_declarator** `dwOutputBytes = dwRestBytes + 1`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L187) **init_declarator** `dwAccumulator = 0`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L188) **binary_expression** `dwBytePos < 3`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L188) **for_statement** `for (DWORD dwBytePos = 0; dwBytePos < 3; ++dwBytePos)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L188) **init_declarator** `dwBytePos = 0`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L188) **update_expression** `++dwBytePos`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L190) **binary_expression** `dwBytePos < dwRestBytes`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L190) **if_statement** `if (dwBytePos < dwRestBytes)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L191) **assignment_expression** `dwAccumulator \|= *pBytes++`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L191) **update_expression** `pBytes++`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L192) **assignment_expression** `dwAccumulator <<= 8`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L194) **binary_expression** `dwBytePos < dwOutputBytes`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L194) **for_statement** `for (DWORD dwBytePos = 0; dwBytePos < dwOutputBytes; ++dwBytePos)`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L194) **init_declarator** `dwBytePos = 0`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L194) **update_expression** `++dwBytePos`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L196) **binary_expression** `dwAccumulator >> 26`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L196) **call_expression** `(BYTE)(dwAccumulator >> 26)`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L196) **init_declarator** `bValue = (BYTE)(dwAccumulator >> 26)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L197) **binary_expression** `bValue < countof(s_arrBase64EncodingTable)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L197) **binary_expression** `bValue >= 0`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L197) **binary_expression** `bValue >= 0 && bValue < countof(s_arrBase64EncodingTable)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L197) **call_expression** `_ASSERTE(bValue >= 0 && bValue < countof(s_arrBase64EncodingTable))`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L197) **call_expression** `countof(s_arrBase64EncodingTable)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L198) **call_expression** `m_EncStream.WriteByte(s_arrBase64EncodingTable[bValue])`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L198) **if_statement** `if (! m_EncStream.WriteByte(s_arrBase64EncodingTable[bValue]))`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L198) **unary_expression** `! m_EncStream.WriteByte(s_arrBase64EncodingTable[bValue])`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L199) **return_statement** `return FALSE;`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L200) **assignment_expression** `dwAccumulator <<= 6`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L202) **binary_expression** `4 - dwOutputBytes`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L202) **init_declarator** `dwPaddingBytes = 4 - dwOutputBytes`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L203) **call_expression** `m_EncStream.WriteByte("<string>", dwPaddingBytes)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L203) **if_statement** `if (! m_EncStream.WriteByte("<string>", dwPaddingBytes))`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L203) **unary_expression** `! m_EncStream.WriteByte("<string>", dwPaddingBytes)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L204) **return_statement** `return FALSE;`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L206) **return_statement** `return TRUE;`

### CXmlWriter::WriteStartDocument — [L212–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L212-L222)

`BOOL CXmlWriter::WriteStartDocument(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L214) **binary_expression** `m_eWriterState == WS_NODATA`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L214) **call_expression** `_ASSERTE(m_eWriterState == WS_NODATA)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L215) **binary_expression** `m_eWriterState != WS_NODATA`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L215) **if_statement** `if (m_eWriterState != WS_NODATA)`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L216) **return_statement** `return FALSE;`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L217) **call_expression** `m_EncStream.Reset()`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L218) **call_expression** `m_EncStream.WriteAscii("<string>")`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L218) **if_statement** `if (! m_EncStream.WriteAscii("<string>"))`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L218) **unary_expression** `! m_EncStream.WriteAscii("<string>")`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L219) **return_statement** `return FALSE;`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L220) **assignment_expression** `m_eWriterState = WS_DOCUMENT`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L221) **return_statement** `return TRUE;`

### CXmlWriter::WriteString — [L228–240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L228-L240)

`BOOL CXmlWriter::WriteString(PCTSTR pszString)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L230) **binary_expression** `pszString != NULL`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L230) **call_expression** `_ASSERTE(pszString != NULL)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L231) **call_expression** `FinalizeElement()`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L231) **if_statement** `if (! FinalizeElement())`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L231) **unary_expression** `! FinalizeElement()`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L232) **return_statement** `return FALSE;`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L233) **binary_expression** `m_eWriterState == WS_ATTRUBUTE`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L233) **binary_expression** `m_eWriterState == WS_TEXT`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L233) **binary_expression** `m_eWriterState == WS_TEXT \|\| m_eWriterState == WS_ATTRUBUTE`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L233) **call_expression** `_ASSERTE(m_eWriterState == WS_TEXT \|\| m_eWriterState == WS_ATTRUBUTE)`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L234) **binary_expression** `m_eWriterState == WS_TEXT`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L234) **if_statement** `if (m_eWriterState == WS_TEXT)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L235) **call_expression** `WriteEscaped(pszString, EF_ESCAPENONE)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L235) **return_statement** `return WriteEscaped(pszString, EF_ESCAPENONE);`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L236) **binary_expression** `m_eWriterState == WS_ATTRUBUTE`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L236) **if_statement** `if (m_eWriterState == WS_ATTRUBUTE)`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L237) **call_expression** `WriteEscaped(pszString, EF_ESCAPEQUOTMARKS)`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L237) **return_statement** `return WriteEscaped(pszString, EF_ESCAPEQUOTMARKS);`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L239) **return_statement** `return FALSE;`

### CXmlWriter::FinalizeElement — [L245–253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L245-L253)

`BOOL CXmlWriter::FinalizeElement(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L247) **binary_expression** `m_eWriterState != WS_ELEMENT`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L247) **if_statement** `if (m_eWriterState != WS_ELEMENT)`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L248) **return_statement** `return TRUE;`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L249) **call_expression** `m_EncStream.WriteByte("<string>")`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L249) **if_statement** `if (! m_EncStream.WriteByte("<string>"))`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L249) **unary_expression** `! m_EncStream.WriteByte("<string>")`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L250) **return_statement** `return FALSE;`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L251) **assignment_expression** `m_eWriterState = WS_TEXT`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L252) **return_statement** `return TRUE;`

### CXmlWriter::WriteDocType — [L262–308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L262-L308)

`BOOL CXmlWriter::WriteDocType(PCTSTR pszName, PCTSTR pszPubID, PCTSTR pszSysID, PCTSTR pszSubset)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L264) **binary_expression** `pszName != NULL`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L264) **call_expression** `_ASSERTE(pszName != NULL)`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L265) **binary_expression** `m_eWriterState != WS_DOCUMENT`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L265) **if_statement** `if (m_eWriterState != WS_DOCUMENT)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L266) **return_statement** `return FALSE;`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L267) **call_expression** `m_EncStream.WriteAscii("<string>")`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L267) **if_statement** `if (! m_EncStream.WriteAscii("<string>"))`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L267) **unary_expression** `! m_EncStream.WriteAscii("<string>")`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L268) **return_statement** `return FALSE;`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L269) **call_expression** `m_EncStream.WriteUTF8Bin(pszName)`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L269) **if_statement** `if (! m_EncStream.WriteUTF8Bin(pszName))`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L269) **unary_expression** `! m_EncStream.WriteUTF8Bin(pszName)`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L270) **return_statement** `return FALSE;`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L271) **binary_expression** `pszPubID != NULL`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L271) **if_statement** `if (pszPubID != NULL)`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L273) **call_expression** `m_EncStream.WriteAscii("<string>")`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L273) **if_statement** `if (! m_EncStream.WriteAscii("<string>"))`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L273) **unary_expression** `! m_EncStream.WriteAscii("<string>")`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L274) **return_statement** `return FALSE;`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L275) **call_expression** `m_EncStream.WriteUTF8Bin(pszPubID)`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L275) **if_statement** `if (! m_EncStream.WriteUTF8Bin(pszPubID))`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L275) **unary_expression** `! m_EncStream.WriteUTF8Bin(pszPubID)`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L276) **return_statement** `return FALSE;`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L277) **call_expression** `m_EncStream.WriteByte("<string>")`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L277) **if_statement** `if (! m_EncStream.WriteByte("<string>"))`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L277) **unary_expression** `! m_EncStream.WriteByte("<string>")`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L278) **return_statement** `return FALSE;`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L279) **binary_expression** `pszSysID != NULL`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L279) **call_expression** `_ASSERTE(pszSysID != NULL)`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L280) **call_expression** `m_EncStream.WriteAscii("<string>")`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L280) **if_statement** `if (! m_EncStream.WriteAscii("<string>"))`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L280) **unary_expression** `! m_EncStream.WriteAscii("<string>")`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L281) **return_statement** `return FALSE;`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L282) **call_expression** `m_EncStream.WriteUTF8Bin(pszSysID)`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L282) **if_statement** `if (! m_EncStream.WriteUTF8Bin(pszSysID))`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L282) **unary_expression** `! m_EncStream.WriteUTF8Bin(pszSysID)`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L283) **return_statement** `return FALSE;`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L284) **call_expression** `m_EncStream.WriteByte("<string>")`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L284) **if_statement** `if (! m_EncStream.WriteByte("<string>"))`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L284) **unary_expression** `! m_EncStream.WriteByte("<string>")`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L285) **return_statement** `return FALSE;`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L287) **binary_expression** `pszSysID != NULL`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L287) **if_statement** `if (pszSysID != NULL)`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L289) **call_expression** `m_EncStream.WriteAscii("<string>")`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L289) **if_statement** `if (! m_EncStream.WriteAscii("<string>"))`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L289) **unary_expression** `! m_EncStream.WriteAscii("<string>")`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L290) **return_statement** `return FALSE;`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L291) **call_expression** `m_EncStream.WriteUTF8Bin(pszSysID)`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L291) **if_statement** `if (! m_EncStream.WriteUTF8Bin(pszSysID))`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L291) **unary_expression** `! m_EncStream.WriteUTF8Bin(pszSysID)`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L292) **return_statement** `return FALSE;`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L293) **call_expression** `m_EncStream.WriteByte("<string>")`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L293) **if_statement** `if (! m_EncStream.WriteByte("<string>"))`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L293) **unary_expression** `! m_EncStream.WriteByte("<string>")`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L294) **return_statement** `return FALSE;`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L296) **binary_expression** `pszSubset != NULL`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L296) **if_statement** `if (pszSubset != NULL)`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L298) **call_expression** `m_EncStream.WriteAscii("<string>")`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L298) **if_statement** `if (! m_EncStream.WriteAscii("<string>"))`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L298) **unary_expression** `! m_EncStream.WriteAscii("<string>")`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L299) **return_statement** `return FALSE;`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L300) **call_expression** `m_EncStream.WriteUTF8Bin(pszSubset)`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L300) **if_statement** `if (! m_EncStream.WriteUTF8Bin(pszSubset))`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L300) **unary_expression** `! m_EncStream.WriteUTF8Bin(pszSubset)`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L301) **return_statement** `return FALSE;`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L302) **call_expression** `m_EncStream.WriteAscii("<string>")`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L302) **if_statement** `if (! m_EncStream.WriteAscii("<string>"))`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L302) **unary_expression** `! m_EncStream.WriteAscii("<string>")`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L303) **return_statement** `return FALSE;`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L305) **call_expression** `m_EncStream.WriteByte("<string>")`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L305) **if_statement** `if (! m_EncStream.WriteByte("<string>"))`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L305) **unary_expression** `! m_EncStream.WriteByte("<string>")`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L306) **return_statement** `return FALSE;`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L307) **return_statement** `return TRUE;`

### CXmlWriter::WriteStartElement — [L314–332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L314-L332)

`BOOL CXmlWriter::WriteStartElement(PCTSTR pszLocalName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L316) **binary_expression** `pszLocalName != NULL`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L316) **call_expression** `_ASSERTE(pszLocalName != NULL)`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L317) **call_expression** `FinalizeElement()`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L317) **if_statement** `if (! FinalizeElement())`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L317) **unary_expression** `! FinalizeElement()`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L318) **return_statement** `return FALSE;`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L319) **binary_expression** `m_eWriterState == WS_DOCUMENT`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L319) **binary_expression** `m_eWriterState == WS_DOCUMENT \|\| m_eWriterState == WS_TEXT`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L319) **binary_expression** `m_eWriterState == WS_TEXT`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L319) **call_expression** `_ASSERTE(m_eWriterState == WS_DOCUMENT \|\| m_eWriterState == WS_TEXT)`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L320) **binary_expression** `m_eWriterState != WS_DOCUMENT`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L320) **binary_expression** `m_eWriterState != WS_DOCUMENT && m_eWriterState != WS_TEXT`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L320) **binary_expression** `m_eWriterState != WS_TEXT`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L320) **if_statement** `if (m_eWriterState != WS_DOCUMENT && m_eWriterState != WS_TEXT)`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L321) **return_statement** `return FALSE;`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L322) **call_expression** `WriteTagIndent()`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L322) **if_statement** `if (! WriteTagIndent())`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L322) **unary_expression** `! WriteTagIndent()`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L323) **return_statement** `return FALSE;`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L324) **call_expression** `m_EncStream.WriteByte("<string>")`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L324) **if_statement** `if (! m_EncStream.WriteByte("<string>"))`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L324) **unary_expression** `! m_EncStream.WriteByte("<string>")`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L325) **return_statement** `return FALSE;`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L326) **call_expression** `m_EncStream.WriteUTF8Bin(pszLocalName)`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L326) **if_statement** `if (! m_EncStream.WriteUTF8Bin(pszLocalName))`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L326) **unary_expression** `! m_EncStream.WriteUTF8Bin(pszLocalName)`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L327) **return_statement** `return FALSE;`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L328) **call_expression** `m_arrOpenElements.AddItem(pszLocalName)`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L329) **assignment_expression** `m_eWriterState = WS_ELEMENT`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L330) **assignment_expression** `m_bTopmostTag = TRUE`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L331) **return_statement** `return TRUE;`

### CXmlWriter::WriteEndElement — [L337–369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L337-L369)

`BOOL CXmlWriter::WriteEndElement(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L339) **binary_expression** `m_eWriterState == WS_ELEMENT`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L339) **binary_expression** `m_eWriterState == WS_ELEMENT \|\| m_eWriterState == WS_TEXT`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L339) **binary_expression** `m_eWriterState == WS_TEXT`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L339) **call_expression** `_ASSERTE(m_eWriterState == WS_ELEMENT \|\| m_eWriterState == WS_TEXT)`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L340) **binary_expression** `m_eWriterState != WS_ELEMENT`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L340) **binary_expression** `m_eWriterState != WS_ELEMENT && m_eWriterState != WS_TEXT`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L340) **binary_expression** `m_eWriterState != WS_TEXT`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L340) **if_statement** `if (m_eWriterState != WS_ELEMENT && m_eWriterState != WS_TEXT)`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L341) **return_statement** `return FALSE;`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L342) **call_expression** `m_arrOpenElements.GetCount()`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L342) **init_declarator** `nItemIndex = m_arrOpenElements.GetCount()`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L343) **binary_expression** `nItemIndex > 0`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L343) **call_expression** `_ASSERTE(nItemIndex > 0)`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L344) **binary_expression** `nItemIndex < 1`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L344) **if_statement** `if (nItemIndex < 1)`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L345) **return_statement** `return FALSE;`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L346) **update_expression** `--nItemIndex`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L347) **binary_expression** `m_eWriterState == WS_TEXT`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L347) **if_statement** `if (m_eWriterState == WS_TEXT)`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L349) **init_declarator** `strElementName = m_arrOpenElements[nItemIndex]`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L350) **call_expression** `m_arrOpenElements.DeleteItem(nItemIndex)`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L351) **binary_expression** `! m_bTopmostTag && ! WriteTagIndent()`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L351) **call_expression** `WriteTagIndent()`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L351) **if_statement** `if (! m_bTopmostTag && ! WriteTagIndent())`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L351) **unary_expression** `! WriteTagIndent()`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L351) **unary_expression** `! m_bTopmostTag`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L352) **return_statement** `return FALSE;`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L353) **call_expression** `m_EncStream.WriteAscii("<string>")`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L353) **if_statement** `if (! m_EncStream.WriteAscii("<string>"))`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L353) **unary_expression** `! m_EncStream.WriteAscii("<string>")`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L354) **return_statement** `return FALSE;`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L355) **call_expression** `m_EncStream.WriteUTF8Bin(strElementName)`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L355) **if_statement** `if (! m_EncStream.WriteUTF8Bin(strElementName))`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L355) **unary_expression** `! m_EncStream.WriteUTF8Bin(strElementName)`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L356) **return_statement** `return FALSE;`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L357) **call_expression** `m_EncStream.WriteByte("<string>")`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L357) **if_statement** `if (! m_EncStream.WriteByte("<string>"))`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L357) **unary_expression** `! m_EncStream.WriteByte("<string>")`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L358) **return_statement** `return FALSE;`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L362) **call_expression** `m_arrOpenElements.DeleteItem(nItemIndex)`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L363) **call_expression** `m_EncStream.WriteAscii("<string>")`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L363) **if_statement** `if (! m_EncStream.WriteAscii("<string>"))`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L363) **unary_expression** `! m_EncStream.WriteAscii("<string>")`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L364) **return_statement** `return FALSE;`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L365) **assignment_expression** `m_eWriterState = WS_TEXT`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L367) **assignment_expression** `m_bTopmostTag = FALSE`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L368) **return_statement** `return TRUE;`

### CXmlWriter::WriteStartAttribute — [L375–389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L375-L389)

`BOOL CXmlWriter::WriteStartAttribute(PCTSTR pszLocalName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L377) **binary_expression** `pszLocalName != NULL`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L377) **call_expression** `_ASSERTE(pszLocalName != NULL)`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L378) **binary_expression** `m_eWriterState == WS_ELEMENT`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L378) **call_expression** `_ASSERTE(m_eWriterState == WS_ELEMENT)`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L379) **binary_expression** `m_eWriterState != WS_ELEMENT`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L379) **if_statement** `if (m_eWriterState != WS_ELEMENT)`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L380) **return_statement** `return FALSE;`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L381) **call_expression** `m_EncStream.WriteByte("<string>")`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L381) **if_statement** `if (! m_EncStream.WriteByte("<string>"))`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L381) **unary_expression** `! m_EncStream.WriteByte("<string>")`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L382) **return_statement** `return FALSE;`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L383) **call_expression** `m_EncStream.WriteUTF8Bin(pszLocalName)`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L383) **if_statement** `if (! m_EncStream.WriteUTF8Bin(pszLocalName))`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L383) **unary_expression** `! m_EncStream.WriteUTF8Bin(pszLocalName)`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L384) **return_statement** `return FALSE;`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L385) **call_expression** `m_EncStream.WriteAscii("<string>")`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L385) **if_statement** `if (! m_EncStream.WriteAscii("<string>"))`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L385) **unary_expression** `! m_EncStream.WriteAscii("<string>")`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L386) **return_statement** `return FALSE;`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L387) **assignment_expression** `m_eWriterState = WS_ATTRUBUTE`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L388) **return_statement** `return TRUE;`

### CXmlWriter::WriteEndAttribute — [L394–403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L394-L403)

`BOOL CXmlWriter::WriteEndAttribute(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L396) **binary_expression** `m_eWriterState == WS_ATTRUBUTE`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L396) **call_expression** `_ASSERTE(m_eWriterState == WS_ATTRUBUTE)`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L397) **binary_expression** `m_eWriterState != WS_ATTRUBUTE`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L397) **if_statement** `if (m_eWriterState != WS_ATTRUBUTE)`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L398) **return_statement** `return FALSE;`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L399) **call_expression** `m_EncStream.WriteByte("<string>")`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L399) **if_statement** `if (! m_EncStream.WriteByte("<string>"))`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L399) **unary_expression** `! m_EncStream.WriteByte("<string>")`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L400) **return_statement** `return FALSE;`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L401) **assignment_expression** `m_eWriterState = WS_ELEMENT`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L402) **return_statement** `return TRUE;`

### CXmlWriter::WriteTagIndent — [L408–418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L408-L418)

`BOOL CXmlWriter::WriteTagIndent(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L410) **binary_expression** `m_chIndentChar != "<string>"`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L410) **if_statement** `if (m_chIndentChar != "<string>")`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L412) **call_expression** `WriteNewLine()`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L412) **if_statement** `if (! WriteNewLine())`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L412) **unary_expression** `! WriteNewLine()`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L413) **return_statement** `return FALSE;`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L414) **call_expression** `WriteIndent()`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L414) **if_statement** `if (! WriteIndent())`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L414) **unary_expression** `! WriteIndent()`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L415) **return_statement** `return FALSE;`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L417) **return_statement** `return TRUE;`

### CXmlWriter::WriteIndent — [L423–428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L423-L428)

`BOOL CXmlWriter::WriteIndent(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L425) **binary_expression** `m_chIndentChar != "<string>"`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L425) **call_expression** `_ASSERTE(m_chIndentChar != "<string>")`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L426) **call_expression** `m_arrOpenElements.GetCount()`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L426) **init_declarator** `iNumOpenElements = m_arrOpenElements.GetCount()`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L427) **binary_expression** `iNumOpenElements > 0`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L427) **binary_expression** `m_dwIndentation * iNumOpenElements`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L427) **call_expression** `m_EncStream.WriteByte(m_chIndentChar, m_dwIndentation * iNumOpenElements)`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L427) **conditional_expression** `iNumOpenElements > 0 ? m_EncStream.WriteByte(m_chIndentChar, m_dwIndentation * iNumOpenElements) : TRUE`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L427) **return_statement** `return (iNumOpenElements > 0 ? m_EncStream.WriteByte(m_chIndentChar, m_dwIndentation * iNumOpenElements) : TRUE);`

### CXmlWriter::WriteProcessingInstruction — [L435–457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L435-L457)

`BOOL CXmlWriter::WriteProcessingInstruction(PCTSTR pszLocalName, PCTSTR pszString)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L437) **binary_expression** `pszLocalName != NULL`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L437) **binary_expression** `pszLocalName != NULL && pszString != NULL`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L437) **binary_expression** `pszString != NULL`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L437) **call_expression** `_ASSERTE(pszLocalName != NULL && pszString != NULL)`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L438) **call_expression** `FinalizeElement()`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L438) **if_statement** `if (! FinalizeElement())`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L438) **unary_expression** `! FinalizeElement()`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L439) **return_statement** `return FALSE;`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L440) **binary_expression** `m_eWriterState == WS_DOCUMENT`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L440) **binary_expression** `m_eWriterState == WS_DOCUMENT \|\| m_eWriterState == WS_TEXT`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L440) **binary_expression** `m_eWriterState == WS_TEXT`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L440) **call_expression** `_ASSERTE(m_eWriterState == WS_DOCUMENT \|\| m_eWriterState == WS_TEXT)`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L441) **binary_expression** `m_eWriterState != WS_DOCUMENT`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L441) **binary_expression** `m_eWriterState != WS_DOCUMENT && m_eWriterState != WS_TEXT`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L441) **binary_expression** `m_eWriterState != WS_TEXT`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L441) **if_statement** `if (m_eWriterState != WS_DOCUMENT && m_eWriterState != WS_TEXT)`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L442) **return_statement** `return FALSE;`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L443) **assignment_expression** `m_bTopmostTag = FALSE`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L444) **call_expression** `WriteTagIndent()`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L444) **if_statement** `if (! WriteTagIndent())`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L444) **unary_expression** `! WriteTagIndent()`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L445) **return_statement** `return FALSE;`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L446) **call_expression** `m_EncStream.WriteAscii("<string>")`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L446) **if_statement** `if (! m_EncStream.WriteAscii("<string>"))`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L446) **unary_expression** `! m_EncStream.WriteAscii("<string>")`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L447) **return_statement** `return FALSE;`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L448) **call_expression** `m_EncStream.WriteUTF8Bin(pszLocalName)`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L448) **if_statement** `if (! m_EncStream.WriteUTF8Bin(pszLocalName))`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L448) **unary_expression** `! m_EncStream.WriteUTF8Bin(pszLocalName)`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L449) **return_statement** `return FALSE;`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L450) **call_expression** `m_EncStream.WriteByte("<string>")`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L450) **if_statement** `if (! m_EncStream.WriteByte("<string>"))`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L450) **unary_expression** `! m_EncStream.WriteByte("<string>")`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L451) **return_statement** `return FALSE;`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L452) **call_expression** `m_EncStream.WriteUTF8Bin(pszString)`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L452) **if_statement** `if (! m_EncStream.WriteUTF8Bin(pszString))`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L452) **unary_expression** `! m_EncStream.WriteUTF8Bin(pszString)`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L453) **return_statement** `return FALSE;`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L454) **call_expression** `m_EncStream.WriteAscii("<string>")`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L454) **if_statement** `if (! m_EncStream.WriteAscii("<string>"))`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L454) **unary_expression** `! m_EncStream.WriteAscii("<string>")`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L455) **return_statement** `return FALSE;`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L456) **return_statement** `return TRUE;`

### CXmlWriter::WriteCData — [L463–481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L463-L481)

`BOOL CXmlWriter::WriteCData(PCTSTR pszString)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L465) **binary_expression** `pszString != NULL`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L465) **call_expression** `_ASSERTE(pszString != NULL)`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L466) **call_expression** `FinalizeElement()`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L466) **if_statement** `if (! FinalizeElement())`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L466) **unary_expression** `! FinalizeElement()`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L467) **return_statement** `return FALSE;`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L468) **binary_expression** `m_eWriterState == WS_TEXT`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L468) **call_expression** `_ASSERTE(m_eWriterState == WS_TEXT)`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L469) **binary_expression** `m_eWriterState != WS_TEXT`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L469) **if_statement** `if (m_eWriterState != WS_TEXT)`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L470) **return_statement** `return FALSE;`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L471) **assignment_expression** `m_bTopmostTag = FALSE`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L472) **call_expression** `WriteTagIndent()`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L472) **if_statement** `if (! WriteTagIndent())`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L472) **unary_expression** `! WriteTagIndent()`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L473) **return_statement** `return FALSE;`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L474) **call_expression** `m_EncStream.WriteAscii("<string>")`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L474) **if_statement** `if (! m_EncStream.WriteAscii("<string>"))`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L474) **unary_expression** `! m_EncStream.WriteAscii("<string>")`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L475) **return_statement** `return FALSE;`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L476) **call_expression** `m_EncStream.WriteUTF8Bin(pszString)`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L476) **if_statement** `if (! m_EncStream.WriteUTF8Bin(pszString))`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L476) **unary_expression** `! m_EncStream.WriteUTF8Bin(pszString)`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L477) **return_statement** `return FALSE;`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L478) **call_expression** `m_EncStream.WriteAscii("<string>")`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L478) **if_statement** `if (! m_EncStream.WriteAscii("<string>"))`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L478) **unary_expression** `! m_EncStream.WriteAscii("<string>")`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L479) **return_statement** `return FALSE;`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L480) **return_statement** `return TRUE;`

### CXmlWriter::WriteComment — [L487–505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L487-L505)

`BOOL CXmlWriter::WriteComment(PCTSTR pszString)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L489) **binary_expression** `pszString != NULL`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L489) **call_expression** `_ASSERTE(pszString != NULL)`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L490) **call_expression** `FinalizeElement()`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L490) **if_statement** `if (! FinalizeElement())`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L490) **unary_expression** `! FinalizeElement()`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L491) **return_statement** `return FALSE;`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L492) **binary_expression** `m_eWriterState == WS_DOCUMENT`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L492) **binary_expression** `m_eWriterState == WS_DOCUMENT \|\| m_eWriterState == WS_TEXT`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L492) **binary_expression** `m_eWriterState == WS_TEXT`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L492) **call_expression** `_ASSERTE(m_eWriterState == WS_DOCUMENT \|\| m_eWriterState == WS_TEXT)`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L493) **binary_expression** `m_eWriterState != WS_DOCUMENT`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L493) **binary_expression** `m_eWriterState != WS_DOCUMENT && m_eWriterState != WS_TEXT`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L493) **binary_expression** `m_eWriterState != WS_TEXT`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L493) **if_statement** `if (m_eWriterState != WS_DOCUMENT && m_eWriterState != WS_TEXT)`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L494) **return_statement** `return FALSE;`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L495) **assignment_expression** `m_bTopmostTag = FALSE`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L496) **call_expression** `WriteTagIndent()`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L496) **if_statement** `if (! WriteTagIndent())`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L496) **unary_expression** `! WriteTagIndent()`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L497) **return_statement** `return FALSE;`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L498) **call_expression** `m_EncStream.WriteAscii("<string>")`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L498) **if_statement** `if (! m_EncStream.WriteAscii("<string>"))`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L498) **unary_expression** `! m_EncStream.WriteAscii("<string>")`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L499) **return_statement** `return FALSE;`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L500) **call_expression** `m_EncStream.WriteUTF8Bin(pszString)`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L500) **if_statement** `if (! m_EncStream.WriteUTF8Bin(pszString))`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L500) **unary_expression** `! m_EncStream.WriteUTF8Bin(pszString)`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L501) **return_statement** `return FALSE;`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L502) **call_expression** `m_EncStream.WriteAscii("<string>")`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L502) **if_statement** `if (! m_EncStream.WriteAscii("<string>"))`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L502) **unary_expression** `! m_EncStream.WriteAscii("<string>")`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L503) **return_statement** `return FALSE;`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L504) **return_statement** `return TRUE;`

### CXmlWriter::WriteCharEntity — [L511–525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L511-L525)

`BOOL CXmlWriter::WriteCharEntity(TCHAR ch)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L513) **binary_expression** `m_eWriterState == WS_ATTRUBUTE`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L513) **binary_expression** `m_eWriterState == WS_TEXT`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L513) **binary_expression** `m_eWriterState == WS_TEXT \|\| m_eWriterState == WS_ATTRUBUTE`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L513) **call_expression** `_ASSERTE(m_eWriterState == WS_TEXT \|\| m_eWriterState == WS_ATTRUBUTE)`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L514) **binary_expression** `m_eWriterState != WS_ATTRUBUTE`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L514) **binary_expression** `m_eWriterState != WS_TEXT`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L514) **binary_expression** `m_eWriterState != WS_TEXT && m_eWriterState != WS_ATTRUBUTE`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L514) **if_statement** `if (m_eWriterState != WS_TEXT && m_eWriterState != WS_ATTRUBUTE)`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L515) **return_statement** `return FALSE;`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L517) **call_expression** `_T("<string>")`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L517) **init_declarator** `arrChar[2] = { ch, _T("<string>") }`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L518) **call_expression** `m_EncStream.WriteAscii("<string>")`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L518) **if_statement** `if (! m_EncStream.WriteAscii("<string>"))`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L518) **unary_expression** `! m_EncStream.WriteAscii("<string>")`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L519) **return_statement** `return FALSE;`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L520) **call_expression** `m_EncStream.WriteUTF8Hex(arrChar, nCharSize)`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L520) **if_statement** `if (! m_EncStream.WriteUTF8Hex(arrChar, nCharSize))`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L520) **unary_expression** `! m_EncStream.WriteUTF8Hex(arrChar, nCharSize)`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L521) **return_statement** `return FALSE;`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L522) **call_expression** `m_EncStream.WriteByte("<string>")`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L522) **if_statement** `if (! m_EncStream.WriteByte("<string>"))`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L522) **unary_expression** `! m_EncStream.WriteByte("<string>")`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L523) **return_statement** `return FALSE;`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L524) **return_statement** `return TRUE;`

### CXmlWriter::WriteEntityRef — [L531–544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L531-L544)

`BOOL CXmlWriter::WriteEntityRef(PCTSTR pszName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L533) **binary_expression** `pszName != NULL`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L533) **call_expression** `_ASSERTE(pszName != NULL)`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L534) **binary_expression** `m_eWriterState == WS_ATTRUBUTE`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L534) **binary_expression** `m_eWriterState == WS_TEXT`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L534) **binary_expression** `m_eWriterState == WS_TEXT \|\| m_eWriterState == WS_ATTRUBUTE`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L534) **call_expression** `_ASSERTE(m_eWriterState == WS_TEXT \|\| m_eWriterState == WS_ATTRUBUTE)`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L535) **binary_expression** `m_eWriterState != WS_ATTRUBUTE`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L535) **binary_expression** `m_eWriterState != WS_TEXT`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L535) **binary_expression** `m_eWriterState != WS_TEXT && m_eWriterState != WS_ATTRUBUTE`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L535) **if_statement** `if (m_eWriterState != WS_TEXT && m_eWriterState != WS_ATTRUBUTE)`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L536) **return_statement** `return FALSE;`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L537) **call_expression** `m_EncStream.WriteByte("<string>")`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L537) **if_statement** `if (! m_EncStream.WriteByte("<string>"))`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L537) **unary_expression** `! m_EncStream.WriteByte("<string>")`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L538) **return_statement** `return FALSE;`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L539) **call_expression** `m_EncStream.WriteUTF8Bin(pszName)`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L539) **if_statement** `if (! m_EncStream.WriteUTF8Bin(pszName))`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L539) **unary_expression** `! m_EncStream.WriteUTF8Bin(pszName)`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L540) **return_statement** `return FALSE;`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L541) **call_expression** `m_EncStream.WriteByte("<string>")`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L541) **if_statement** `if (! m_EncStream.WriteByte("<string>"))`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L541) **unary_expression** `! m_EncStream.WriteByte("<string>")`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L542) **return_statement** `return FALSE;`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L543) **return_statement** `return TRUE;`

### CXmlWriter::WriteEndDocument — [L549–565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L549-L565)

`BOOL CXmlWriter::WriteEndDocument(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L551) **call_expression** `FinalizeElement()`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L551) **if_statement** `if (! FinalizeElement())`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L551) **unary_expression** `! FinalizeElement()`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L552) **return_statement** `return FALSE;`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L553) **binary_expression** `m_eWriterState == WS_TEXT`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L553) **call_expression** `_ASSERTE(m_eWriterState == WS_TEXT)`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L554) **binary_expression** `m_eWriterState != WS_TEXT`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L554) **if_statement** `if (m_eWriterState != WS_TEXT)`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L555) **return_statement** `return FALSE;`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L556) **call_expression** `m_arrOpenElements.GetCount()`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L556) **init_declarator** `nNumElements = m_arrOpenElements.GetCount()`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L557) **binary_expression** `nNumElements > 0`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L557) **while_statement** `while (nNumElements > 0)`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L559) **call_expression** `WriteEndElement()`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L559) **if_statement** `if (! WriteEndElement())`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L559) **unary_expression** `! WriteEndElement()`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L560) **return_statement** `return FALSE;`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L561) **update_expression** `--nNumElements`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L563) **assignment_expression** `m_eWriterState = WS_NODATA`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L564) **return_statement** `return TRUE;`

### CXmlWriter::WriteRaw — [L571–580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L571-L580)

`BOOL CXmlWriter::WriteRaw(PCTSTR pszString)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L573) **binary_expression** `pszString != NULL`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L573) **call_expression** `_ASSERTE(pszString != NULL)`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L574) **binary_expression** `m_eWriterState != WS_NODATA`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L574) **call_expression** `_ASSERTE(m_eWriterState != WS_NODATA)`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L575) **binary_expression** `m_eWriterState == WS_NODATA`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L575) **if_statement** `if (m_eWriterState == WS_NODATA)`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L576) **return_statement** `return FALSE;`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L577) **call_expression** `m_EncStream.WriteUTF8Bin(pszString)`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L577) **if_statement** `if (! m_EncStream.WriteUTF8Bin(pszString))`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L577) **unary_expression** `! m_EncStream.WriteUTF8Bin(pszString)`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L578) **return_statement** `return FALSE;`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L579) **return_statement** `return TRUE;`

### CXmlWriter::WriteElementString — [L587–597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L587-L597)

`BOOL CXmlWriter::WriteElementString(PCTSTR pszLocalName, PCTSTR pszString)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L589) **binary_expression** `pszLocalName != NULL`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L589) **call_expression** `_ASSERTE(pszLocalName != NULL)`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L590) **call_expression** `WriteStartElement(pszLocalName)`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L590) **if_statement** `if (! WriteStartElement(pszLocalName))`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L590) **unary_expression** `! WriteStartElement(pszLocalName)`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L591) **return_statement** `return FALSE;`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L592) **binary_expression** `pszString && ! WriteString(pszString)`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L592) **call_expression** `WriteString(pszString)`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L592) **if_statement** `if (pszString && ! WriteString(pszString))`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L592) **unary_expression** `! WriteString(pszString)`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L593) **return_statement** `return FALSE;`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L594) **call_expression** `WriteEndElement()`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L594) **if_statement** `if (! WriteEndElement())`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L594) **unary_expression** `! WriteEndElement()`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L595) **return_statement** `return FALSE;`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L596) **return_statement** `return TRUE;`

### CXmlWriter::WriteAttributeString — [L604–614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L604-L614)

`BOOL CXmlWriter::WriteAttributeString(PCTSTR pszLocalName, PCTSTR pszString)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L606) **binary_expression** `pszLocalName != NULL`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L606) **call_expression** `_ASSERTE(pszLocalName != NULL)`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L607) **call_expression** `WriteStartAttribute(pszLocalName)`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L607) **if_statement** `if (! WriteStartAttribute(pszLocalName))`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L607) **unary_expression** `! WriteStartAttribute(pszLocalName)`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L608) **return_statement** `return FALSE;`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L609) **binary_expression** `pszString && ! WriteString(pszString)`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L609) **call_expression** `WriteString(pszString)`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L609) **if_statement** `if (pszString && ! WriteString(pszString))`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L609) **unary_expression** `! WriteString(pszString)`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L610) **return_statement** `return FALSE;`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L611) **call_expression** `WriteEndAttribute()`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L611) **if_statement** `if (! WriteEndAttribute())`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L611) **unary_expression** `! WriteEndAttribute()`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L612) **return_statement** `return FALSE;`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L613) **return_statement** `return TRUE;`

## Call-name cross-reference candidates
- [`AddItem`](../../symbols/34.md#sym-34951baf1d6c0f88f534cfbff9e2ddfd724dd1de): [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L328)
- [`BYTE`](../../symbols/1d.md#sym-1d7caa593761d5e9b3a933c7c28bf276e5fe0725): [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L175), [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L196)
- [`DeleteItem`](../../symbols/4e.md#sym-4eea6da3360241d8e505acf39de4f2f3cb2761f5): [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L350), [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L362)
- [`FinalizeElement`](../../symbols/af.md#sym-afe347399e5759b692378defe4086030dab7faab): [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L231), [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L317), [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L438), [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L466), [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L490), [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L551)
- [`GetCount`](../../symbols/81.md#sym-815299f7f5ebb4caa67d646212dcf8f0612c1862): [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L342), [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L426), [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L556)
- [`Reset`](../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223): [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L217)
- [`WriteAscii`](../../symbols/a5.md#sym-a5a2b81709cc493163e2b66dea8a7c956467a8b6): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L70), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L75), [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L80), [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L87), [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L100), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L114), [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L218), [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L267), [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L273), [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L280), [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L289), [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L298), [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L302), [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L353), [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L363), [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L385), [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L446), [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L454), [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L474), [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L478), [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L498), [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L502), [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L518)
- [`WriteByte`](../../symbols/49.md#sym-49e5dfd437195309bc8234a1bc98376f93470ae4): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L48), [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L50), [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L92), [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L105), [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L118), [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L177), [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L198), [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L203), [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L249), [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L277), [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L284), [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L293), [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L305), [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L324), [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L357), [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L381), [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L399), [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L427), [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L450), [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L522), [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L537), [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L541)
- [`WriteEndAttribute`](../../symbols/a1.md#sym-a1db638f946e0b3c03e24828912856a16de2be83): [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L611)
- [`WriteEndElement`](../../symbols/3a.md#sym-3aed512b555f95a8801c28e63fb305d2e717fc0b): [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L559), [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L594)
- [`WriteEscaped`](../../symbols/3e.md#sym-3ef0c1cf5ac06bfdcc7658f0ee93367b8dbcbcbe): [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L235), [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L237)
- [`WriteIndent`](../../symbols/af.md#sym-af86dcc80da7668c44980826d263ca68ab7f4e35): [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L414)
- [`WriteNewLine`](../../symbols/5a.md#sym-5aaec9bfd26404cf9373d3a2452aaf2125d17760): [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L412)
- [`WriteStartAttribute`](../../symbols/77.md#sym-77f3738cb94bede5ee2a0dde01d11bb8e672db78): [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L607)
- [`WriteStartElement`](../../symbols/b1.md#sym-b1170ede1dca4af4502ea11d7ffdb91f55eab2d0): [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L590)
- [`WriteString`](../../symbols/2f.md#sym-2fafa28d75b28a484b0d11704a5f73dc2a397a9b): [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L592), [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L609)
- [`WriteTagIndent`](../../symbols/0b.md#sym-0b93746e57705e5d9c71d0a517fbdbbfa63b84f2): [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L161), [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L322), [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L351), [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L444), [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L472), [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L496)
- [`WriteUTF8Bin`](../../symbols/dc.md#sym-dc5ff8ef8a9da4837cdd7b8a29f03a844da515d8): [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L123), [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L269), [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L275), [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L282), [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L291), [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L300), [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L326), [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L355), [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L383), [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L448), [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L452), [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L476), [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L500), [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L539), [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L577)
- [`WriteUTF8Hex`](../../symbols/12.md#sym-12bcedc68679ef9e1eeb28715eecd9db8652ef6b): [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L116), [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L520)
- [`_ASSERTE`](../../symbols/6a.md#sym-6ad00fc48b4947efa21f10cca3c49c9fdb7623ec): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L37), [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L38), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L63), [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L139), [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L140), [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L152), [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L176), [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L197), [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L214), [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L230), [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L233), [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L264), [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L279), [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L316), [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L319), [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L339), [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L343), [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L377), [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L378), [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L396), [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L425), [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L437), [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L440), [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L465), [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L468), [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L489), [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L492), [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L513), [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L533), [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L534), [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L553), [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L573), [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L574), [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L589), [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L606)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L65), [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L69), [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L74), [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L79), [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L84), [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L97), [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L517)
- [`countof`](../../symbols/44.md#sym-440d8c135a6f66375169fba52f86402e194928f3): [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L152), [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L176), [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L197)

## Lexical fallback (review macro or parser coverage)
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L35) `BOOL CXmlWriter::WriteBinHex(const BYTE* pBytes, DWORD dwNumBytes)`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L90) `else`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L103) `else`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L121) `else`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L137) `BOOL CXmlWriter::WriteBase64(const BYTE* pBytes, DWORD dwNumBytes)`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L238) `else`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp#L360) `else`
