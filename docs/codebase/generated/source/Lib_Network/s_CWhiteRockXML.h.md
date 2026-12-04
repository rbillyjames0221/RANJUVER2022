# RanSource/Lib_Network/s_CWhiteRockXML.h

Source: [RanSource/Lib_Network/s_CWhiteRockXML.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h)

- Encoding: `utf-8-sig`; lines: 36
- Parsed function definitions: 0; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h#L5) `../Lib_Engine/GUInterface/tinyxml.h` — relative-exact: [RanSource/Lib_Engine/GUInterface/tinyxml.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h#L2-L3) **preproc_def** `#define S_CWHITEROCKXML_H_`
- [L9–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h#L9-L34) **class_specifier** `CWhiteRockXml`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h#L11) **field_declaration** `TiXmlDocument m_XmlDoc;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h#L14) **declaration** `CWhiteRockXml();`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h#L15) **declaration** `~CWhiteRockXml();`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h#L19) **field_declaration** `bool LoadXml( const CString& strFileName );`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h#L20) **field_declaration** `bool LoadString( const CString& strXmlData );`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h#L21) **field_declaration** `bool SaveXml( const CString& strFileName );`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h#L22) **field_declaration** `void SaveData();`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h#L24) **field_declaration** `bool SetData( const CString& strChildPath, const CString& strData );`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h#L25) **field_declaration** `CString GetData ( const CString& strChildPath );`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h#L26) **field_declaration** `const char* GetXmlString ();`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h#L28) **field_declaration** `void Init();`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h#L31) **field_declaration** `bool SetXMLNodeText( TiXmlElement* rootElem, const CString& strChildPath, const CString& strData );`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h#L32) **field_declaration** `TiXmlElement* GetChildElement( TiXmlElement* rootElem, const CString& strChildPath );`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h#L33) **field_declaration** `bool GetXMLNodeText(TiXmlElement* rootElem, const CString& strChildPath, CString& strNodeText );`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h#L1) `#ifndef S_CWHITEROCKXML_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h#L2) `#define S_CWHITEROCKXML_H_`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h#L36) `#endif`

## Lexical fallback (review macro or parser coverage)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h#L26) `const char* GetXmlString ();`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h#L31) `bool SetXMLNodeText( TiXmlElement* rootElem, const CString& strChildPath, const CString& strData );`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h#L32) `TiXmlElement* GetChildElement( TiXmlElement* rootElem, const CString& strChildPath );`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h#L33) `bool GetXMLNodeText(TiXmlElement* rootElem, const CString& strChildPath, CString& strNodeText );`
