# RanSource/BugTrap/XmlReader.cpp — part 1

[Back to file index](XmlReader.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1) `stdafx.h` — relative-exact: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L16) `XmlReader.h` — relative-exact: [RanSource/BugTrap/XmlReader.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L17) `BugTrapUtils.h` — relative-exact: [RanSource/BugTrap/BugTrapUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L18) `FileStream.h` — relative-exact: [RanSource/BugTrap/FileStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h)


## Types, fields, declarations, enumerators and macros
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L21-L22) **preproc_def** `#define new DEBUG_NEW`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L24) **declaration** `static const TCHAR g_pszXmlInternalError [] = _T("<string>");`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L25) **declaration** `static const TCHAR g_pszXmlInputError [] = _T("<string>");`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L26) **declaration** `static const TCHAR g_pszXmlErrorOutOfMemory [] = _T("<string>");`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L27) **declaration** `static const TCHAR g_pszXmlErrorInvalidClosingElement [] = _T("<string>");`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L28) **declaration** `static const TCHAR g_pszXmlErrorUnexpectedChars [] = _T("<string>");`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L29) **declaration** `static const TCHAR g_pszXmlErrorUnexpectedToken [] = _T("<string>");`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L30) **declaration** `static const TCHAR g_pszXmlErrorUnexpectedElement [] = _T("<string>");`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L31) **declaration** `static const TCHAR g_pszXmlErrorUnexpectedEndOfElement [] = _T("<string>");`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L32) **declaration** `static const TCHAR g_pszXmlErrorUnexpectedEndOfStream [] = _T("<string>");`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L33) **declaration** `static const TCHAR g_pszXmlErrorInvalidNumber [] = _T("<string>");`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L34) **declaration** `static const TCHAR g_pszXmlErrorUnuspportedUrlScheme [] = _T("<string>");`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L35) **declaration** `static const TCHAR g_pszXmlErrorInvalidUrl [] = _T("<string>");`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L36) **declaration** `static const TCHAR g_pszXmlErrorInvalidEntity [] = _T("<string>");`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L37) **declaration** `static const TCHAR g_pszXmlErrorCantOpenExternalResource [] = _T("<string>");`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L40) **declaration** `CHash<PCTSTR, TCHAR> CXmlReader::m_mapStdEntities;`
- [L45–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L45-L46) **preproc_def** `#define XML_TEXT_PARAM_POS 0`
- [L47–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L47-L48) **preproc_def** `#define XML_ELEMENT_PARAM_POS 1`
- [L49–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L49-L50) **preproc_def** `#define XML_PROCINSTR_PARAM_POS 2`
- [L51–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L51-L52) **preproc_def** `#define XML_COMMENT_PARAM_POS 3`
- [L53–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L53-L54) **preproc_def** `#define XML_CDATA_PARAM_POS 4`
- [L55–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L55-L56) **preproc_def** `#define XML_DOCTYPE_PARAM_POS 5`
- [L62–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L62-L63) **preproc_def** `#define DTD_TEXT_PARAM_POS 0`
- [L64–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L64-L65) **preproc_def** `#define DTD_END_PARAM_POS 1`
- [L66–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L66-L67) **preproc_def** `#define DTD_INVALID_TOKEN_PARAM_POS 2`
- [L68–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L68-L69) **preproc_def** `#define DTD_PROCINSTR_PARAM_POS 3`
- [L70–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L70-L71) **preproc_def** `#define DTD_COND_END_PARAM_POS 4`
- [L72–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L72-L73) **preproc_def** `#define DTD_COND_PARAM_POS 5`
- [L74–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L74-L75) **preproc_def** `#define DTD_COMMENT_PARAM_POS 6`
- [L76–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L76-L77) **preproc_def** `#define DTD_ENTITY_PARAM_POS 7`
- [L78–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L78-L79) **preproc_def** `#define DTD_ATTLIST_PARAM_POS 8`
- [L80–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L80-L81) **preproc_def** `#define DTD_ELEMENT_PARAM_POS 9`
- [L82–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L82-L83) **preproc_def** `#define DTD_NOTATION_PARAM_POS 10`


## Conditional compilation and directives
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L20) `#ifdef _DEBUG`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L21) `#define new DEBUG_NEW`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L22) `#endif`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L45) `#define XML_TEXT_PARAM_POS 0`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L47) `#define XML_ELEMENT_PARAM_POS 1`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L49) `#define XML_PROCINSTR_PARAM_POS 2`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L51) `#define XML_COMMENT_PARAM_POS 3`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L53) `#define XML_CDATA_PARAM_POS 4`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L55) `#define XML_DOCTYPE_PARAM_POS 5`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L62) `#define DTD_TEXT_PARAM_POS 0`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L64) `#define DTD_END_PARAM_POS 1`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L66) `#define DTD_INVALID_TOKEN_PARAM_POS 2`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L68) `#define DTD_PROCINSTR_PARAM_POS 3`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L70) `#define DTD_COND_END_PARAM_POS 4`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L72) `#define DTD_COND_PARAM_POS 5`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L74) `#define DTD_COMMENT_PARAM_POS 6`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L76) `#define DTD_ENTITY_PARAM_POS 7`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L78) `#define DTD_ATTLIST_PARAM_POS 8`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L80) `#define DTD_ELEMENT_PARAM_POS 9`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L82) `#define DTD_NOTATION_PARAM_POS 10`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L418) `#ifdef _UNICODE`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L420) `#else`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L422) `#endif`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L445) `#ifdef _UNICODE`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L447) `#else`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L449) `#endif`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L489) `#ifdef _UNICODE`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L491) `#else`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L493) `#endif`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L704) `#ifdef _UNICODE`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L706) `#else`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L708) `#endif`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L794) `#ifdef _UNICODE`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L796) `#else`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L800) `#endif`
- [L977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L977) `#ifdef _UNICODE`
- [L979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L979) `#else`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L981) `#endif`


## Function list
- [L91–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L91-L116) `CXmlReader::CXmlParser::CXmlParser(PARSER_TYPE eParserType, CXmlReader& rReader, CXmlInputStream& rXmlInputStream) : m_rReader(rReader), m_rXmlInputStream(rXmlInputStream)` → [`CXmlParser`](../../symbols/75.md#sym-75d8566a40b94274323dc209403a6e6980c065a5)
- [L118–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L118-L124) `void CXmlReader::CXmlParser::ApplyContentFilter(void)` → [`ApplyContentFilter`](../../symbols/6b.md#sym-6bfe033859d25fbff78e84633a6d272c9bb36649)
- [L126–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L126-L132) `CXmlReader::CXmlSearchParams::CXmlSearchParams(void)` → [`CXmlSearchParams`](../../symbols/00.md#sym-00bd7962e8030f4ec3ed7b6ea8dd888668b4dd65)
- [L139–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L139-L145) `CXmlReader::CXmlSearchParams::CXmlSearchParams(PCTSTR pszSequence, FNodeHandler pfnHandler, DWORD dwAdjacentMode)` → [`CXmlSearchParams`](../../symbols/00.md#sym-00bd7962e8030f4ec3ed7b6ea8dd888668b4dd65)
- [L151–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L151-L157) `void CXmlReader::CXmlSearchTable::SetSearchTable(CXmlSearchParams arrSearchParams[], size_t nNumParams)` → [`SetSearchTable`](../../symbols/ff.md#sym-ffb17cbc4dab5ef30a1d5ee02af8a05fa03aba7d)
- [L159–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L159-L165) `void CXmlReader::CXmlNode::Reset(void)` → [`Reset`](../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)
- [L170–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L170-L174) `CXmlReader::CXmlReader(void) : m_XmlParser(CXmlParser::PT_XML_DOCUMENT, *this, m_XmlInputStream)` → [`CXmlReader`](../../symbols/4a.md#sym-4a224c53c88b99bee0cf1bc1a5d1ec3941f205b0)
- [L179–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L179-L184) `CXmlReader::CXmlReader(CInputStream* pInputStream) : m_XmlParser(CXmlParser::PT_XML_DOCUMENT, *this, m_XmlInputStream)` → [`CXmlReader`](../../symbols/4a.md#sym-4a224c53c88b99bee0cf1bc1a5d1ec3941f205b0)
- [L189–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L189-L194) `CXmlReader::CXmlReader(PCTSTR pszUrl) : m_XmlParser(CXmlParser::PT_XML_DOCUMENT, *this, m_XmlInputStream)` → [`CXmlReader`](../../symbols/4a.md#sym-4a224c53c88b99bee0cf1bc1a5d1ec3941f205b0)
- [L198–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L198-L203) `void CXmlReader::Init(void)` → [`Init`](../../symbols/19.md#sym-19682bdb9185a5fa9d763d414d0443d3a0bc2456)
- [L205–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L205-L216) `void CXmlReader::ReleaseInputStream(void)` → [`ReleaseInputStream`](../../symbols/fd.md#sym-fd6b6c1af2b2d02f86c31d9986159204903da3bc)
- [L218–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L218-L229) `void CXmlReader::CXmlInputStream::InitBackBuffer(void)` → [`InitBackBuffer`](../../symbols/10.md#sym-104834211be2f55f640eafc6b2e98f724c83ad67)
- [L231–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L231-L241) `void CXmlReader::InitStdEntities(void)` → [`InitStdEntities`](../../symbols/03.md#sym-03f51b210d23a479b68ac7e794cac7c0de844fdd)
- [L243–250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L243-L250) `void CXmlReader::Close(void)` → [`Close`](../../symbols/bb.md#sym-bbfa773e5a63a5ea58c9b6207e608ca0120e592a)
- [L256–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L256-L268) `bool CXmlReader::Open(PCTSTR pszUrl)` → [`Open`](../../symbols/cf.md#sym-cf9b77061f7b3126b49d50a6fa68f7ca8c26b7a3)
- [L273–282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L273-L282) `void CXmlReader::SetInputStream(CInputStream* pInputStream)` → [`SetInputStream`](../../symbols/19.md#sym-19a487835f435e45f5699dbc07bc3efbb141faf4)
- [L288–293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L288-L293) `void CXmlReader::CXmlInputStream::SetInputStream(CCharInputStream* pInputStream)` → [`SetInputStream`](../../symbols/19.md#sym-19a487835f435e45f5699dbc07bc3efbb141faf4)
- [L301–403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L301-L403) `CXmlReader::XML_RESULT CXmlReader::CXmlParser::ProcessNode(CXmlNode& rXmlNode, CXmlSearchTable& rSearchTable, PVOID pParam)` → [`ProcessNode`](../../symbols/3e.md#sym-3ea352305fc0a15cbb33360ea7ef86e09e6af73f)
- [L409–428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L409-L428) `size_t CXmlReader::CXmlParser::ReadNonSpaceChar(TCHAR arrChar[2])` → [`ReadNonSpaceChar`](../../symbols/96.md#sym-9681b290ca34e0c53d39c9e78b9fde49387857d7)
- [L434–465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L434-L465) `CXmlReader::XML_RESULT CXmlReader::CXmlParser::SkipSpaces(bool bRequired)` → [`SkipSpaces`](../../symbols/f3.md#sym-f3e7fedd4b79ac373c0b0bd5186d6b509f217ee4)
- [L471–478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L471-L478) `bool CXmlReader::CXmlInputStream::ReadCharFromBackBuffer(TCHAR& chValue)` → [`ReadCharFromBackBuffer`](../../symbols/45.md#sym-45b3519147a72e96e75e0d062c7e7746d6d34614)
- [L484–512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L484-L512) `size_t CXmlReader::CXmlInputStream::ReadChar(TCHAR arrChar[2])` → [`ReadChar`](../../symbols/b3.md#sym-b388ce9346f4326e102ae388cf56e5caf25bbfc1)
- [L519–532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L519-L532) `size_t CXmlReader::CXmlParser::ReadChar(TCHAR arrChar[2], bool bRequired)` → [`ReadChar`](../../symbols/b3.md#sym-b388ce9346f4326e102ae388cf56e5caf25bbfc1)
- [L538–554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L538-L554) `void CXmlReader::CXmlInputStream::PrepareBackBuffer(size_t nNumChars)` → [`PrepareBackBuffer`](../../symbols/60.md#sym-60ec7c484cc7270eec28770738e2d0847b0a5da9)
- [L561–569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L561-L569) `CXmlReader::XML_RESULT CXmlReader::CXmlParser::XmlTextHandler(CXmlNode& rXmlNode, PVOID /*pParam*/)` → [`XmlTextHandler`](../../symbols/1f.md#sym-1fc4a404e1aa5870d0f5a08b40f326cd09c72785)
- [L576–580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L576-L580) `CXmlReader::XML_RESULT CXmlReader::CXmlParser::InvalidTokenHandler(CXmlNode& /*rXmlNode*/, PVOID /*pParam*/)` → [`InvalidTokenHandler`](../../symbols/1b.md#sym-1b343b6d6d452a966810daa3d1519b41497293d1)
- [L587–591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L587-L591) `CXmlReader::XML_RESULT CXmlReader::CXmlParser::DtdTextHandler(CXmlNode& rXmlNode, PVOID /*pParam*/)` → [`DtdTextHandler`](../../symbols/5e.md#sym-5eebf5e62d2bf9cc1b68e01cdf7fd7711c58a125)
- [L596–608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L596-L608) `TCHAR CXmlReader::CXmlParser::GetEntityChar(void) const` → [`GetEntityChar`](../../symbols/ad.md#sym-ad2f9999c100cd0b6703b25686ee01343d65fe75)
- [L613–625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L613-L625) `const CHash<CStrStream, CStrStream>* CXmlReader::CXmlParser::GetEntities(void) const` → [`GetEntities`](../../symbols/cf.md#sym-cf1ae4529dc533023eae21d2b1350aa955f1bd83)
- [L630–642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L630-L642) `CHash<CStrStream, CStrStream>* CXmlReader::CXmlParser::GetEntities(void)` → [`GetEntities`](../../symbols/cf.md#sym-cf1ae4529dc533023eae21d2b1350aa955f1bd83)
- [L650–742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L650-L742) `CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadTextEx(CStrStream* pOutputStream, PCTSTR pszTerminators, bool bInAttribute)` → [`ReadTextEx`](../../symbols/83.md#sym-83eff0b17e1116a1635b4f5cdad8461625183ee8)
- [L748–803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L748-L803) `CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadNumericEntity(size_t& nValueLength)` → [`ReadNumericEntity`](../../symbols/a5.md#sym-a5802d599cc282be00da9a919ceb3deddf2a4016)
- [L809–844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L809-L844) `CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadNamedEntity(size_t& nValueLength)` → [`ReadNamedEntity`](../../symbols/de.md#sym-de0b34aa03bb0907f4eba361990cfdc424bf9aa2)
- [L850–866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L850-L866) `CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadEntity(size_t& nValueLength)` → [`ReadEntity`](../../symbols/ce.md#sym-cea1e310a750e893522d8113351bffa4fd96dc4d)
- [L872–892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L872-L892) `CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadDecNumber(DWORD& dwNumber)` → [`ReadDecNumber`](../../symbols/33.md#sym-339895d264b8f3d6feaa920abb92bd880b7448dd)
- [L898–928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L898-L928) `CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadHexNumber(DWORD& dwNumber)` → [`ReadHexNumber`](../../symbols/c5.md#sym-c55ac21d3b584cbae3c4a37a1efe0f26b2a57be1)
- [L935–960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L935-L960) `CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadUntilEx(CStrStream* pOutputStream, PCTSTR pszTerminator)` → [`ReadUntilEx`](../../symbols/21.md#sym-21bcbb2a9a775d0e0093e06f75cb1cf2b98b4033)
- [L966–1002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L966-L1002) `CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadNameEx(CStrStream* pOutputStream)` → [`ReadNameEx`](../../symbols/48.md#sym-4868768d2c1434f1b943613445ab80fff35488be)
- [L1008–1018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1008-L1018) `PCTSTR CXmlReader::CAttributesList::CaselessGetAt(PCTSTR pszName) const` → [`CaselessGetAt`](../../symbols/da.md#sym-da04fd63decd45898d2d6a8f45e72cf9f4863106)
- [L1025–1209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1025-L1209) `CXmlReader::XML_RESULT CXmlReader::CXmlParser::TagHandler(CXmlNode& rXmlNode, TAG_TYPE eTagType)` → [`TagHandler`](../../symbols/49.md#sym-49a4b9c340203ed53b3138e5bfed1c70f48a0163)
- [L1215–1245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1215-L1245) `CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadStringEx(CStrStream* pOutputStream)` → [`ReadStringEx`](../../symbols/5a.md#sym-5a22de300565d0bc3680d222bfe33d2f8932874e)
- [L1252–1281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1252-L1281) `CXmlReader::XML_RESULT CXmlReader::CXmlParser::CommentHandler(CXmlNode& rXmlNode, PVOID /*pParam*/)` → [`CommentHandler`](../../symbols/ab.md#sym-ab4c6bbc5abc781008de78f0eea3367c265ce552)
- [L1288–1312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1288-L1312) `CXmlReader::XML_RESULT CXmlReader::CXmlParser::XmlCDataHandler(CXmlNode& rXmlNode, PVOID /*pParam*/)` → [`XmlCDataHandler`](../../symbols/9e.md#sym-9e6be5ae335db2c7a8919ef5fa9146daffec5fa1)
- [L1318–1364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1318-L1364) `CInputStream* CXmlReader::CXmlParser::CreateInputStream(PCTSTR pszUrl)` → [`CreateInputStream`](../../symbols/ee.md#sym-ee76a79bb8a29bf97036095f76a48dc71251815e)
- [L1370–1388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1370-L1388) `CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadExternalName(CStrStream& rExternalName)` → [`ReadExternalName`](../../symbols/9c.md#sym-9c1ec14d8d1c4dc39802c184295bbd4db0a0de0b)
- [L1395–1469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1395-L1469) `CXmlReader::XML_RESULT CXmlReader::CXmlParser::DocTypeHandler(CXmlNode& /*rXmlNode*/, PVOID /*pParam*/)` → [`DocTypeHandler`](../../symbols/de.md#sym-ded60479510cbdba20506bd532d3fb8110d052d1)
- [L1476–1596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1476-L1596) `CXmlReader::XML_RESULT CXmlReader::CXmlParser::DtdEntityHandler(CXmlNode& /*rXmlNode*/, PVOID pParam)` → [`DtdEntityHandler`](../../symbols/62.md#sym-623fe545baa74f6af69e682d2482566a45959338)
- [L1603–1669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1603-L1669) `CXmlReader::XML_RESULT CXmlReader::CXmlParser::DtdCondtionHandler(CXmlNode& /*rXmlNode*/, PVOID pParam)` → [`DtdCondtionHandler`](../../symbols/d0.md#sym-d0683960bc055f5b69a737fe00e3d3b34a730905)
- [L1676–1684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1676-L1684) `CXmlReader::XML_RESULT CXmlReader::CXmlParser::DtdCondtionEndHandler(CXmlNode& /*rXmlNode*/, PVOID /*pParam*/)` → [`DtdCondtionEndHandler`](../../symbols/55.md#sym-554015b6708261d762baa8994062f1617ca6d92d)
- [L1691–1699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1691-L1699) `CXmlReader::XML_RESULT CXmlReader::CXmlParser::DtdEndHandler(CXmlNode& /*rXmlNode*/, PVOID /*pParam*/)` → [`DtdEndHandler`](../../symbols/05.md#sym-05c5beede960d647b864392ee27f4affa2eae72c)
- [L1706–1719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1706-L1719) `CXmlReader::XML_RESULT CXmlReader::CXmlParser::DtdDeclarationHandler(CXmlNode& /*rXmlNode*/, PVOID /*pParam*/)` → [`DtdDeclarationHandler`](../../symbols/96.md#sym-965c1558ebc2ba7498680f71721490b7756ef9ab)
- [L1727–1764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1727-L1764) `CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadNextNode(CXmlNode& rXmlNode, CXmlSearchTable& rSearchTable, PVOID pParam)` → [`ReadNextNode`](../../symbols/a9.md#sym-a9fece72d87e7e35bcdec5edfe3bbf569bada70d)
- [L1770–1785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1770-L1785) `CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadDtdNodes(bool bProcessingEnabled)` → [`ReadDtdNodes`](../../symbols/11.md#sym-11c810a85cd11e80944f68a5c62d0605e4684563)
- [L1792–1821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1792-L1821) `int CXmlReader::GotoNextElement(CXmlNode& rXmlNode, DWORD dwGotoFlags)` → [`GotoNextElement`](../../symbols/54.md#sym-54ccfe9e51e30220a241526e5b3db99cf3c682ca)
- [L1827–1859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1827-L1859) `int CXmlReader::GotoNextElementEnd(CXmlNode& rXmlNode, DWORD dwGotoFlags)` → [`GotoNextElementEnd`](../../symbols/ce.md#sym-cebd857aafd45c666d8ab88b662d03c9fb66ccdd)
- [L1867–1883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1867-L1883) `int CXmlReader::GotoNextElement(PCTSTR pszName, CXmlNode& rXmlNode, DWORD dwGotoFlags)` → [`GotoNextElement`](../../symbols/54.md#sym-54ccfe9e51e30220a241526e5b3db99cf3c682ca)
- [L1891–1940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1891-L1940) `int CXmlReader::GotoElement(PCTSTR pszName, CXmlNode& rXmlNode, DWORD dwGotoFlags)` → [`GotoElement`](../../symbols/19.md#sym-19659e11649f138404b307c0af114bd2fb2b6c09)
- [L1947–1979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1947-L1979) `int CXmlReader::GotoText(CXmlNode& rXmlNode, DWORD dwGotoFlags)` → [`GotoText`](../../symbols/58.md#sym-5866a631dc4b6835cb5fb59fc4d08109c948c117)


### CXmlReader::CXmlParser::CXmlParser — [L91–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L91-L116)

`CXmlReader::CXmlParser::CXmlParser(PARSER_TYPE eParserType, CXmlReader& rReader, CXmlInputStream& rXmlInputStream) : m_rReader(rReader), m_rXmlInputStream(rXmlInputStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L94) **assignment_expression** `m_pszErrorMessage = NULL`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L95) **binary_expression** `eParserType == PT_DTD_DOCUMENT`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L95) **if_statement** `if (eParserType == PT_DTD_DOCUMENT)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L97) **assignment_expression** `m_eParserState = PS_DTD_UNDEFINED`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L101) **binary_expression** `eParserType == PT_XML_DOCUMENT`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L101) **call_expression** `_ASSERTE(eParserType == PT_XML_DOCUMENT)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L102) **assignment_expression** `m_eParserState = PS_XML_UNDEFINED`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L104) **assignment_expression** `m_nNumEntries = 0`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L105) **assignment_expression** `m_arrXmlSearchParams = new CXmlSearchParams[countof(m_arrInitialXmlSearchParams)]`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L105) **call_expression** `countof(m_arrInitialXmlSearchParams)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L105) **new_expression** `new CXmlSearchParams[countof(m_arrInitialXmlSearchParams)]`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L106) **assignment_expression** `m_arrDtdSearchParams = new CXmlSearchParams[countof(m_arrInitialDtdSearchParams)]`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L106) **call_expression** `countof(m_arrInitialDtdSearchParams)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L106) **new_expression** `new CXmlSearchParams[countof(m_arrInitialDtdSearchParams)]`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L107) **binary_expression** `m_arrDtdSearchParams == NULL`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L107) **binary_expression** `m_arrXmlSearchParams == NULL`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L107) **binary_expression** `m_arrXmlSearchParams == NULL \|\| m_arrDtdSearchParams == NULL`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L107) **if_statement** `if (m_arrXmlSearchParams == NULL \|\| m_arrDtdSearchParams == NULL)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L109) **call_expression** `DeleteSearchTables()`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L110) **call_expression** `RaiseException(STATUS_NO_MEMORY, 0, 0, NULL)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L112) **call_expression** `CopyMemory(m_arrXmlSearchParams, m_arrInitialXmlSearchParams, sizeof(m_arrInitialXmlSearchParams))`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L112) **sizeof_expression** `sizeof(m_arrInitialXmlSearchParams)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L113) **call_expression** `CopyMemory(m_arrDtdSearchParams, m_arrInitialDtdSearchParams, sizeof(m_arrInitialDtdSearchParams))`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L113) **sizeof_expression** `sizeof(m_arrInitialDtdSearchParams)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L114) **call_expression** `countof(m_arrInitialXmlSearchParams)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L114) **call_expression** `m_XmlSearchTable.SetSearchTable(m_arrXmlSearchParams, countof(m_arrInitialXmlSearchParams))`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L115) **call_expression** `countof(m_arrInitialDtdSearchParams)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L115) **call_expression** `m_DtdSearchTable.SetSearchTable(m_arrDtdSearchParams, countof(m_arrInitialDtdSearchParams))`


### CXmlReader::CXmlParser::ApplyContentFilter — [L118–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L118-L124)

`void CXmlReader::CXmlParser::ApplyContentFilter(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L121) **assignment_expression** `eTextAdjacentMode = (m_rReader.m_dwContentFilter & XCF_CDATA) != 0 ? AM_TEXT : AM_NONE`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L121) **binary_expression** `(m_rReader.m_dwContentFilter & XCF_CDATA) != 0`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L121) **binary_expression** `m_rReader.m_dwContentFilter & XCF_CDATA`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L121) **conditional_expression** `(m_rReader.m_dwContentFilter & XCF_CDATA) != 0 ? AM_TEXT : AM_NONE`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L122) **assignment_expression** `m_arrXmlSearchParams[XML_TEXT_PARAM_POS].m_dwAdjacentMode = eTextAdjacentMode`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L123) **assignment_expression** `m_arrXmlSearchParams[XML_CDATA_PARAM_POS].m_dwAdjacentMode = eTextAdjacentMode`


### CXmlReader::CXmlSearchParams::CXmlSearchParams — [L126–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L126-L132)

`CXmlReader::CXmlSearchParams::CXmlSearchParams(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L128) **assignment_expression** `m_pszSequence = NULL`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L129) **assignment_expression** `m_pfnHandler = NULL`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L130) **assignment_expression** `m_dwAdjacentMode = AM_NONE`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L131) **assignment_expression** `m_bActive = true`


### CXmlReader::CXmlSearchParams::CXmlSearchParams — [L139–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L139-L145)

`CXmlReader::CXmlSearchParams::CXmlSearchParams(PCTSTR pszSequence, FNodeHandler pfnHandler, DWORD dwAdjacentMode)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L141) **assignment_expression** `m_pszSequence = pszSequence`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L142) **assignment_expression** `m_pfnHandler = pfnHandler`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L143) **assignment_expression** `m_dwAdjacentMode = dwAdjacentMode`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L144) **assignment_expression** `m_bActive = true`


### CXmlReader::CXmlSearchTable::SetSearchTable — [L151–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L151-L157)

`void CXmlReader::CXmlSearchTable::SetSearchTable(CXmlSearchParams arrSearchParams[], size_t nNumParams)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L153) **assignment_expression** `m_pfnPrefetchedHandler = NULL`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L154) **assignment_expression** `m_dwAdjacentMode = AM_NONE`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L155) **assignment_expression** `m_arrSearchParams = arrSearchParams`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L156) **assignment_expression** `m_nNumParams = nNumParams`


### CXmlReader::CXmlNode::Reset — [L159–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L159-L165)

`void CXmlReader::CXmlNode::Reset(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L161) **assignment_expression** `m_eNodeType = XNT_UNDEFINED`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L162) **call_expression** `m_strNodeName.Reset()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L163) **call_expression** `m_strNodeValue.Reset()`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L164) **call_expression** `m_mapAttributes.DeleteAll()`


### CXmlReader::CXmlReader — [L170–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L170-L174)

`CXmlReader::CXmlReader(void) : m_XmlParser(CXmlParser::PT_XML_DOCUMENT, *this, m_XmlInputStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L173) **call_expression** `Init()`


### CXmlReader::CXmlReader — [L179–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L179-L184)

`CXmlReader::CXmlReader(CInputStream* pInputStream) : m_XmlParser(CXmlParser::PT_XML_DOCUMENT, *this, m_XmlInputStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L182) **call_expression** `Init()`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L183) **call_expression** `SetInputStream(pInputStream)`


### CXmlReader::CXmlReader — [L189–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L189-L194)

`CXmlReader::CXmlReader(PCTSTR pszUrl) : m_XmlParser(CXmlParser::PT_XML_DOCUMENT, *this, m_XmlInputStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L192) **call_expression** `Init()`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L193) **call_expression** `Open(pszUrl)`


### CXmlReader::Init — [L198–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L198-L203)

`void CXmlReader::Init(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L200) **call_expression** `InitStdEntities()`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L201) **assignment_expression** `m_bReleaseInputStream = false`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L202) **call_expression** `SetContentFilter(XCF_ALL)`


### CXmlReader::ReleaseInputStream — [L205–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L205-L216)

`void CXmlReader::ReleaseInputStream(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L207) **if_statement** `if (m_bReleaseInputStream)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L209) **call_expression** `m_DecStream.GetInputStream()`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L209) **init_declarator** `* pInputStream = m_DecStream.GetInputStream()`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L210) **call_expression** `m_DecStream.SetInputStream(NULL)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L211) **call_expression** `m_XmlInputStream.SetInputStream(NULL)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L212) **delete_expression** `delete pInputStream`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L213) **assignment_expression** `pInputStream = NULL`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L214) **assignment_expression** `m_bReleaseInputStream = false`


### CXmlReader::CXmlInputStream::InitBackBuffer — [L218–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L218-L229)

`void CXmlReader::CXmlInputStream::InitBackBuffer(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L220) **assignment_expression** `m_nBackBufferSize = 32`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L221) **assignment_expression** `m_nBackBufferReadPos = 0`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L222) **assignment_expression** `m_nBackBufferWritePos = 0`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L223) **assignment_expression** `m_pBackBuffer = new TCHAR[m_nBackBufferSize]`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L223) **new_expression** `new TCHAR[m_nBackBufferSize]`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L224) **binary_expression** `m_pBackBuffer == NULL`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L224) **if_statement** `if (m_pBackBuffer == NULL)`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L226) **assignment_expression** `m_nBackBufferSize = 0`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L227) **call_expression** `RaiseException(STATUS_NO_MEMORY, 0, 0, NULL)`


### CXmlReader::InitStdEntities — [L231–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L231-L241)

`void CXmlReader::InitStdEntities(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L233) **call_expression** `m_mapStdEntities.IsEmpty()`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L233) **if_statement** `if (m_mapStdEntities.IsEmpty())`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L235) **call_expression** `_T("<string>")`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L235) **call_expression** `m_mapStdEntities.SetAt(_T("<string>"), _T("<string>"))`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L236) **call_expression** `_T("<string>")`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L236) **call_expression** `m_mapStdEntities.SetAt(_T("<string>"), _T("<string>"))`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L237) **call_expression** `_T("<string>")`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L237) **call_expression** `m_mapStdEntities.SetAt(_T("<string>"), _T("<string>"))`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L238) **call_expression** `_T("<string>")`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L238) **call_expression** `m_mapStdEntities.SetAt(_T("<string>"), _T("<string>"))`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L239) **call_expression** `_T("<string>")`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L239) **call_expression** `m_mapStdEntities.SetAt(_T("<string>"), _T("<string>"))`


### CXmlReader::Close — [L243–250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L243-L250)

`void CXmlReader::Close(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L245) **call_expression** `ReleaseInputStream()`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L246) **assignment_expression** `m_pszErrorMessage = NULL`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L247) **call_expression** `m_mapXmlEntities.DeleteAll()`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L248) **call_expression** `m_mapDtdEntities.DeleteAll()`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L249) **call_expression** `m_arrOpenElements.DeleteAll()`


### CXmlReader::Open — [L256–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L256-L268)

`bool CXmlReader::Open(PCTSTR pszUrl)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L258) **call_expression** `m_XmlParser.CreateInputStream(pszUrl)`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L258) **init_declarator** `* pInputStream = m_XmlParser.CreateInputStream(pszUrl)`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L259) **binary_expression** `pInputStream == NULL`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L259) **if_statement** `if (pInputStream == NULL)`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L261) **assignment_expression** `m_pszErrorMessage = m_XmlParser.GetErrorMessage()`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L261) **call_expression** `m_XmlParser.GetErrorMessage()`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L262) **return_statement** `return false;`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L264) **call_expression** `SetInputStream(pInputStream)`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L265) **assignment_expression** `m_bReleaseInputStream = true`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L266) **assignment_expression** `m_pszErrorMessage = NULL`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L267) **return_statement** `return true;`


### CXmlReader::SetInputStream — [L273–282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L273-L282)

`void CXmlReader::SetInputStream(CInputStream* pInputStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L275) **call_expression** `Close()`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L276) **binary_expression** `pInputStream != NULL`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L276) **if_statement** `if (pInputStream != NULL)`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L278) **call_expression** `m_DecStream.SetInputStream(pInputStream)`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L279) **call_expression** `m_DecStream.CheckEncoding(TXTENC_UTF8)`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L280) **call_expression** `m_XmlInputStream.SetInputStream(&m_DecStream)`


### CXmlReader::CXmlInputStream::SetInputStream — [L288–293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L288-L293)

`void CXmlReader::CXmlInputStream::SetInputStream(CCharInputStream* pInputStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L290) **assignment_expression** `m_pInputStream = pInputStream`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L291) **assignment_expression** `m_nBackBufferReadPos = 0`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L292) **assignment_expression** `m_nBackBufferWritePos = 0`


### CXmlReader::CXmlParser::ProcessNode — [L301–403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L301-L403)

`CXmlReader::XML_RESULT CXmlReader::CXmlParser::ProcessNode(CXmlNode& rXmlNode, CXmlSearchTable& rSearchTable, PVOID pParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L303) **binary_expression** `rSearchTable.m_pfnPrefetchedHandler != NULL`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L303) **if_statement** `if (rSearchTable.m_pfnPrefetchedHandler != NULL)`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L305) **call_expression** `rXmlNode.Reset()`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L306) **init_declarator** `pfnHandler = rSearchTable.m_pfnPrefetchedHandler`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L307) **assignment_expression** `rSearchTable.m_pfnPrefetchedHandler = NULL`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L308) **call_expression** `(this->*pfnHandler)(rXmlNode, pParam)`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L308) **return_statement** `return (this->*pfnHandler)(rXmlNode, pParam);`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L310) **init_declarator** `* arrSearchParams = rSearchTable.m_arrSearchParams`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L311) **init_declarator** `nNumParams = rSearchTable.m_nNumParams`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L312) **binary_expression** `nParamNum < nNumParams`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L312) **for_statement** `for (size_t nParamNum = 0; nParamNum < nNumParams; ++nParamNum)`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L312) **init_declarator** `nParamNum = 0`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L312) **update_expression** `++nParamNum`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L313) **assignment_expression** `arrSearchParams[nParamNum].m_bActive = true`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L314) **init_declarator** `nSequencePos = 0`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L315) **init_declarator** `nDefaultParamNum = MAXSIZE_T`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L316) **init_declarator** `nDefaultSequenceLength = 0`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L317) **init_declarator** `nLongestParamNum = MAXSIZE_T`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L318) **init_declarator** `nLongestSequenceLength = 0`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L319) **for_statement** `for (;;)`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L322) **call_expression** `ReadChar(arrChar, false)`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L322) **init_declarator** `nCharSize = ReadChar(arrChar, false)`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L323) **binary_expression** `nCharSize == MAXSIZE_T`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L323) **if_statement** `if (nCharSize == MAXSIZE_T)`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L324) **return_statement** `return XMLR_ERROR;`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L325) **binary_expression** `nCharSize == 0`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L325) **if_statement** `if (nCharSize == 0)`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L327) **binary_expression** `nSequencePos == 0`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L327) **binary_expression** `nSequencePos == 0 && IsEndOfDocument()`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L327) **call_expression** `IsEndOfDocument()`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L327) **if_statement** `if (nSequencePos == 0 && IsEndOfDocument())`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L328) **return_statement** `return XMLR_EOF;`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L329) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedEndOfStream`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L330) **return_statement** `return XMLR_ERROR;`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L332) **init_declarator** `bNotEmptyCriteria = false`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L333) **binary_expression** `nParamNum < nNumParams`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L333) **for_statement** `for (size_t nParamNum = 0; nParamNum < nNumParams; ++nParamNum)`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L333) **init_declarator** `nParamNum = 0`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L333) **update_expression** `++nParamNum`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L335) **binary_expression** `arrSearchParams + nParamNum`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L335) **init_declarator** `* pSearchParams = arrSearchParams + nParamNum`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L336) **if_statement** `if (pSearchParams->m_bActive)`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L338) **binary_expression** `pSearchParams->m_pszSequence[nSequencePos] == *arrChar`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L338) **if_statement** `if (pSearchParams->m_pszSequence[nSequencePos] == *arrChar)`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L340) **binary_expression** `nCharSize == 1`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L340) **call_expression** `_ASSERTE(nCharSize == 1)`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L341) **assignment_expression** `bNotEmptyCriteria = true`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L342) **assignment_expression** `nLongestParamNum = nParamNum`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L343) **assignment_expression** `nLongestSequenceLength = nSequencePos`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L347) **assignment_expression** `pSearchParams->m_bActive = false`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L348) **binary_expression** `pSearchParams->m_pszSequence[nSequencePos] == _T("<string>")`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L348) **call_expression** `_T("<string>")`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L348) **if_statement** `if (pSearchParams->m_pszSequence[nSequencePos] == _T("<string>"))`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L350) **assignment_expression** `nDefaultParamNum = nParamNum`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L351) **assignment_expression** `nDefaultSequenceLength = nSequencePos`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L356) **if_statement** `if (! bNotEmptyCriteria)`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L356) **unary_expression** `! bNotEmptyCriteria`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L358) **binary_expression** `nLongestParamNum != MAXSIZE_T`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L358) **if_statement** `if (nLongestParamNum != MAXSIZE_T)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L360) **binary_expression** `1 + nLongestSequenceLength`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L360) **binary_expression** `1 + nLongestSequenceLength - nDefaultSequenceLength`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L360) **init_declarator** `nRestoreLength = 1 + nLongestSequenceLength - nDefaultSequenceLength`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L361) **binary_expression** `arrSearchParams + nLongestParamNum`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L361) **init_declarator** `* pSearchParams = arrSearchParams + nLongestParamNum`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L362) **binary_expression** `nRestoreLength + nCharSize`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L362) **call_expression** `PrepareBackBuffer(nRestoreLength + nCharSize)`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L363) **call_expression** `UnsafePutCharBack(arrChar, nCharSize)`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L364) **binary_expression** `pSearchParams->m_pszSequence + nDefaultSequenceLength`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L364) **call_expression** `UnsafePutCharsBack(pSearchParams->m_pszSequence + nDefaultSequenceLength, nRestoreLength)`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L367) **call_expression** `PutCharBack(arrChar, nCharSize)`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L368) **binary_expression** `nDefaultParamNum != MAXSIZE_T`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L368) **if_statement** `if (nDefaultParamNum != MAXSIZE_T)`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L370) **binary_expression** `arrSearchParams + nDefaultParamNum`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L370) **init_declarator** `* pSearchParams = arrSearchParams + nDefaultParamNum`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L371) **init_declarator** `pfnHandler = pSearchParams->m_pfnHandler`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L372) **binary_expression** `pfnHandler != NULL`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L372) **call_expression** `_ASSERTE(pfnHandler != NULL)`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L373) **init_declarator** `dwAdjacentMode = pSearchParams->m_dwAdjacentMode`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L374) **binary_expression** `rSearchTable.m_dwAdjacentMode == AM_NONE`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L374) **if_statement** `if (rSearchTable.m_dwAdjacentMode == AM_NONE)`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L376) **call_expression** `rXmlNode.Reset()`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L377) **assignment_expression** `rSearchTable.m_dwAdjacentMode = dwAdjacentMode`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L378) **call_expression** `(this->*pfnHandler)(rXmlNode, pParam)`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L378) **return_statement** `return (this->*pfnHandler)(rXmlNode, pParam);`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L382) **binary_expression** `(rSearchTable.m_dwAdjacentMode & dwAdjacentMode) != 0`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L382) **binary_expression** `rSearchTable.m_dwAdjacentMode & dwAdjacentMode`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L382) **if_statement** `if ((rSearchTable.m_dwAdjacentMode & dwAdjacentMode) != 0)`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L384) **call_expression** `(this->*pfnHandler)(rXmlNode, pParam)`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L384) **return_statement** `return (this->*pfnHandler)(rXmlNode, pParam);`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L388) **assignment_expression** `rSearchTable.m_pfnPrefetchedHandler = pfnHandler`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L389) **assignment_expression** `rSearchTable.m_dwAdjacentMode = dwAdjacentMode`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L390) **return_statement** `return XMLR_EOS;`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L397) **update_expression** `++nSequencePos`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L398) **continue_statement** `continue;`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L400) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedChars`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L401) **return_statement** `return XMLR_ERROR;`


### CXmlReader::CXmlParser::ReadNonSpaceChar — [L409–428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L409-L428)

`size_t CXmlReader::CXmlParser::ReadNonSpaceChar(TCHAR arrChar[2])`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L411) **for_statement** `for (;;)`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L413) **call_expression** `ReadChar(arrChar, true)`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L413) **init_declarator** `nCharSize = ReadChar(arrChar, true)`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L414) **binary_expression** `nCharSize != MAXSIZE_T`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L414) **binary_expression** `nCharSize > 0`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L414) **binary_expression** `nCharSize > 0 && nCharSize != MAXSIZE_T`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L414) **if_statement** `if (nCharSize > 0 && nCharSize != MAXSIZE_T)`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L416) **binary_expression** `nCharSize < 2`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L416) **call_expression** `_ASSERTE(nCharSize < 2)`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L419) **call_expression** `GetStringTypeW(CT_CTYPE1, arrChar, (int)nCharSize, arrCharType)`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L419) **cast_expression** `(int)nCharSize`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L421) **call_expression** `GetStringTypeA(LOCALE_USER_DEFAULT, CT_CTYPE1, arrChar, (int)nCharSize, arrCharType)`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L421) **cast_expression** `(int)nCharSize`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L423) **binary_expression** `*arrCharType & C1_SPACE`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L423) **if_statement** `if (*arrCharType & C1_SPACE)`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L424) **continue_statement** `continue;`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L426) **return_statement** `return nCharSize;`


### CXmlReader::CXmlParser::SkipSpaces — [L434–465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L434-L465)

`CXmlReader::XML_RESULT CXmlReader::CXmlParser::SkipSpaces(bool bRequired)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L436) **init_declarator** `bEmpty = true`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L437) **for_statement** `for (;;)`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L440) **call_expression** `ReadChar(arrChar, true)`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L440) **init_declarator** `nCharSize = ReadChar(arrChar, true)`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L441) **binary_expression** `nCharSize == 0`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L441) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L441) **binary_expression** `nCharSize == MAXSIZE_T`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L441) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L442) **return_statement** `return XMLR_ERROR;`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L443) **binary_expression** `nCharSize < 2`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L443) **call_expression** `_ASSERTE(nCharSize < 2)`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L446) **call_expression** `GetStringTypeW(CT_CTYPE1, arrChar, (int)nCharSize, arrCharType)`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L446) **cast_expression** `(int)nCharSize`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L448) **call_expression** `GetStringTypeA(LOCALE_USER_DEFAULT, CT_CTYPE1, arrChar, (int)nCharSize, arrCharType)`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L448) **cast_expression** `(int)nCharSize`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L450) **binary_expression** `(*arrCharType & C1_SPACE) == 0`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L450) **binary_expression** `*arrCharType & C1_SPACE`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L450) **if_statement** `if ((*arrCharType & C1_SPACE) == 0)`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L452) **binary_expression** `bEmpty && bRequired`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L452) **if_statement** `if (bEmpty && bRequired)`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L454) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedChars`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L455) **return_statement** `return XMLR_ERROR;`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L459) **call_expression** `PutCharBack(arrChar, nCharSize)`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L460) **return_statement** `return XMLR_CONTINUE;`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L463) **assignment_expression** `bEmpty = false`


### CXmlReader::CXmlInputStream::ReadCharFromBackBuffer — [L471–478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L471-L478)

`bool CXmlReader::CXmlInputStream::ReadCharFromBackBuffer(TCHAR& chValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L473) **call_expression** `IsBackBufferEmpty()`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L473) **if_statement** `if (IsBackBufferEmpty())`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L474) **return_statement** `return false;`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L475) **assignment_expression** `chValue = m_pBackBuffer[m_nBackBufferReadPos]`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L476) **assignment_expression** `m_nBackBufferReadPos = (m_nBackBufferReadPos + 1) % m_nBackBufferSize`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L476) **binary_expression** `(m_nBackBufferReadPos + 1) % m_nBackBufferSize`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L476) **binary_expression** `m_nBackBufferReadPos + 1`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L477) **return_statement** `return true;`


### CXmlReader::CXmlInputStream::ReadChar — [L484–512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L484-L512)

`size_t CXmlReader::CXmlInputStream::ReadChar(TCHAR arrChar[2])`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L487) **call_expression** `ReadCharFromBackBuffer(arrChar[0])`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L487) **if_statement** `if (ReadCharFromBackBuffer(arrChar[0]))`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L490) **call_expression** `IsUnicodeLeadChar((const BYTE*)arrChar)`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L490) **cast_expression** `(const BYTE*)arrChar`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L490) **if_statement** `if (IsUnicodeLeadChar((const BYTE*)arrChar)) #else`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L492) **call_expression** `IsDBCSLeadByte(*arrChar)`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L492) **if_statement** `if (IsDBCSLeadByte(*arrChar))`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L495) **call_expression** `ReadCharFromBackBuffer(arrChar[1])`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L495) **if_statement** `if (! ReadCharFromBackBuffer(arrChar[1]))`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L495) **unary_expression** `! ReadCharFromBackBuffer(arrChar[1])`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L497) **call_expression** `_ASSERT(FALSE)`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L498) **assignment_expression** `nCharSize = MAXSIZE_T`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L501) **assignment_expression** `nCharSize = 2`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L504) **init_declarator** `nCharSize = 1`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L508) **binary_expression** `m_pInputStream != NULL`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L508) **call_expression** `_ASSERTE(m_pInputStream != NULL)`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L509) **assignment_expression** `nCharSize = m_pInputStream->ReadChar(arrChar)`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L509) **call_expression** `m_pInputStream->ReadChar(arrChar)`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L511) **return_statement** `return nCharSize;`


### CXmlReader::CXmlParser::ReadChar — [L519–532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L519-L532)

`size_t CXmlReader::CXmlParser::ReadChar(TCHAR arrChar[2], bool bRequired)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L521) **call_expression** `ReadChar(arrChar)`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L521) **init_declarator** `nCharSize = ReadChar(arrChar)`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L522) **binary_expression** `nCharSize == MAXSIZE_T`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L522) **if_statement** `if (nCharSize == MAXSIZE_T)`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L524) **assignment_expression** `m_pszErrorMessage = g_pszXmlInputError`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L526) **binary_expression** `nCharSize == 0`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L526) **binary_expression** `nCharSize == 0 && bRequired`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L526) **if_statement** `if (nCharSize == 0 && bRequired)`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L528) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedEndOfStream`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L529) **assignment_expression** `nCharSize = MAXSIZE_T`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L531) **return_statement** `return nCharSize;`


### CXmlReader::CXmlInputStream::PrepareBackBuffer — [L538–554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L538-L554)

`void CXmlReader::CXmlInputStream::PrepareBackBuffer(size_t nNumChars)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L540) **call_expression** `GetBackBufferLength()`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L540) **init_declarator** `nCharsUsed = GetBackBufferLength()`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L541) **binary_expression** `nCharsUsed + nNumChars`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L541) **binary_expression** `nCharsUsed + nNumChars >= m_nBackBufferSize`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L541) **if_statement** `if (nCharsUsed + nNumChars >= m_nBackBufferSize)`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L543) **binary_expression** `(m_nBackBufferSize + nNumChars) * 2`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L543) **binary_expression** `m_nBackBufferSize + nNumChars`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L543) **init_declarator** `nNewBufferSize = (m_nBackBufferSize + nNumChars) * 2`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L544) **init_declarator** `pBackBuffer = new TCHAR[nNewBufferSize]`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L544) **new_expression** `new TCHAR[nNewBufferSize]`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L545) **binary_expression** `pBackBuffer == NULL`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L545) **if_statement** `if (pBackBuffer == NULL)`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L546) **call_expression** `RaiseException(STATUS_NO_MEMORY, 0, 0, NULL)`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L547) **binary_expression** `m_pBackBuffer + m_nBackBufferReadPos`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L547) **binary_expression** `nCharsUsed * sizeof(TCHAR)`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L547) **call_expression** `CopyMemory(pBackBuffer, m_pBackBuffer + m_nBackBufferReadPos, nCharsUsed * sizeof(TCHAR))`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L547) **sizeof_expression** `sizeof(TCHAR)`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L548) **delete_expression** `delete[] m_pBackBuffer`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L549) **assignment_expression** `m_pBackBuffer = pBackBuffer`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L550) **assignment_expression** `m_nBackBufferSize = nNewBufferSize`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L551) **assignment_expression** `m_nBackBufferReadPos = 0`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L552) **assignment_expression** `m_nBackBufferWritePos = nCharsUsed`


### CXmlReader::CXmlParser::XmlTextHandler — [L561–569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L561-L569)

`CXmlReader::XML_RESULT CXmlReader::CXmlParser::XmlTextHandler(CXmlNode& rXmlNode, PVOID /*pParam*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L563–565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L563-L565) **call_expression** `_ASSERTE( rXmlNode.m_eNodeType == CXmlNode::XNT_UNDEFINED \|\| rXmlNode.m_eNodeType == CXmlNode::XNT_TEXT)`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L564) **binary_expression** `rXmlNode.m_eNodeType == CXmlNode::XNT_UNDEFINED`
- [L564–565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L564-L565) **binary_expression** `rXmlNode.m_eNodeType == CXmlNode::XNT_UNDEFINED \|\| rXmlNode.m_eNodeType == CXmlNode::XNT_TEXT`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L565) **binary_expression** `rXmlNode.m_eNodeType == CXmlNode::XNT_TEXT`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L566) **binary_expression** `m_eParserState == PS_XML_DOCUMENT`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L566) **if_statement** `if (m_eParserState == PS_XML_DOCUMENT)`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L567) **assignment_expression** `rXmlNode.m_eNodeType = CXmlNode::XNT_TEXT`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L568) **call_expression** `ReadText(rXmlNode.m_strNodeValue, _T("<string>"), false)`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L568) **call_expression** `_T("<string>")`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L568) **return_statement** `return ReadText(rXmlNode.m_strNodeValue, _T("<string>"), false);`


### CXmlReader::CXmlParser::InvalidTokenHandler — [L576–580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L576-L580)

`CXmlReader::XML_RESULT CXmlReader::CXmlParser::InvalidTokenHandler(CXmlNode& /*rXmlNode*/, PVOID /*pParam*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L578) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedToken`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L579) **return_statement** `return XMLR_ERROR;`


### CXmlReader::CXmlParser::DtdTextHandler — [L587–591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L587-L591)

`CXmlReader::XML_RESULT CXmlReader::CXmlParser::DtdTextHandler(CXmlNode& rXmlNode, PVOID /*pParam*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L589) **binary_expression** `rXmlNode.m_eNodeType == CXmlNode::XNT_UNDEFINED`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L589) **call_expression** `_ASSERTE(rXmlNode.m_eNodeType == CXmlNode::XNT_UNDEFINED)`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L590) **call_expression** `ReadText(rXmlNode.m_strNodeValue, _T("<string>"), false)`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L590) **call_expression** `_T("<string>")`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L590) **return_statement** `return ReadText(rXmlNode.m_strNodeValue, _T("<string>"), false);`


### CXmlReader::CXmlParser::GetEntityChar — [L596–608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L596-L608)

`TCHAR CXmlReader::CXmlParser::GetEntityChar(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L598) **switch_statement** `switch (m_eParserState)`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L600) **case_statement** `case PS_XML_DOCUMENT`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L601) **call_expression** `_T("<string>")`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L601) **return_statement** `return _T("<string>");`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L602) **case_statement** `case PS_DTD_DOCUMENT`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L603) **case_statement** `case PS_EMBEDDED_DTD`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L604) **call_expression** `_T("<string>")`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L604) **return_statement** `return _T("<string>");`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L605) **case_statement** `default`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L606) **call_expression** `_T("<string>")`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L606) **return_statement** `return _T("<string>");`


### CXmlReader::CXmlParser::GetEntities — [L613–625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L613-L625)

`const CHash<CStrStream, CStrStream>* CXmlReader::CXmlParser::GetEntities(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L615) **switch_statement** `switch (m_eParserState)`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L617) **case_statement** `case PS_XML_DOCUMENT`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L618) **return_statement** `return &m_rReader.m_mapXmlEntities;`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L619) **case_statement** `case PS_DTD_DOCUMENT`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L620) **case_statement** `case PS_EMBEDDED_DTD`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L621) **return_statement** `return &m_rReader.m_mapDtdEntities;`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L622) **case_statement** `default`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L623) **return_statement** `return NULL;`


### CXmlReader::CXmlParser::GetEntities — [L630–642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L630-L642)

`CHash<CStrStream, CStrStream>* CXmlReader::CXmlParser::GetEntities(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L632) **switch_statement** `switch (m_eParserState)`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L634) **case_statement** `case PS_XML_DOCUMENT`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L635) **return_statement** `return &m_rReader.m_mapXmlEntities;`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L636) **case_statement** `case PS_DTD_DOCUMENT`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L637) **case_statement** `case PS_EMBEDDED_DTD`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L638) **return_statement** `return &m_rReader.m_mapDtdEntities;`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L639) **case_statement** `default`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L640) **return_statement** `return NULL;`


### CXmlReader::CXmlParser::ReadTextEx — [L650–742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L650-L742)

`CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadTextEx(CStrStream* pOutputStream, PCTSTR pszTerminators, bool bInAttribute)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L653) **if_statement** `if (! bInAttribute)`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L653) **unary_expression** `! bInAttribute`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L655) **binary_expression** `m_eParserState == PS_XML_UNDEFINED`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L655) **if_statement** `if (m_eParserState == PS_XML_UNDEFINED)`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L656) **assignment_expression** `m_eParserState = PS_XML_PROLOGUE`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L657) **binary_expression** `m_eParserState == PS_DTD_UNDEFINED`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L657) **if_statement** `if (m_eParserState == PS_DTD_UNDEFINED)`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L658) **assignment_expression** `m_eParserState = PS_DTD_DOCUMENT`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L659) **assignment_expression** `bEndOfDocument = IsEndOfDocument()`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L659) **call_expression** `IsEndOfDocument()`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L660) **assignment_expression** `bIgnoreText = m_eParserState != PS_XML_DOCUMENT`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L660) **binary_expression** `m_eParserState != PS_XML_DOCUMENT`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L664) **assignment_expression** `bEndOfDocument = false`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L665) **assignment_expression** `bIgnoreText = false`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L667) **call_expression** `_T("<string>")`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L667) **init_declarator** `chLastLn = _T("<string>")`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L668) **call_expression** `GetEntityChar()`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L668) **init_declarator** `chEntity = GetEntityChar()`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L669) **init_declarator** `nSkipChars = 0`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L671) **for_statement** `for (;;)`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L675) **call_expression** `ReadChar(arrChar, false)`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L675) **init_declarator** `nCharSize = ReadChar(arrChar, false)`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L676) **binary_expression** `nCharSize == 0`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L676) **if_statement** `if (nCharSize == 0)`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L678) **if_statement** `if (! bEndOfDocument)`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L678) **unary_expression** `! bEndOfDocument`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L680) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedEndOfStream`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L681) **return_statement** `return XMLR_ERROR;`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L683) **return_statement** `return XMLR_EOF;`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L685) **binary_expression** `nCharSize == MAXSIZE_T`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L685) **if_statement** `if (nCharSize == MAXSIZE_T)`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L686) **return_statement** `return XMLR_ERROR;`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L687) **binary_expression** `nSkipChars == 0`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L687) **if_statement** `if (nSkipChars == 0)`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L689) **call_expression** `_tcschr(pszTerminators, *arrChar)`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L689) **if_statement** `if (_tcschr(pszTerminators, *arrChar))`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L691) **call_expression** `PutCharBack(arrChar, nCharSize)`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L692) **binary_expression** `(m_rReader.m_dwContentFilter & XCF_CDATA) != 0`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L692) **binary_expression** `m_rReader.m_dwContentFilter & XCF_CDATA`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L692) **conditional_expression** `(m_rReader.m_dwContentFilter & XCF_CDATA) != 0 ? XMLR_CONTINUE : XMLR_EOS`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L692) **return_statement** `return ((m_rReader.m_dwContentFilter & XCF_CDATA) != 0 ? XMLR_CONTINUE : XMLR_EOS);`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L694) **binary_expression** `*arrChar == chEntity`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L694) **if_statement** `if (*arrChar == chEntity)`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L696) **assignment_expression** `eResult = ReadEntity(nSkipChars)`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L696) **call_expression** `ReadEntity(nSkipChars)`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L697) **binary_expression** `eResult != XMLR_CONTINUE`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L697) **if_statement** `if (eResult != XMLR_CONTINUE)`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L698) **return_statement** `return XMLR_ERROR;`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L699) **continue_statement** `continue;`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L703) **update_expression** `--nSkipChars`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L705) **call_expression** `GetStringTypeW(CT_CTYPE1, arrChar, (int)nCharSize, arrCharType)`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L705) **cast_expression** `(int)nCharSize`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L707) **call_expression** `GetStringTypeA(LOCALE_USER_DEFAULT, CT_CTYPE1, arrChar, (int)nCharSize, arrCharType)`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L707) **cast_expression** `(int)nCharSize`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L709) **binary_expression** `*arrCharType & C1_SPACE`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L709) **if_statement** `if (*arrCharType & C1_SPACE)`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L711) **binary_expression** `pOutputStream != NULL`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L711) **binary_expression** `pOutputStream != NULL && ! bIgnoreText`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L711) **if_statement** `if (pOutputStream != NULL && ! bIgnoreText)`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L711) **unary_expression** `! bIgnoreText`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L713) **binary_expression** `*arrChar == _T("<string>")`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L713) **binary_expression** `*arrChar == _T("<string>") \|\| *arrChar == _T("<string>")`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L713) **call_expression** `_T("<string>")`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L713) **if_statement** `if (*arrChar == _T("<string>") \|\| *arrChar == _T("<string>"))`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L715) **binary_expression** `nCharSize == 1`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L715) **call_expression** `_ASSERTE(nCharSize == 1)`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L716) **binary_expression** `*arrChar != chLastLn`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L716) **binary_expression** `chLastLn && *arrChar != chLastLn`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L716) **init_declarator** `bSkipNextChar = chLastLn && *arrChar != chLastLn`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L717) **assignment_expression** `chLastLn = *arrChar`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L718) **if_statement** `if (bSkipNextChar)`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L719) **continue_statement** `continue;`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L721) **assignment_expression** `*arrChar = _T("<string>")`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L721) **call_expression** `_T("<string>")`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L724) **assignment_expression** `chLastLn = _T("<string>")`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L724) **call_expression** `_T("<string>")`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L725) **call_expression** `PutCharToStream(*pOutputStream, arrChar, nCharSize)`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L730) **if_statement** `if (bIgnoreText)`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L732) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedChars`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L733) **return_statement** `return XMLR_ERROR;`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L735) **binary_expression** `pOutputStream != NULL`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L735) **if_statement** `if (pOutputStream != NULL)`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L737) **assignment_expression** `chLastLn = _T("<string>")`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L737) **call_expression** `_T("<string>")`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L738) **call_expression** `PutCharToStream(*pOutputStream, arrChar, nCharSize)`


### CXmlReader::CXmlParser::ReadNumericEntity — [L748–803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L748-L803)

`CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadNumericEntity(size_t& nValueLength)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L750) **assignment_expression** `nValueLength = 0`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L752) **call_expression** `ReadChar(arrChar, true)`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L752) **init_declarator** `nCharSize = ReadChar(arrChar, true)`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L753) **binary_expression** `nCharSize == 0`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L753) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L753) **binary_expression** `nCharSize == MAXSIZE_T`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L753) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L754) **return_statement** `return XMLR_ERROR;`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L756) **init_declarator** `dwUnicodeChar = 0`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L757) **binary_expression** `*arrChar == _T("<string>")`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L757) **binary_expression** `*arrChar == _T("<string>") \|\| *arrChar == _T("<string>")`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L757) **call_expression** `_T("<string>")`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L757) **if_statement** `if (*arrChar == _T("<string>") \|\| *arrChar == _T("<string>"))`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L759) **assignment_expression** `eResult = ReadHexNumber(dwUnicodeChar)`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L759) **call_expression** `ReadHexNumber(dwUnicodeChar)`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L763) **call_expression** `PutCharBack(arrChar, nCharSize)`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L764) **assignment_expression** `eResult = ReadDecNumber(dwUnicodeChar)`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L764) **call_expression** `ReadDecNumber(dwUnicodeChar)`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L766) **binary_expression** `eResult != XMLR_CONTINUE`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L766) **if_statement** `if (eResult != XMLR_CONTINUE)`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L767) **return_statement** `return XMLR_ERROR;`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L768) **assignment_expression** `nCharSize = ReadChar(arrChar, true)`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L768) **call_expression** `ReadChar(arrChar, true)`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L769) **binary_expression** `nCharSize == 0`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L769) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L769) **binary_expression** `nCharSize == MAXSIZE_T`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L769) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L770) **return_statement** `return XMLR_ERROR;`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L771) **binary_expression** `*arrChar != _T("<string>")`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L771) **call_expression** `_T("<string>")`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L771) **if_statement** `if (*arrChar != _T("<string>"))`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L773) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedChars`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L774) **return_statement** `return XMLR_ERROR;`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L776) **binary_expression** `dwUnicodeChar == 0`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L776) **if_statement** `if (dwUnicodeChar == 0)`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L778) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorInvalidNumber`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L779) **return_statement** `return XMLR_ERROR;`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L782) **binary_expression** `dwUnicodeChar >= 0x10000`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L782) **if_statement** `if (dwUnicodeChar >= 0x10000)`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L784) **assignment_expression** `dwUnicodeChar -= 0x10000`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L785) **assignment_expression** `arrCharW[0] = (WCHAR)(HIGH_SURROGATE_START + ((dwUnicodeChar >> 10) & (HIGH_SURROGATE_END - HIGH_SURROGATE_START)))`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L785) **binary_expression** `(dwUnicodeChar >> 10) & (HIGH_SURROGATE_END - HIGH_SURROGATE_START)`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L785) **binary_expression** `HIGH_SURROGATE_END - HIGH_SURROGATE_START`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L785) **binary_expression** `HIGH_SURROGATE_START + ((dwUnicodeChar >> 10) & (HIGH_SURROGATE_END - HIGH_SURROGATE_START))`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L785) **binary_expression** `dwUnicodeChar >> 10`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L785) **call_expression** `(WCHAR)(HIGH_SURROGATE_START + ((dwUnicodeChar >> 10) & (HIGH_SURROGATE_END - HIGH_SURROGATE_START)))`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L786) **assignment_expression** `arrCharW[1] = (WCHAR)(LOW_SURROGATE_START + (dwUnicodeChar & (LOW_SURROGATE_END - LOW_SURROGATE_START)))`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L786) **binary_expression** `LOW_SURROGATE_END - LOW_SURROGATE_START`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L786) **binary_expression** `LOW_SURROGATE_START + (dwUnicodeChar & (LOW_SURROGATE_END - LOW_SURROGATE_START))`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L786) **binary_expression** `dwUnicodeChar & (LOW_SURROGATE_END - LOW_SURROGATE_START)`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L786) **call_expression** `(WCHAR)(LOW_SURROGATE_START + (dwUnicodeChar & (LOW_SURROGATE_END - LOW_SURROGATE_START)))`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L787) **assignment_expression** `nCharSize = 2`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L791) **assignment_expression** `arrCharW[0] = (WCHAR)dwUnicodeChar`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L791) **cast_expression** `(WCHAR)dwUnicodeChar`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L792) **assignment_expression** `nCharSize = 1`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L795) **call_expression** `PutCharBack(arrCharW, nCharSize)`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L798) **assignment_expression** `nCharSize = WideCharToMultiByte(CP_ACP, 0, arrCharW, (int)nCharSize, arrCharA, countof(arrCharA), NULL, NULL)`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L798) **call_expression** `WideCharToMultiByte(CP_ACP, 0, arrCharW, (int)nCharSize, arrCharA, countof(arrCharA), NULL, NULL)`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L798) **call_expression** `countof(arrCharA)`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L798) **cast_expression** `(int)nCharSize`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L799) **call_expression** `PutCharBack(arrCharA, nCharSize)`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L801) **assignment_expression** `nValueLength += nCharSize`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L802) **return_statement** `return XMLR_CONTINUE;`


### CXmlReader::CXmlParser::ReadNamedEntity — [L809–844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L809-L844)

`CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadNamedEntity(size_t& nValueLength)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L811) **assignment_expression** `nValueLength = 0`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L812) **init_declarator** `strEntityName(32)`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L813) **call_expression** `ReadName(strEntityName)`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L813) **init_declarator** `eResult = ReadName(strEntityName)`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L814) **binary_expression** `eResult != XMLR_CONTINUE`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L814) **if_statement** `if (eResult != XMLR_CONTINUE)`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L815) **return_statement** `return XMLR_ERROR;`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L817) **call_expression** `ReadChar(arrChar, true)`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L817) **init_declarator** `nCharSize = ReadChar(arrChar, true)`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L818) **binary_expression** `nCharSize == 0`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L818) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L818) **binary_expression** `nCharSize == MAXSIZE_T`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L818) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L819) **return_statement** `return XMLR_ERROR;`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L820) **binary_expression** `*arrChar != _T("<string>")`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L820) **call_expression** `_T("<string>")`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L820) **if_statement** `if (*arrChar != _T("<string>"))`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L822) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedChars`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L823) **return_statement** `return XMLR_ERROR;`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L826) **call_expression** `GetEntities()`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L826) **init_declarator** `* pMapEntities = GetEntities()`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L827) **binary_expression** `pMapEntities != NULL`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L827) **call_expression** `_ASSERTE(pMapEntities != NULL)`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L828) **binary_expression** `pMapEntities != NULL`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L828) **call_expression** `pMapEntities->Lookup(strEntityName)`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L828) **conditional_expression** `pMapEntities != NULL ? pMapEntities->Lookup(strEntityName) : NULL`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L828) **init_declarator** `* pstrEntityValue = pMapEntities != NULL ? pMapEntities->Lookup(strEntityName) : NULL`
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L829) **binary_expression** `pstrEntityValue != NULL`
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L829) **if_statement** `if (pstrEntityValue != NULL)`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L831) **call_expression** `PutCharsBack(*pstrEntityValue)`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L833) **call_expression** `m_mapStdEntities.Lookup(strEntityName, chValue)`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L833) **if_statement** `if (m_mapStdEntities.Lookup(strEntityName, chValue))`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L835) **call_expression** `PutCharBack(chValue)`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L836) **assignment_expression** `nValueLength = 1`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L840) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorInvalidEntity`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L841) **return_statement** `return XMLR_ERROR;`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L843) **return_statement** `return XMLR_CONTINUE;`


### CXmlReader::CXmlParser::ReadEntity — [L850–866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L850-L866)

`CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadEntity(size_t& nValueLength)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L852) **assignment_expression** `nValueLength = 0`
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L854) **call_expression** `ReadChar(arrChar, true)`
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L854) **init_declarator** `nCharSize = ReadChar(arrChar, true)`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L855) **binary_expression** `nCharSize == 0`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L855) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L855) **binary_expression** `nCharSize == MAXSIZE_T`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L855) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L856) **return_statement** `return XMLR_ERROR;`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L857) **binary_expression** `*arrChar == _T("<string>")`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L857) **call_expression** `_T("<string>")`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L857) **if_statement** `if (*arrChar == _T("<string>"))`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L859) **call_expression** `ReadNumericEntity(nValueLength)`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L859) **return_statement** `return ReadNumericEntity(nValueLength);`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L863) **call_expression** `PutCharBack(arrChar, nCharSize)`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L864) **call_expression** `ReadNamedEntity(nValueLength)`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L864) **return_statement** `return ReadNamedEntity(nValueLength);`


### CXmlReader::CXmlParser::ReadDecNumber — [L872–892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L872-L892)

`CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadDecNumber(DWORD& dwNumber)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L874) **assignment_expression** `dwNumber = 0`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L875) **for_statement** `for (;;)`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L878) **call_expression** `ReadChar(arrChar, true)`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L878) **init_declarator** `nCharSize = ReadChar(arrChar, true)`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L879) **binary_expression** `nCharSize == 0`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L879) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L879) **binary_expression** `nCharSize == MAXSIZE_T`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L879) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L880) **return_statement** `return XMLR_ERROR;`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L881) **binary_expression** `*arrChar <= _T("<string>")`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L881) **binary_expression** `*arrChar >= _T("<string>")`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L881) **binary_expression** `*arrChar >= _T("<string>") && *arrChar <= _T("<string>")`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L881) **call_expression** `_T("<string>")`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L881) **if_statement** `if (*arrChar >= _T("<string>") && *arrChar <= _T("<string>"))`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L883) **assignment_expression** `dwNumber *= 10`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L884) **assignment_expression** `dwNumber += *arrChar - _T("<string>")`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L884) **binary_expression** `*arrChar - _T("<string>")`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L884) **call_expression** `_T("<string>")`
- [L888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L888) **call_expression** `PutCharBack(arrChar, nCharSize)`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L889) **return_statement** `return XMLR_CONTINUE;`


### CXmlReader::CXmlParser::ReadHexNumber — [L898–928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L898-L928)

`CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadHexNumber(DWORD& dwNumber)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L900) **assignment_expression** `dwNumber = 0`
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L901) **for_statement** `for (;;)`
- [L904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L904) **call_expression** `ReadChar(arrChar, true)`
- [L904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L904) **init_declarator** `nCharSize = ReadChar(arrChar, true)`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L905) **binary_expression** `nCharSize == 0`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L905) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L905) **binary_expression** `nCharSize == MAXSIZE_T`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L905) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L906) **return_statement** `return XMLR_ERROR;`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L907) **binary_expression** `*arrChar <= _T("<string>")`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L907) **binary_expression** `*arrChar >= _T("<string>")`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L907) **binary_expression** `*arrChar >= _T("<string>") && *arrChar <= _T("<string>")`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L907) **call_expression** `_T("<string>")`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L907) **if_statement** `if (*arrChar >= _T("<string>") && *arrChar <= _T("<string>"))`
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L909) **assignment_expression** `dwNumber *= 16`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L910) **assignment_expression** `dwNumber += *arrChar - _T("<string>")`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L910) **binary_expression** `*arrChar - _T("<string>")`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L910) **call_expression** `_T("<string>")`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L912) **binary_expression** `*arrChar <= _T("<string>")`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L912) **binary_expression** `*arrChar >= _T("<string>")`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L912) **binary_expression** `*arrChar >= _T("<string>") && *arrChar <= _T("<string>")`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L912) **call_expression** `_T("<string>")`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L912) **if_statement** `if (*arrChar >= _T("<string>") && *arrChar <= _T("<string>"))`
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L914) **assignment_expression** `dwNumber *= 16`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L915) **assignment_expression** `dwNumber += *arrChar - _T("<string>") + 10`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L915) **binary_expression** `*arrChar - _T("<string>")`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L915) **binary_expression** `*arrChar - _T("<string>") + 10`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L915) **call_expression** `_T("<string>")`
- [L917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L917) **binary_expression** `*arrChar <= _T("<string>")`
- [L917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L917) **binary_expression** `*arrChar >= _T("<string>")`
- [L917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L917) **binary_expression** `*arrChar >= _T("<string>") && *arrChar <= _T("<string>")`
- [L917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L917) **call_expression** `_T("<string>")`
- [L917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L917) **if_statement** `if (*arrChar >= _T("<string>") && *arrChar <= _T("<string>"))`
- [L919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L919) **assignment_expression** `dwNumber *= 16`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L920) **assignment_expression** `dwNumber += *arrChar - _T("<string>") + 10`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L920) **binary_expression** `*arrChar - _T("<string>")`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L920) **binary_expression** `*arrChar - _T("<string>") + 10`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L920) **call_expression** `_T("<string>")`
- [L924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L924) **call_expression** `PutCharBack(arrChar, nCharSize)`
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L925) **return_statement** `return XMLR_CONTINUE;`


### CXmlReader::CXmlParser::ReadUntilEx — [L935–960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L935-L960)

`CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadUntilEx(CStrStream* pOutputStream, PCTSTR pszTerminator)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L937) **init_declarator** `pszTemp = pszTerminator`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L938) **while_statement** `while (*pszTemp)`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L941) **call_expression** `ReadChar(arrChar, true)`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L941) **init_declarator** `nCharSize = ReadChar(arrChar, true)`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L942) **binary_expression** `nCharSize == 0`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L942) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L942) **binary_expression** `nCharSize == MAXSIZE_T`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L942) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L943) **return_statement** `return XMLR_ERROR;`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L944) **binary_expression** `nCharSize <= 2`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L944) **call_expression** `_ASSERTE(nCharSize <= 2)`
- [L945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L945) **binary_expression** `arrChar[0] == pszTemp[0]`
- [L945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L945) **if_statement** `if (arrChar[0] == pszTemp[0] && (nCharSize == 1 \|\| arrChar[1] == pszTemp[1]))`
- [L945–946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L945-L946) **binary_expression** `arrChar[0] == pszTemp[0] && (nCharSize == 1 \|\| arrChar[1] == pszTemp[1])`
- [L946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L946) **binary_expression** `arrChar[1] == pszTemp[1]`
- [L946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L946) **binary_expression** `nCharSize == 1`
- [L946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L946) **binary_expression** `nCharSize == 1 \|\| arrChar[1] == pszTemp[1]`
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L948) **assignment_expression** `pszTemp += nCharSize`
- [L949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L949) **continue_statement** `continue;`
- [L951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L951) **binary_expression** `pOutputStream != NULL`
- [L951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L951) **if_statement** `if (pOutputStream != NULL)`
- [L953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L953) **binary_expression** `pszTemp - pszTerminator`
- [L953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L953) **init_declarator** `nNumChars = pszTemp - pszTerminator`
- [L954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L954) **call_expression** `PutCharsToStream(*pOutputStream, pszTerminator, nNumChars)`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L955) **call_expression** `PutCharToStream(*pOutputStream, arrChar, nCharSize)`
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L957) **assignment_expression** `pszTemp = pszTerminator`
- [L959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L959) **return_statement** `return XMLR_CONTINUE;`


### CXmlReader::CXmlParser::ReadNameEx — [L966–1002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L966-L1002)

`CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadNameEx(CStrStream* pOutputStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L968) **init_declarator** `nCharPos = 0`
- [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L969) **for_statement** `for (;;)`
- [L972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L972) **call_expression** `ReadChar(arrChar, true)`
- [L972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L972) **init_declarator** `nCharSize = ReadChar(arrChar, true)`
- [L973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L973) **binary_expression** `nCharSize == 0`
- [L973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L973) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L973) **binary_expression** `nCharSize == MAXSIZE_T`
- [L973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L973) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L974) **return_statement** `return XMLR_ERROR;`
- [L975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L975) **binary_expression** `nCharSize <= 2`
- [L975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L975) **call_expression** `_ASSERTE(nCharSize <= 2)`
- [L978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L978) **call_expression** `GetStringTypeW(CT_CTYPE1, arrChar, (int)nCharSize, arrCharType)`
- [L978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L978) **cast_expression** `(int)nCharSize`
- [L980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L980) **call_expression** `GetStringTypeA(LOCALE_USER_DEFAULT, CT_CTYPE1, arrChar, (int)nCharSize, arrCharType)`
- [L980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L980) **cast_expression** `(int)nCharSize`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L982) **binary_expression** `nCharPos == 0`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L982) **if_statement** `if (nCharPos == 0 ? (*arrCharType & C1_ALPHA) \|\| *arrChar == _T("<string>") \|\| *arrChar == _T("<string>") : (*arrCharType & (C1_ALPHA \| C1_DIGIT)) \|\| *arrChar == _T("<string>") \|\| *arrChar == _T("<string>") \|\| *arrChar == _T("<string>") \|\| *arrChar == _T("<string>") )`
- [L982–984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L982-L984) **conditional_expression** `nCharPos == 0 ? (*arrCharType & C1_ALPHA) \|\| *arrChar == _T("<string>") \|\| *arrChar == _T("<string>") : (*arrCharType & (C1_ALPHA \| C1_DIGIT)) \|\| *arrChar == _T("<string>") \|\| *arrChar == _T("<string>") \|\| *arrChar == _T("<string>") \|\| *arrChar == _T("<string>")`
- [L983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L983) **binary_expression** `(*arrCharType & C1_ALPHA) \|\| *arrChar == _T("<string>")`
- [L983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L983) **binary_expression** `(*arrCharType & C1_ALPHA) \|\| *arrChar == _T("<string>") \|\| *arrChar == _T("<string>")`
- [L983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L983) **binary_expression** `*arrChar == _T("<string>")`
- [L983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L983) **binary_expression** `*arrCharType & C1_ALPHA`
- [L983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L983) **call_expression** `_T("<string>")`
- [L984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L984) **binary_expression** `(*arrCharType & (C1_ALPHA \| C1_DIGIT)) \|\| *arrChar == _T("<string>")`
- [L984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L984) **binary_expression** `(*arrCharType & (C1_ALPHA \| C1_DIGIT)) \|\| *arrChar == _T("<string>") \|\| *arrChar == _T("<string>")`
