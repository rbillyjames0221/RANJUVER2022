# RanSource/Lib_Network/s_CWhiteRockXML.cpp

Source: [RanSource/Lib_Network/s_CWhiteRockXML.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp)

- Encoding: `utf-8-sig`; lines: 145
- Parsed function definitions: 13; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L2) `s_CWhiteRockXML.h` — relative-exact: [RanSource/Lib_Network/s_CWhiteRockXML.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.h)

## Function list
- [L4–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L4-L6) `CWhiteRockXml::CWhiteRockXml()` → [`CWhiteRockXml`](../../symbols/77.md#sym-77207ba988417aefb3b917a74e4c2d5c0170aaef)
- [L8–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L8-L11) `CWhiteRockXml::~CWhiteRockXml()` → [`~CWhiteRockXml`](../../symbols/17.md#sym-17110791cb01ecd26aabcb0f899f27b4cf9b40ad)
- [L13–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L13-L16) `void CWhiteRockXml::Init()` → [`Init`](../../symbols/19.md#sym-19682bdb9185a5fa9d763d414d0443d3a0bc2456)
- [L18–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L18-L29) `bool CWhiteRockXml::LoadXml( const CString& strFileName )` → [`LoadXml`](../../symbols/e6.md#sym-e6ca2d0c1778ff13a90472102aa72ea68231e775)
- [L31–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L31-L42) `bool CWhiteRockXml::LoadString( const CString& strXmlData )` → [`LoadString`](../../symbols/ee.md#sym-eebe82bd4a8e023fc8c2c235b6d9cb3a4d82ee4a)
- [L44–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L44-L55) `bool CWhiteRockXml::SaveXml( const CString& strFileName )` → [`SaveXml`](../../symbols/37.md#sym-37475bd12bf607ab4fcf2ff76a7444af02f85e71)
- [L57–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L57-L60) `void CWhiteRockXml::SaveData()` → [`SaveData`](../../symbols/df.md#sym-df62a21884bba1e81b3994516691e0ac206dac51)
- [L62–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L62-L65) `bool CWhiteRockXml::SetData( const CString& strChildPath, const CString& strData )` → [`SetData`](../../symbols/6a.md#sym-6a82d43ca75ef70c93a1820be4b687a728b8bdbd)
- [L67–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L67-L73) `CString CWhiteRockXml::GetData ( const CString& strChildPath )` → [`GetData`](../../symbols/26.md#sym-26c56148f78de270a5cb919b104b55f901c44db3)
- [L75–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L75-L92) `bool CWhiteRockXml::SetXMLNodeText( TiXmlElement* rootElem, const CString& strChildPath, const CString& strData )` → [`SetXMLNodeText`](../../symbols/33.md#sym-334365bbeaac2e3fd862eefc468a1f597b2051d1)
- [L94–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L94-L99) `const char* CWhiteRockXml::GetXmlString ()` → [`GetXmlString`](../../symbols/7c.md#sym-7ce761b2add7b3dcf7c4b8f82edc6b56b1f7af49)
- [L101–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L101-L127) `TiXmlElement* CWhiteRockXml::GetChildElement( TiXmlElement* rootElem, const CString& strChildPath )` → [`GetChildElement`](../../symbols/f3.md#sym-f382dafc316e79c65a1b2e0a4cf7d7440915fdb6)
- [L129–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L129-L145) `bool CWhiteRockXml::GetXMLNodeText(TiXmlElement* rootElem, const CString& strChildPath, CString& strNodeText )` → [`GetXMLNodeText`](../../symbols/0e.md#sym-0e131f3dc38593be7e1a742e2db9dbbd9613f951)

### CWhiteRockXml::CWhiteRockXml — [L4–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L4-L6)

`CWhiteRockXml::CWhiteRockXml()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CWhiteRockXml::~CWhiteRockXml — [L8–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L8-L11)

`CWhiteRockXml::~CWhiteRockXml()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L10) **call_expression** `m_XmlDoc.Clear()`

### CWhiteRockXml::Init — [L13–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L13-L16)

`void CWhiteRockXml::Init()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L15) **call_expression** `m_XmlDoc.Clear()`

### CWhiteRockXml::LoadXml — [L18–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L18-L29)

`bool CWhiteRockXml::LoadXml( const CString& strFileName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L20) **call_expression** `Init()`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L21) **call_expression** `strFileName.IsEmpty()`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L21) **if_statement** `if ( strFileName.IsEmpty() )`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L21) **return_statement** `return false;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L23) **call_expression** `m_XmlDoc.LoadFile(strFileName)`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L23) **if_statement** `if( !m_XmlDoc.LoadFile(strFileName) )`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L23) **unary_expression** `!m_XmlDoc.LoadFile(strFileName)`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L25) **return_statement** `return false;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L28) **return_statement** `return true;`

### CWhiteRockXml::LoadString — [L31–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L31-L42)

`bool CWhiteRockXml::LoadString( const CString& strXmlData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L33) **call_expression** `Init()`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L34) **call_expression** `strXmlData.IsEmpty()`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L34) **if_statement** `if ( strXmlData.IsEmpty() )`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L34) **return_statement** `return false;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L36) **call_expression** `m_XmlDoc.LoadString(strXmlData)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L36) **if_statement** `if( !m_XmlDoc.LoadString(strXmlData) )`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L36) **unary_expression** `!m_XmlDoc.LoadString(strXmlData)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L38) **return_statement** `return false;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L41) **return_statement** `return true;`

### CWhiteRockXml::SaveXml — [L44–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L44-L55)

`bool CWhiteRockXml::SaveXml( const CString& strFileName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L46) **call_expression** `strFileName.IsEmpty()`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L46) **if_statement** `if ( strFileName.IsEmpty() )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L46) **return_statement** `return false;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L52) **call_expression** `m_XmlDoc.SaveFile()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L54) **return_statement** `return true;`

### CWhiteRockXml::SaveData — [L57–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L57-L60)

`void CWhiteRockXml::SaveData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L59) **call_expression** `m_XmlDoc.SaveData()`

### CWhiteRockXml::SetData — [L62–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L62-L65)

`bool CWhiteRockXml::SetData( const CString& strChildPath, const CString& strData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L64) **call_expression** `SetXMLNodeText( m_XmlDoc.RootElement(), strChildPath, strData )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L64) **call_expression** `m_XmlDoc.RootElement()`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L64) **return_statement** `return SetXMLNodeText( m_XmlDoc.RootElement(), strChildPath, strData );`

### CWhiteRockXml::GetData — [L67–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L67-L73)

`CString CWhiteRockXml::GetData ( const CString& strChildPath )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L70) **call_expression** `GetXMLNodeText( m_XmlDoc.RootElement(), strChildPath, strNodeText )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L70) **call_expression** `m_XmlDoc.RootElement()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L70) **call_expression** `strNodeText.Empty()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L70) **if_statement** `if ( !GetXMLNodeText( m_XmlDoc.RootElement(), strChildPath, strNodeText ) )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L70) **unary_expression** `!GetXMLNodeText( m_XmlDoc.RootElement(), strChildPath, strNodeText )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L72) **return_statement** `return strNodeText;`

### CWhiteRockXml::SetXMLNodeText — [L75–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L75-L92)

`bool CWhiteRockXml::SetXMLNodeText( TiXmlElement* rootElem, const CString& strChildPath, const CString& strData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L77) **init_declarator** `* nodeElem = NULL`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L78) **init_declarator** `* nodeChild = NULL`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L80) **assignment_expression** `nodeElem = GetChildElement( rootElem, strChildPath )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L80) **call_expression** `GetChildElement( rootElem, strChildPath )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L81) **if_statement** `if ( nodeElem )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L83) **assignment_expression** `nodeChild = nodeElem->FirstChild()`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L83) **call_expression** `nodeElem->FirstChild()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L84) **if_statement** `if ( !nodeChild )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L84) **return_statement** `return false;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L84) **unary_expression** `!nodeChild`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L86) **call_expression** `nodeChild->SetValue( strData )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L88) **return_statement** `return true;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L91) **return_statement** `return false;`

### CWhiteRockXml::GetXmlString — [L94–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L94-L99)

`const char* CWhiteRockXml::GetXmlString ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L96) **call_expression** `SaveData()`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L98) **call_expression** `m_XmlDoc.GetFileData()`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L98) **call_expression** `m_XmlDoc.GetFileData().c_str()`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L98) **return_statement** `return m_XmlDoc.GetFileData().c_str();`

### CWhiteRockXml::GetChildElement — [L101–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L101-L127)

`TiXmlElement* CWhiteRockXml::GetChildElement( TiXmlElement* rootElem, const CString& strChildPath )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L107) **init_declarator** `nPosChild = 0`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L108) **init_declarator** `nPosFormat = 0`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L110) **if_statement** `if ( !rootElem )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L110) **return_statement** `return NULL;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L110) **unary_expression** `!rootElem`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L112) **init_declarator** `* nodeElem = rootElem`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L113) **init_declarator** `* nodeElemChild = rootElem`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L115) **assignment_expression** `resTokenChild = strChildPath.Tokenize("<string>",nPosChild)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L115) **call_expression** `strChildPath.Tokenize("<string>",nPosChild)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L117) **binary_expression** `resTokenChild != "<string>"`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L117) **while_statement** `while ( resTokenChild != "<string>")`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L119) **assignment_expression** `nodeElemChild = nodeElem->FirstChildElement( resTokenChild )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L119) **call_expression** `nodeElem->FirstChildElement( resTokenChild )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L120) **if_statement** `if ( !nodeElemChild )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L120) **return_statement** `return NULL;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L120) **unary_expression** `!nodeElemChild`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L122) **assignment_expression** `resTokenChild= strChildPath.Tokenize("<string>",nPosChild)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L122) **call_expression** `strChildPath.Tokenize("<string>",nPosChild)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L123) **assignment_expression** `nodeElem = nodeElemChild`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L126) **return_statement** `return nodeElem;`

### CWhiteRockXml::GetXMLNodeText — [L129–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L129-L145)

`bool CWhiteRockXml::GetXMLNodeText(TiXmlElement* rootElem, const CString& strChildPath, CString& strNodeText )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L131) **init_declarator** `* nodeElem = NULL`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L132) **init_declarator** `* nodeChild = NULL`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L134) **assignment_expression** `nodeElem = GetChildElement( rootElem, strChildPath )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L134) **call_expression** `GetChildElement( rootElem, strChildPath )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L135) **if_statement** `if ( nodeElem )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L137) **assignment_expression** `nodeChild = nodeElem->FirstChild()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L137) **call_expression** `nodeElem->FirstChild()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L138) **assignment_expression** `strNodeText = nodeChild->Value()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L138) **call_expression** `nodeChild->Value()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L138) **if_statement** `if ( nodeChild )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L139) **call_expression** `strNodeText.Empty()`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L140) **return_statement** `return true;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L143) **return_statement** `return false;`

## Call-name cross-reference candidates
- [`Clear`](../../symbols/71.md#sym-719ea396ad92e01b4757ec2b93bb1e5f270f771d): [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L10), [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L15)
- [`Empty`](../../symbols/31.md#sym-3159fe421b3221381b3c778dc1c3c26e4540be37): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L70), [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L139)
- [`FirstChild`](../../symbols/1d.md#sym-1dc1dc180f0ad2cbf9f37eb8610a9dcb6bf83313): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L83), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L137)
- [`FirstChildElement`](../../symbols/4c.md#sym-4c914fec1c1bc551ccdaa8edccca3d30a945a4cb): [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L119)
- [`GetChildElement`](../../symbols/f3.md#sym-f382dafc316e79c65a1b2e0a4cf7d7440915fdb6): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L80), [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L134)
- [`GetFileData`](../../symbols/57.md#sym-577bb3c2f353783646d988c020e355e5bf18832b): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L98)
- [`GetXMLNodeText`](../../symbols/0e.md#sym-0e131f3dc38593be7e1a742e2db9dbbd9613f951): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L70)
- [`Init`](../../symbols/19.md#sym-19682bdb9185a5fa9d763d414d0443d3a0bc2456): [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L20), [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L33)
- [`IsEmpty`](../../symbols/00.md#sym-002b9d3672a67b31dde384d5c82b77b20d5c5873): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L21), [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L34), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L46)
- [`LoadFile`](../../symbols/59.md#sym-59ee7110b16f2ee9279e975045a71b3b2753da6e): [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L23)
- [`LoadString`](../../symbols/ee.md#sym-eebe82bd4a8e023fc8c2c235b6d9cb3a4d82ee4a): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L36)
- [`RootElement`](../../symbols/89.md#sym-897ea73fc228e8283351a808c16c1b303e1eed56): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L64), [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L70)
- [`SaveData`](../../symbols/df.md#sym-df62a21884bba1e81b3994516691e0ac206dac51): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L59), [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L96)
- [`SaveFile`](../../symbols/0e.md#sym-0e0d43cdc131307f5e55c025312a19deda084b31): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L52)
- [`SetValue`](../../symbols/fc.md#sym-fc71e83ff796b32382ffabce6100248f19fc7e79): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L86)
- [`SetXMLNodeText`](../../symbols/33.md#sym-334365bbeaac2e3fd862eefc468a1f597b2051d1): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L64)
- [`Tokenize`](../../symbols/fd.md#sym-fd823535e3950af590f175e07c14e52e3bdf0e7e): [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L115), [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L122)
- [`Value`](../../symbols/8d.md#sym-8dce170de238b1feda2ecd9674ea3ca0d068fbcb): [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L138)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L98)

## Lexical fallback (review macro or parser coverage)
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L75) `bool CWhiteRockXml::SetXMLNodeText( TiXmlElement* rootElem, const CString& strChildPath, const CString& strData )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L94) `const char* CWhiteRockXml::GetXmlString ()`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L101) `TiXmlElement* CWhiteRockXml::GetChildElement( TiXmlElement* rootElem, const CString& strChildPath )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRockXML.cpp#L129) `bool CWhiteRockXml::GetXMLNodeText(TiXmlElement* rootElem, const CString& strChildPath, CString& strNodeText )`
