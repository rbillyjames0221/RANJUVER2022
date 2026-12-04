# RanSource/BugTrap/XmlReader.h — part 2

[Back to file index](XmlReader.h.md)

- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L269) `void UnsafePutCharsBack(const TCHAR* pChars, size_t nNumChars);`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L283) `void WriteChars(const TCHAR* pChars, size_t nNumChars);`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L293) `void UnsafeWriteChars(const TCHAR* pChars, size_t nNumChars);`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L314) `CCharInputStream* m_pInputStream;`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L326) `typedef XML_RESULT (CXmlParser::*FNodeHandler)(CXmlNode& rXmlNode, PVOID pParam);`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L334) `CXmlSearchParams(PCTSTR pszSequence, FNodeHandler pfnHandler, DWORD dwAdjacentMode = AM_NONE);`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L359) `CXmlSearchParams* m_arrSearchParams;`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L383) `CInputStream* CreateInputStream(PCTSTR pszUrl);`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L432) `void PutCharsToStream(CStrStream& rOutputStream, const TCHAR* pChars, size_t nNumChars);`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L440) `void PutCharsBack(const TCHAR* pChars, size_t nNumChars);`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L450) `void UnsafePutCharsBack(const TCHAR* pChars, size_t nNumChars);`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L460) `const CHash<CStrStream, CStrStream>* GetEntities(void) const;`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L462) `CHash<CStrStream, CStrStream>* GetEntities(void);`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L472) `XML_RESULT ReadUntilEx(CStrStream* pOutputStream, PCTSTR pszTerminator);`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L478) `XML_RESULT ReadNameEx(CStrStream* pOutputStream);`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L484) `XML_RESULT ReadStringEx(CStrStream* pOutputStream);`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L498) `XML_RESULT ReadTextEx(CStrStream* pOutputStream, PCTSTR pszTerminators, bool bInAttribute);`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L541) `CXmlSearchParams* m_arrXmlSearchParams;`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L543) `CXmlSearchParams* m_arrDtdSearchParams;`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L628) `inline CInputStream* CXmlReader::GetInputStream(void) const`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L708) `inline void CXmlReader::CXmlInputStream::WriteChars(const TCHAR* pChars, size_t nNumChars)`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L718) `inline void CXmlReader::CXmlInputStream::PutCharsBack(const TCHAR* pChars, size_t nNumChars)`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L751) `inline void CXmlReader::CXmlParser::PutCharsToStream(CStrStream& rOutputStream, const TCHAR* pChars, size_t nNumChars)`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L932) `inline void CXmlReader::CXmlInputStream::UnsafeWriteChars(const TCHAR* pChars, size_t nNumChars)`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L942) `inline void CXmlReader::CXmlInputStream::UnsafePutCharsBack(const TCHAR* pChars, size_t nNumChars)`
- [L1024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1024) `inline CXmlReader::CXmlInputStream::CXmlInputStream(CCharInputStream* pInputStream)`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1033) `inline CCharInputStream* CXmlReader::CXmlInputStream::GetInputStream(void) const`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1046) `inline CBaseDecoder* CXmlReader::CXmlInputStream::GetDecoder(void) const`
- [L1056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1056) `inline bool CXmlReader::CXmlInputStream::SetDecoder(CBaseDecoder* pDecoder)`
- [L1112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1112) `inline void CXmlReader::CXmlParser::PutCharsBack(const TCHAR* pChars, size_t nNumChars)`
- [L1138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1138) `inline void CXmlReader::CXmlParser::UnsafePutCharsBack(const TCHAR* pChars, size_t nNumChars)`


## Parser issue locations
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L326) ERROR
