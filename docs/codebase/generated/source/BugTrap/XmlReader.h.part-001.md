# RanSource/BugTrap/XmlReader.h — part 1

[Back to file index](XmlReader.h.md)

## Includes
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L16) `TextFormat.h` — relative-exact: [RanSource/BugTrap/TextFormat.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L18) `InputStream.h` — relative-exact: [RanSource/BugTrap/InputStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InputStream.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L19) `Array.h` — relative-exact: [RanSource/BugTrap/Array.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L20) `Hash.h` — relative-exact: [RanSource/BugTrap/Hash.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Hash.h)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L21) `StrStream.h` — relative-exact: [RanSource/BugTrap/StrStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrStream.h)
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L22) `StrHolder.h` — relative-exact: [RanSource/BugTrap/StrHolder.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L23) `Encoding.h` — relative-exact: [RanSource/BugTrap/Encoding.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.h)


## Types, fields, declarations, enumerators and macros
- [L26–580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L26-L580) **class_specifier** `CXmlReader`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L30) **class_specifier** `CXmlParser`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L34) **class_specifier** `CXmlNode`
- [L37–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L37-L67) **class_specifier** `CAttributesList`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L43) **type_definition** `typedef CHash<CStrStream, CStrStream> CAttributesListBase;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L45) **field_declaration** `PCTSTR CaselessGetAt(PCTSTR pszName) const;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L49) **type_definition** `typedef CAttributesListBase::POSITION POSITION;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L52) **field_declaration** `size_t GetCount(void) const;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L54) **field_declaration** `bool IsEmpty(void) const;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L56) **field_declaration** `PCTSTR GetAt(PCTSTR pszName) const;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L58) **field_declaration** `PCTSTR operator[](PCTSTR pszName) const;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L60) **field_declaration** `POSITION GetStartPosition(void) const;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L62) **field_declaration** `POSITION GetNextPosition(const POSITION& pos) const;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L64) **field_declaration** `static PCTSTR GetNameAt(const POSITION& pos);`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L66) **field_declaration** `static PCTSTR GetValueAt(const POSITION& pos);`
- [L70–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L70-L118) **class_specifier** `CXmlNode`
- [L76–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L76-L94) **enum_specifier** `XML_NODE_TYPE`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L79) **enumerator** `XNT_UNDEFINED`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L81) **enumerator** `XNT_ELEMENT`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L83) **enumerator** `XNT_ELEMENT_BEGIN`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L85) **enumerator** `XNT_ELEMENT_END`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L87) **enumerator** `XNT_COMMENT`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L89) **enumerator** `XNT_TEXT`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L91) **enumerator** `XNT_CDATA`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L93) **enumerator** `XNT_PROCINSTR`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L97) **declaration** `CXmlNode(void);`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L99) **field_declaration** `XML_NODE_TYPE GetNodeType(void) const;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L101) **field_declaration** `PCTSTR GetNodeName(void) const;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L103) **field_declaration** `PCTSTR GetNodeValue(void) const;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L105) **field_declaration** `const CAttributesList& GetAttributes(void) const;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L107) **field_declaration** `void Reset(void);`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L111) **field_declaration** `XML_NODE_TYPE m_eNodeType;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L113) **field_declaration** `CStrStream m_strNodeName;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L115) **field_declaration** `CStrStream m_strNodeValue;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L117) **field_declaration** `CAttributesList m_mapAttributes;`
- [L121–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L121-L135) **enum_specifier** `XML_CONTENT_FILTER`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L124) **enumerator** `XCF_NONE = 0x00`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L126) **enumerator** `XCF_COMMENT = 0x01`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L128) **enumerator** `XCF_CDATA = 0x02`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L130) **enumerator** `XCF_PROCINSTR = 0x04`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L132) **enumerator** `XCF_WHITESPACES = 0x08`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L134) **enumerator** `XCF_ALL = 0xFF`
- [L138–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L138-L144) **enum_specifier** `XML_GOTO_FLAGS`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L141) **enumerator** `XGF_ALLOW_NESTED_ELEMENTS = 0x01`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L143) **enumerator** `XGF_ALLOW_ELEMENT_END = 0x02`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L147) **declaration** `CXmlReader(void);`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L149) **declaration** `explicit CXmlReader(PCTSTR pszUrl);`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L151) **declaration** `explicit CXmlReader(CInputStream* pInputStream);`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L153) **declaration** `~CXmlReader(void);`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L155) **field_declaration** `bool Open(PCTSTR pszUrl);`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L157) **field_declaration** `void Close(void);`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L159) **field_declaration** `void SetInputStream(CInputStream* pInputStream);`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L161) **field_declaration** `CInputStream* GetInputStream(void) const;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L163) **field_declaration** `PCTSTR GetErrorMessage(void) const;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L165) **field_declaration** `DWORD GetContentFilter(void) const;`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L167) **field_declaration** `void SetContentFilter(DWORD dwContentFilter);`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L169) **field_declaration** `int ReadNext(CXmlNode& rXmlNode);`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L171) **field_declaration** `int GotoNextElement(CXmlNode& rXmlNode, DWORD dwGotoFlags = XGF_ALLOW_ELEMENT_END);`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L173) **field_declaration** `int GotoNextElementEnd(CXmlNode& rXmlNode, DWORD dwGotoFlags = 0);`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L175) **field_declaration** `int GotoNextElement(PCTSTR pszName, CXmlNode& rXmlNode, DWORD dwGotoFlags = XGF_ALLOW_ELEMENT_END);`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L177) **field_declaration** `int GotoElement(PCTSTR pszName, CXmlNode& rXmlNode, DWORD dwGotoFlags = XGF_ALLOW_ELEMENT_END);`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L179) **field_declaration** `int GotoText(CXmlNode& rXmlNode, DWORD dwGotoFlags = XGF_ALLOW_ELEMENT_END);`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L181) **field_declaration** `static void InitStdEntities(void);`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L183) **field_declaration** `static void FreeStdEntries(void);`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L187) **declaration** `CXmlReader(const CXmlReader& rReader);`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L189) **field_declaration** `CXmlReader& operator=(const CXmlReader& rReader);`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L191) **field_declaration** `void Init(void);`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L193) **field_declaration** `void ReleaseInputStream(void);`
- [L196–202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L196-L202) **enum_specifier** `ADJACENT_MODE`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L199) **enumerator** `AM_NONE = 0x00`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L201) **enumerator** `AM_TEXT = 0x01`
- [L205–215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L205-L215) **enum_specifier** `XML_RESULT`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L208) **enumerator** `XMLR_ERROR = -1`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L210) **enumerator** `XMLR_EOF = 0`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L212) **enumerator** `XMLR_EOS = +1`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L214) **enumerator** `XMLR_CONTINUE = +2`
- [L218–224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L218-L224) **enum_specifier** `TAG_TYPE`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L221) **enumerator** `TT_ELEMENT`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L223) **enumerator** `TT_PROCINSTR`
- [L227–323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L227-L323) **class_specifier** `CXmlInputStream`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L231) **declaration** `CXmlInputStream(void);`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L233) **declaration** `CXmlInputStream(CCharInputStream* pInputStream);`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L235) **declaration** `~CXmlInputStream(void);`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L237) **field_declaration** `CCharInputStream* GetInputStream(void) const;`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L239) **field_declaration** `void SetInputStream(CCharInputStream* pInputStream);`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L241) **field_declaration** `CBaseDecoder* GetDecoder(void) const;`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L243) **field_declaration** `bool SetDecoder(CBaseDecoder* pDecoder);`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L245) **field_declaration** `bool GetName(PTSTR pszName, size_t nNameSize) const;`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L247) **field_declaration** `size_t ReadChar(TCHAR arrChar[2]);`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L249) **field_declaration** `bool IsBackBufferEmpty(void) const;`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L251) **field_declaration** `size_t GetBackBufferLength(void) const;`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L253) **field_declaration** `void PrepareBackBuffer(size_t nNumChars);`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L255) **field_declaration** `void PutCharBack(TCHAR chValue);`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L257) **field_declaration** `void PutCharBack(const TCHAR arrChar[2], size_t nCharSize);`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L259) **field_declaration** `void PutCharsBack(const TCHAR* pChars, size_t nNumChars);`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L261) **field_declaration** `void PutCharsBack(PCTSTR pszString);`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L263) **field_declaration** `void PutCharsBack(const CStrStream& rStream);`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L265) **field_declaration** `void UnsafePutCharBack(TCHAR chValue);`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L267) **field_declaration** `void UnsafePutCharBack(const TCHAR arrChar[2], size_t nCharSize);`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L269) **field_declaration** `void UnsafePutCharsBack(const TCHAR* pChars, size_t nNumChars);`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L271) **field_declaration** `void UnsafePutCharsBack(PCTSTR pszString);`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L273) **field_declaration** `void UnsafePutCharsBack(const CStrStream& rStream);`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L275) **field_declaration** `void UnsafeCutChars(size_t nNumChars);`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L277) **field_declaration** `void UnsafeSkipChars(size_t nNumChars);`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L279) **field_declaration** `void WriteChar(TCHAR chValue);`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L281) **field_declaration** `void WriteChar(const TCHAR arrChar[2], size_t nCharSize);`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L283) **field_declaration** `void WriteChars(const TCHAR* pChars, size_t nNumChars);`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L285) **field_declaration** `void WriteChars(PCTSTR pszString);`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L287) **field_declaration** `void WriteChars(const CStrStream& rStream);`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L289) **field_declaration** `void UnsafeWriteChar(TCHAR chValue);`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L291) **field_declaration** `void UnsafeWriteChar(const TCHAR arrChar[2], size_t nCharSize);`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L293) **field_declaration** `void UnsafeWriteChars(const TCHAR* pChars, size_t nNumChars);`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L295) **field_declaration** `void UnsafeWriteChars(PCTSTR pszString);`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L297) **field_declaration** `void UnsafeWriteChars(const CStrStream& rStream);`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L299) **field_declaration** `bool CheckEncoding(void);`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L301) **field_declaration** `bool CheckEncoding(TEXT_ENCODING eDefaultEncoding);`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L305) **declaration** `CXmlInputStream(const CXmlInputStream& rXmlInputStream);`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L307) **field_declaration** `CXmlInputStream& operator=(const CXmlInputStream& rXmlInputStream);`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L309) **field_declaration** `void InitBackBuffer(void);`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L311) **field_declaration** `bool ReadCharFromBackBuffer(TCHAR& chValue);`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L314) **field_declaration** `CCharInputStream* m_pInputStream;`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L316) **field_declaration** `PTCHAR m_pBackBuffer;`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L318) **field_declaration** `size_t m_nBackBufferReadPos;`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L320) **field_declaration** `size_t m_nBackBufferWritePos;`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L322) **field_declaration** `size_t m_nBackBufferSize;`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L326) **type_definition** `typedef XML_RESULT (CXmlParser::*FNodeHandler)(CXmlNode& rXmlNode, PVOID pParam);`
- [L329–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L329-L343) **struct_specifier** `CXmlSearchParams`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L332) **declaration** `CXmlSearchParams(void);`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L334) **declaration** `CXmlSearchParams(PCTSTR pszSequence, FNodeHandler pfnHandler, DWORD dwAdjacentMode = AM_NONE);`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L336) **field_declaration** `FNodeHandler m_pfnHandler;`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L338) **field_declaration** `PCTSTR m_pszSequence;`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L340) **field_declaration** `DWORD m_dwAdjacentMode;`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L342) **field_declaration** `bool m_bActive;`
- [L346–362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L346-L362) **struct_specifier** `CXmlSearchTable`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L349) **declaration** `CXmlSearchTable(void);`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L351) **declaration** `CXmlSearchTable(CXmlSearchParams arrSearchParams[], size_t nNumParams);`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L353) **field_declaration** `void SetSearchTable(CXmlSearchParams arrSearchParams[], size_t nNumParams);`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L355) **field_declaration** `FNodeHandler m_pfnPrefetchedHandler;`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L357) **field_declaration** `DWORD m_dwAdjacentMode;`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L359) **field_declaration** `CXmlSearchParams* m_arrSearchParams;`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L361) **field_declaration** `size_t m_nNumParams;`
- [L365–558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L365-L558) **class_specifier** `CXmlParser`
- [L370–376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L370-L376) **enum_specifier** `PARSER_TYPE`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L373) **enumerator** `PT_XML_DOCUMENT`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L375) **enumerator** `PT_DTD_DOCUMENT`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L379) **declaration** `CXmlParser(PARSER_TYPE eParserType, CXmlReader& rReader, CXmlInputStream& rXmlInputStream);`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L381) **declaration** `~CXmlParser(void);`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L383) **field_declaration** `CInputStream* CreateInputStream(PCTSTR pszUrl);`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L385) **field_declaration** `PCTSTR GetErrorMessage(void) const;`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L387) **field_declaration** `XML_RESULT ReadNextXmlNode(CXmlNode& rXmlNode);`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L389) **field_declaration** `XML_RESULT ReadNextDtdNode(CXmlNode& rXmlNode);`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L391) **field_declaration** `XML_RESULT ReadDtdNodes(bool bProcessingEnabled);`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L393) **field_declaration** `XML_RESULT ReadDtdNodes(void);`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L395) **field_declaration** `void ApplyContentFilter(void);`
- [L399–415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L399-L415) **enum_specifier** `PARSER_STATE`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L402) **enumerator** `PS_XML_UNDEFINED`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L404) **enumerator** `PS_XML_PROLOGUE`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L406) **enumerator** `PS_XML_DOCUMENT`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L408) **enumerator** `PS_XML_EPILOGUE`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L410) **enumerator** `PS_DTD_UNDEFINED`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L412) **enumerator** `PS_DTD_DOCUMENT`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L414) **enumerator** `PS_EMBEDDED_DTD`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L418) **declaration** `CXmlParser(const CXmlParser& rParser);`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L420) **field_declaration** `CXmlParser& operator=(const CXmlParser& rParser);`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L422) **field_declaration** `void DeleteSearchTables(void);`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L424) **field_declaration** `size_t ReadChar(TCHAR arrChar[2]);`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L426) **field_declaration** `size_t ReadChar(TCHAR arrChar[2], bool bRequired);`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L428) **field_declaration** `void PutCharToStream(CStrStream& rOutputStream, TCHAR chValue);`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L430) **field_declaration** `void PutCharToStream(CStrStream& rOutputStream, const TCHAR arrChar[2], size_t nCharSize);`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L432) **field_declaration** `void PutCharsToStream(CStrStream& rOutputStream, const TCHAR* pChars, size_t nNumChars);`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L434) **field_declaration** `void PrepareBackBuffer(size_t nNumChars);`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L436) **field_declaration** `void PutCharBack(TCHAR chValue);`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L438) **field_declaration** `void PutCharBack(const TCHAR arrChar[2], size_t nCharSize);`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L440) **field_declaration** `void PutCharsBack(const TCHAR* pChars, size_t nNumChars);`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L442) **field_declaration** `void PutCharsBack(PCTSTR pszString);`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L444) **field_declaration** `void PutCharsBack(const CStrStream& rStream);`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L446) **field_declaration** `void UnsafePutCharBack(TCHAR chValue);`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L448) **field_declaration** `void UnsafePutCharBack(const TCHAR arrChar[2], size_t nCharSize);`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L450) **field_declaration** `void UnsafePutCharsBack(const TCHAR* pChars, size_t nNumChars);`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L452) **field_declaration** `void UnsafePutCharsBack(PCTSTR pszString);`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L454) **field_declaration** `void UnsafePutCharsBack(const CStrStream& rStream);`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L456) **field_declaration** `size_t ReadNonSpaceChar(TCHAR arrChar[2]);`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L458) **field_declaration** `TCHAR GetEntityChar(void) const;`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L460) **field_declaration** `const CHash<CStrStream, CStrStream>* GetEntities(void) const;`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L462) **field_declaration** `CHash<CStrStream, CStrStream>* GetEntities(void);`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L464) **field_declaration** `bool IsEndOfDocument() const;`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L466) **field_declaration** `XML_RESULT SkipSpaces(bool bRequired);`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L468) **field_declaration** `XML_RESULT SkipUntil(PCTSTR pszTerminator);`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L470) **field_declaration** `XML_RESULT ReadUntil(CStrStream& rOutputStream, PCTSTR pszTerminator);`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L472) **field_declaration** `XML_RESULT ReadUntilEx(CStrStream* pOutputStream, PCTSTR pszTerminator);`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L474) **field_declaration** `XML_RESULT ReadDecNumber(DWORD& dwNumber);`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L476) **field_declaration** `XML_RESULT ReadHexNumber(DWORD& dwNumber);`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L478) **field_declaration** `XML_RESULT ReadNameEx(CStrStream* pOutputStream);`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L480) **field_declaration** `XML_RESULT ReadName(CStrStream& rOutputStream);`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L482) **field_declaration** `XML_RESULT SkipName(void);`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L484) **field_declaration** `XML_RESULT ReadStringEx(CStrStream* pOutputStream);`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L486) **field_declaration** `XML_RESULT ReadString(CStrStream& rOutputStream);`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L488) **field_declaration** `XML_RESULT SkipString(void);`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L490) **field_declaration** `XML_RESULT ReadNumericEntity(size_t& nValueLength);`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L492) **field_declaration** `XML_RESULT ReadNamedEntity(size_t& nValueLength);`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L494) **field_declaration** `XML_RESULT ReadEntity(size_t& nValueLength);`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L496) **field_declaration** `XML_RESULT ReadText(CStrStream& rOutputStream, PCTSTR pszTerminators, bool bInAttribute);`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L498) **field_declaration** `XML_RESULT ReadTextEx(CStrStream* pOutputStream, PCTSTR pszTerminators, bool bInAttribute);`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L500) **field_declaration** `XML_RESULT ProcessNode(CXmlNode& rXmlNode, CXmlSearchTable& rSearchTable, PVOID pParam);`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L502) **field_declaration** `XML_RESULT ReadNextNode(CXmlNode& rXmlNode, CXmlSearchTable& rSearchTable, PVOID pParam);`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L504) **field_declaration** `XML_RESULT InvalidTokenHandler(CXmlNode& rXmlNode, PVOID pParam);`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L506) **field_declaration** `XML_RESULT XmlTextHandler(CXmlNode& rXmlNode, PVOID pParam);`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L508) **field_declaration** `XML_RESULT DtdTextHandler(CXmlNode& rXmlNode, PVOID pParam);`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L510) **field_declaration** `XML_RESULT CommentHandler(CXmlNode& rXmlNode, PVOID pParam);`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L512) **field_declaration** `XML_RESULT XmlElementHandler(CXmlNode& rXmlNode, PVOID pParam);`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L514) **field_declaration** `XML_RESULT ProcInstrHandler(CXmlNode& rXmlNode, PVOID pParam);`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L516) **field_declaration** `XML_RESULT TagHandler(CXmlNode& rXmlNode, TAG_TYPE eTagType);`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L518) **field_declaration** `XML_RESULT XmlCDataHandler(CXmlNode& rXmlNode, PVOID pParam);`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L520) **field_declaration** `XML_RESULT DocTypeHandler(CXmlNode& rXmlNode, PVOID pParam);`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L522) **field_declaration** `XML_RESULT DtdEntityHandler(CXmlNode& rXmlNode, PVOID pParam);`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L524) **field_declaration** `XML_RESULT DtdCondtionHandler(CXmlNode& rXmlNode, PVOID pParam);`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L526) **field_declaration** `XML_RESULT DtdCondtionEndHandler(CXmlNode& rXmlNode, PVOID pParam);`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L528) **field_declaration** `XML_RESULT DtdEndHandler(CXmlNode& rXmlNode, PVOID pParam);`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L530) **field_declaration** `XML_RESULT ReadExternalName(CStrStream& rExternalName);`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L532) **field_declaration** `XML_RESULT DtdDeclarationHandler(CXmlNode& rXmlNode, PVOID pParam);`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L534) **field_declaration** `XML_RESULT ReadNextDtdNode(CXmlNode& rXmlNode, bool bProcessingEnabled);`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L537) **field_declaration** `static CXmlSearchParams m_arrInitialXmlSearchParams[];`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L539) **field_declaration** `static CXmlSearchParams m_arrInitialDtdSearchParams[];`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L541) **field_declaration** `CXmlSearchParams* m_arrXmlSearchParams;`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L543) **field_declaration** `CXmlSearchParams* m_arrDtdSearchParams;`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L545) **field_declaration** `CXmlSearchTable m_XmlSearchTable;`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L547) **field_declaration** `CXmlSearchTable m_DtdSearchTable;`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L549) **field_declaration** `CXmlReader& m_rReader;`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L551) **field_declaration** `CXmlInputStream& m_rXmlInputStream;`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L553) **field_declaration** `PCTSTR m_pszErrorMessage;`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L555) **field_declaration** `PARSER_STATE m_eParserState;`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L557) **field_declaration** `size_t m_nNumEntries;`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L561) **field_declaration** `CHash<CStrStream, CStrStream> m_mapXmlEntities;`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L563) **field_declaration** `CHash<CStrStream, CStrStream> m_mapDtdEntities;`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L565) **field_declaration** `static CHash<PCTSTR, TCHAR> m_mapStdEntities;`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L567) **field_declaration** `CArray<CStrHolder> m_arrOpenElements;`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L569) **field_declaration** `PCTSTR m_pszErrorMessage;`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L571) **field_declaration** `DWORD m_dwContentFilter;`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L573) **field_declaration** `CDecInputStream m_DecStream;`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L575) **field_declaration** `CXmlInputStream m_XmlInputStream;`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L577) **field_declaration** `CXmlParser m_XmlParser;`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L579) **field_declaration** `bool m_bReleaseInputStream;`


## Function list
- [L582–585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L582-L585) `inline CXmlReader::~CXmlReader(void)` → [`~CXmlReader`](../../symbols/29.md#sym-29b753ce66a69c2390faad2c10f2402c819e37a2)
- [L587–591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L587-L591) `inline CXmlReader::CXmlNode::CXmlNode(void) : m_strNodeName(32), m_strNodeValue(128)` → [`CXmlNode`](../../symbols/ec.md#sym-ecf8fa89f31cad334e7d0917894f33a76ba955a9)
- [L596–599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L596-L599) `inline CXmlReader::CXmlNode::XML_NODE_TYPE CXmlReader::CXmlNode::GetNodeType(void) const` → [`GetNodeType`](../../symbols/2b.md#sym-2b8de16f66b13c7fe7ab584b1086d8bb7448486c)
- [L604–607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L604-L607) `inline PCTSTR CXmlReader::CXmlNode::GetNodeName(void) const` → [`GetNodeName`](../../symbols/f2.md#sym-f2c9e0c98fe0e24b6226bdb4985b0e30572a3a96)
- [L612–615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L612-L615) `inline PCTSTR CXmlReader::CXmlNode::GetNodeValue(void) const` → [`GetNodeValue`](../../symbols/97.md#sym-97e11bd46d18a6f978460e4f58cd2d8483f19de0)
- [L620–623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L620-L623) `inline const CXmlReader::CAttributesList& CXmlReader::CXmlNode::GetAttributes(void) const` → [`GetAttributes`](../../symbols/27.md#sym-27eb8c3971a7aba72522e262e857f45387a73544)
- [L628–631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L628-L631) `inline CInputStream* CXmlReader::GetInputStream(void) const` → [`GetInputStream`](../../symbols/af.md#sym-afe3f10d7db8fb81bf61805f31e1ed328938689c)
- [L636–639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L636-L639) `inline DWORD CXmlReader::GetContentFilter(void) const` → [`GetContentFilter`](../../symbols/93.md#sym-93274680b1947d636f6a4bdf936249a78713af5e)
- [L644–648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L644-L648) `inline void CXmlReader::SetContentFilter(DWORD dwContentFilter)` → [`SetContentFilter`](../../symbols/40.md#sym-40ea9fa8e6d3b52b2e9750f084c854ca48749be9)
- [L653–656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L653-L656) `inline PCTSTR CXmlReader::GetErrorMessage(void) const` → [`GetErrorMessage`](../../symbols/63.md#sym-6310da54b9435d8290eb4434f495bcdf7f30bcd7)
- [L661–664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L661-L664) `inline PCTSTR CXmlReader::CXmlParser::GetErrorMessage(void) const` → [`GetErrorMessage`](../../symbols/63.md#sym-6310da54b9435d8290eb4434f495bcdf7f30bcd7)
- [L669–673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L669-L673) `inline void CXmlReader::CXmlInputStream::WriteChar(TCHAR chValue)` → [`WriteChar`](../../symbols/7f.md#sym-7f1553bf4637e80b586f08bf077992903f71c877)
- [L679–683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L679-L683) `inline void CXmlReader::CXmlInputStream::WriteChar(const TCHAR arrChar[2], size_t nCharSize)` → [`WriteChar`](../../symbols/7f.md#sym-7f1553bf4637e80b586f08bf077992903f71c877)
- [L688–692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L688-L692) `inline void CXmlReader::CXmlInputStream::PutCharBack(TCHAR chValue)` → [`PutCharBack`](../../symbols/11.md#sym-1167486b49d2714faf9490970600bda93ea423fa)
- [L698–702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L698-L702) `inline void CXmlReader::CXmlInputStream::PutCharBack(const TCHAR arrChar[2], size_t nCharSize)` → [`PutCharBack`](../../symbols/11.md#sym-1167486b49d2714faf9490970600bda93ea423fa)
- [L708–712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L708-L712) `inline void CXmlReader::CXmlInputStream::WriteChars(const TCHAR* pChars, size_t nNumChars)` → [`WriteChars`](../../symbols/5d.md#sym-5d5219ecf1d08b835d8cd559749533bca4a13a91)
- [L718–722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L718-L722) `inline void CXmlReader::CXmlInputStream::PutCharsBack(const TCHAR* pChars, size_t nNumChars)` → [`PutCharsBack`](../../symbols/c0.md#sym-c0c0f6e08481c48e6b408cbe75df5c777bfa1840)
- [L728–731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L728-L731) `inline void CXmlReader::CXmlParser::PutCharToStream(CStrStream& rOutputStream, TCHAR chValue)` → [`PutCharToStream`](../../symbols/a2.md#sym-a22928b782e154b9f0ffa3c86696adaca64e0f68)
- [L738–744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L738-L744) `inline void CXmlReader::CXmlParser::PutCharToStream(CStrStream& rOutputStream, const TCHAR arrChar[2], size_t nCharSize)` → [`PutCharToStream`](../../symbols/a2.md#sym-a22928b782e154b9f0ffa3c86696adaca64e0f68)
- [L751–755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L751-L755) `inline void CXmlReader::CXmlParser::PutCharsToStream(CStrStream& rOutputStream, const TCHAR* pChars, size_t nNumChars)` → [`PutCharsToStream`](../../symbols/42.md#sym-42043c1eb9e57fb9eb06114c19d71c56c2dfa8ba)
- [L762–765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L762-L765) `inline CXmlReader::XML_RESULT CXmlReader::CXmlParser::XmlElementHandler(CXmlNode& rXmlNode, PVOID /*pParam*/)` → [`XmlElementHandler`](../../symbols/3f.md#sym-3ff1912c14d14b479f3ca5c6dfe01f0115383662)
- [L772–775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L772-L775) `inline CXmlReader::XML_RESULT CXmlReader::CXmlParser::ProcInstrHandler(CXmlNode& rXmlNode, PVOID /*pParam*/)` → [`ProcInstrHandler`](../../symbols/87.md#sym-87bf33715dfb0978ab49964960ea27bd7adee919)
- [L780–783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L780-L783) `inline size_t CXmlReader::CAttributesList::GetCount(void) const` → [`GetCount`](../../symbols/81.md#sym-815299f7f5ebb4caa67d646212dcf8f0612c1862)
- [L788–791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L788-L791) `inline bool CXmlReader::CAttributesList::IsEmpty(void) const` → [`IsEmpty`](../../symbols/00.md#sym-002b9d3672a67b31dde384d5c82b77b20d5c5873)
- [L797–801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L797-L801) `inline PCTSTR CXmlReader::CAttributesList::GetAt(PCTSTR pszName) const` → [`GetAt`](../../symbols/87.md#sym-87a0204a42cc269b84d3956e34a60632083b347a)
- [L807–810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L807-L810) `inline PCTSTR CXmlReader::CAttributesList::operator[](PCTSTR pszName) const` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L815–818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L815-L818) `inline CXmlReader::CAttributesList::POSITION CXmlReader::CAttributesList::GetStartPosition(void) const` → [`GetStartPosition`](../../symbols/ce.md#sym-ce0f30dac20c4523892af4e83e82198cfb05afcc)
- [L824–827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L824-L827) `inline CXmlReader::CAttributesList::POSITION CXmlReader::CAttributesList::GetNextPosition(const POSITION& pos) const` → [`GetNextPosition`](../../symbols/1a.md#sym-1a8476086161dbde39c2e7af3da7410da321a38d)
- [L833–836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L833-L836) `inline PCTSTR CXmlReader::CAttributesList::GetNameAt(const POSITION& pos)` → [`GetNameAt`](../../symbols/1f.md#sym-1f4d288dd27df3908000b3fcbf5421d01532d6ad)
- [L842–845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L842-L845) `inline PCTSTR CXmlReader::CAttributesList::GetValueAt(const POSITION& pos)` → [`GetValueAt`](../../symbols/ff.md#sym-ff026d8edecb0487e91dbf218f755c2cb31a14bc)
- [L850–853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L850-L853) `inline bool CXmlReader::CXmlInputStream::IsBackBufferEmpty(void) const` → [`IsBackBufferEmpty`](../../symbols/15.md#sym-15fa6e65582793b0702dbbddca0d2f033ffde2ce)
- [L858–863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L858-L863) `inline size_t CXmlReader::CXmlInputStream::GetBackBufferLength(void) const` → [`GetBackBufferLength`](../../symbols/69.md#sym-69c6d8d5f84e5f23ca2ba8bab049d8357f79bba2)
- [L868–872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L868-L872) `inline void CXmlReader::CXmlInputStream::UnsafeCutChars(size_t nNumChars)` → [`UnsafeCutChars`](../../symbols/8a.md#sym-8a47fe8301d42e812d49c73ca76dad4232b5f313)
- [L877–882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L877-L882) `inline void CXmlReader::CXmlInputStream::UnsafeSkipChars(size_t nNumChars)` → [`UnsafeSkipChars`](../../symbols/5c.md#sym-5cfa328467e0f0e04246e40a2e94ea3af71c4863)
- [L887–892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L887-L892) `inline void CXmlReader::CXmlInputStream::UnsafeWriteChar(TCHAR chValue)` → [`UnsafeWriteChar`](../../symbols/ea.md#sym-eafb70dfa41c2c2a3fd6f5402b366c895c653495)
- [L898–904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L898-L904) `inline void CXmlReader::CXmlInputStream::UnsafeWriteChar(const TCHAR arrChar[2], size_t nCharSize)` → [`UnsafeWriteChar`](../../symbols/ea.md#sym-eafb70dfa41c2c2a3fd6f5402b366c895c653495)
- [L909–914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L909-L914) `inline void CXmlReader::CXmlInputStream::UnsafePutCharBack(TCHAR chValue)` → [`UnsafePutCharBack`](../../symbols/d1.md#sym-d1bff842302bddb8051167242014eae46e6ab14a)
- [L920–926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L920-L926) `inline void CXmlReader::CXmlInputStream::UnsafePutCharBack(const TCHAR arrChar[2], size_t nCharSize)` → [`UnsafePutCharBack`](../../symbols/d1.md#sym-d1bff842302bddb8051167242014eae46e6ab14a)
- [L932–936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L932-L936) `inline void CXmlReader::CXmlInputStream::UnsafeWriteChars(const TCHAR* pChars, size_t nNumChars)` → [`UnsafeWriteChars`](../../symbols/3c.md#sym-3c7dd1d6ed8a6277e38a97a54af320c5c9aeeadc)
- [L942–949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L942-L949) `inline void CXmlReader::CXmlInputStream::UnsafePutCharsBack(const TCHAR* pChars, size_t nNumChars)` → [`UnsafePutCharsBack`](../../symbols/eb.md#sym-eb4caa66b7cd7c96ee5408818714a215a581ac10)
- [L956–959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L956-L959) `inline CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadUntil(CStrStream& rOutputStream, PCTSTR pszTerminator)` → [`ReadUntil`](../../symbols/7d.md#sym-7d2887e837fdb3be46fffdf0d62250b14f473e12)
- [L965–968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L965-L968) `inline CXmlReader::XML_RESULT CXmlReader::CXmlParser::SkipUntil(PCTSTR pszTerminator)` → [`SkipUntil`](../../symbols/bd.md#sym-bd69ea5a210dcd2d5ba05305f96e8abd8c637cac)
- [L974–977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L974-L977) `inline CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadName(CStrStream& rOutputStream)` → [`ReadName`](../../symbols/51.md#sym-51e9b08acb531fc28934e4595e246713658c7835)
- [L982–985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L982-L985) `inline CXmlReader::XML_RESULT CXmlReader::CXmlParser::SkipName(void)` → [`SkipName`](../../symbols/a6.md#sym-a692f2b1173fe4c14a5cc7d219ae7cb9deb53b72)
- [L991–994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L991-L994) `inline CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadString(CStrStream& rOutputStream)` → [`ReadString`](../../symbols/a3.md#sym-a39fe84b4a36a21706c447e92055507352c91a52)
- [L999–1002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L999-L1002) `inline CXmlReader::XML_RESULT CXmlReader::CXmlParser::SkipString(void)` → [`SkipString`](../../symbols/35.md#sym-359757a8499c2b6de9f5ce0ccc4a5daaabf6f73e)
- [L1010–1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1010-L1013) `inline CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadText(CStrStream& rOutputStream, PCTSTR pszTerminators, bool bInAttribute)` → [`ReadText`](../../symbols/6e.md#sym-6ea0617b4d4be9962314083f01b8e7516402ef13)
- [L1015–1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1015-L1019) `inline CXmlReader::CXmlInputStream::CXmlInputStream(void)` → [`CXmlInputStream`](../../symbols/66.md#sym-66481265e46a2c130f818a72b7d5d7ec8194501c)
- [L1024–1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1024-L1028) `inline CXmlReader::CXmlInputStream::CXmlInputStream(CCharInputStream* pInputStream)` → [`CXmlInputStream`](../../symbols/66.md#sym-66481265e46a2c130f818a72b7d5d7ec8194501c)
- [L1033–1036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1033-L1036) `inline CCharInputStream* CXmlReader::CXmlInputStream::GetInputStream(void) const` → [`GetInputStream`](../../symbols/af.md#sym-afe3f10d7db8fb81bf61805f31e1ed328938689c)
- [L1038–1041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1038-L1041) `inline CXmlReader::CXmlInputStream::~CXmlInputStream()` → [`~CXmlInputStream`](../../symbols/8a.md#sym-8a15a22442e5da26441945398fc877fcfb5ab577)
- [L1046–1050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1046-L1050) `inline CBaseDecoder* CXmlReader::CXmlInputStream::GetDecoder(void) const` → [`GetDecoder`](../../symbols/fa.md#sym-fa77fd682fa2d6acd0cd944c0639d9fbea820add)
- [L1056–1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1056-L1060) `inline bool CXmlReader::CXmlInputStream::SetDecoder(CBaseDecoder* pDecoder)` → [`SetDecoder`](../../symbols/8f.md#sym-8fcbbd6a981143825ccec5f28ee87684db905dda)
- [L1067–1071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1067-L1071) `inline bool CXmlReader::CXmlInputStream::GetName(PTSTR pszName, size_t nNameSize) const` → [`GetName`](../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6)
- [L1077–1080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1077-L1080) `inline size_t CXmlReader::CXmlParser::ReadChar(TCHAR arrChar[2])` → [`ReadChar`](../../symbols/b3.md#sym-b388ce9346f4326e102ae388cf56e5caf25bbfc1)
- [L1086–1089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1086-L1089) `inline void CXmlReader::CXmlParser::PrepareBackBuffer(size_t nNumChars)` → [`PrepareBackBuffer`](../../symbols/60.md#sym-60ec7c484cc7270eec28770738e2d0847b0a5da9)
- [L1094–1097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1094-L1097) `inline void CXmlReader::CXmlParser::PutCharBack(TCHAR chValue)` → [`PutCharBack`](../../symbols/11.md#sym-1167486b49d2714faf9490970600bda93ea423fa)
- [L1103–1106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1103-L1106) `inline void CXmlReader::CXmlParser::PutCharBack(const TCHAR arrChar[2], size_t nCharSize)` → [`PutCharBack`](../../symbols/11.md#sym-1167486b49d2714faf9490970600bda93ea423fa)
- [L1112–1115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1112-L1115) `inline void CXmlReader::CXmlParser::PutCharsBack(const TCHAR* pChars, size_t nNumChars)` → [`PutCharsBack`](../../symbols/c0.md#sym-c0c0f6e08481c48e6b408cbe75df5c777bfa1840)
- [L1120–1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1120-L1123) `inline void CXmlReader::CXmlParser::UnsafePutCharBack(TCHAR chValue)` → [`UnsafePutCharBack`](../../symbols/d1.md#sym-d1bff842302bddb8051167242014eae46e6ab14a)
- [L1129–1132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1129-L1132) `inline void CXmlReader::CXmlParser::UnsafePutCharBack(const TCHAR arrChar[2], size_t nCharSize)` → [`UnsafePutCharBack`](../../symbols/d1.md#sym-d1bff842302bddb8051167242014eae46e6ab14a)
- [L1138–1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1138-L1141) `inline void CXmlReader::CXmlParser::UnsafePutCharsBack(const TCHAR* pChars, size_t nNumChars)` → [`UnsafePutCharsBack`](../../symbols/eb.md#sym-eb4caa66b7cd7c96ee5408818714a215a581ac10)
- [L1143–1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1143-L1146) `inline CXmlReader::CXmlSearchTable::CXmlSearchTable(void)` → [`CXmlSearchTable`](../../symbols/8f.md#sym-8fcd38fd73673a7e79bdc9d760b9ed6ae230c4e3)
- [L1152–1155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1152-L1155) `inline CXmlReader::CXmlSearchTable::CXmlSearchTable(CXmlSearchParams arrSearchParams[], size_t nNumParams)` → [`CXmlSearchTable`](../../symbols/8f.md#sym-8fcd38fd73673a7e79bdc9d760b9ed6ae230c4e3)
- [L1160–1163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1160-L1163) `inline void CXmlReader::CXmlInputStream::PutCharsBack(PCTSTR pszString)` → [`PutCharsBack`](../../symbols/c0.md#sym-c0c0f6e08481c48e6b408cbe75df5c777bfa1840)
- [L1168–1171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1168-L1171) `inline void CXmlReader::CXmlInputStream::PutCharsBack(const CStrStream& rStream)` → [`PutCharsBack`](../../symbols/c0.md#sym-c0c0f6e08481c48e6b408cbe75df5c777bfa1840)
- [L1176–1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1176-L1179) `inline void CXmlReader::CXmlInputStream::UnsafePutCharsBack(PCTSTR pszString)` → [`UnsafePutCharsBack`](../../symbols/eb.md#sym-eb4caa66b7cd7c96ee5408818714a215a581ac10)
- [L1184–1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1184-L1187) `inline void CXmlReader::CXmlInputStream::UnsafePutCharsBack(const CStrStream& rStream)` → [`UnsafePutCharsBack`](../../symbols/eb.md#sym-eb4caa66b7cd7c96ee5408818714a215a581ac10)
- [L1192–1195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1192-L1195) `inline void CXmlReader::CXmlInputStream::WriteChars(PCTSTR pszString)` → [`WriteChars`](../../symbols/5d.md#sym-5d5219ecf1d08b835d8cd559749533bca4a13a91)
- [L1200–1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1200-L1203) `inline void CXmlReader::CXmlInputStream::WriteChars(const CStrStream& rStream)` → [`WriteChars`](../../symbols/5d.md#sym-5d5219ecf1d08b835d8cd559749533bca4a13a91)
- [L1208–1211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1208-L1211) `inline void CXmlReader::CXmlInputStream::UnsafeWriteChars(PCTSTR pszString)` → [`UnsafeWriteChars`](../../symbols/3c.md#sym-3c7dd1d6ed8a6277e38a97a54af320c5c9aeeadc)
- [L1216–1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1216-L1219) `inline void CXmlReader::CXmlInputStream::UnsafeWriteChars(const CStrStream& rStream)` → [`UnsafeWriteChars`](../../symbols/3c.md#sym-3c7dd1d6ed8a6277e38a97a54af320c5c9aeeadc)
- [L1224–1227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1224-L1227) `inline void CXmlReader::CXmlParser::PutCharsBack(PCTSTR pszString)` → [`PutCharsBack`](../../symbols/c0.md#sym-c0c0f6e08481c48e6b408cbe75df5c777bfa1840)
- [L1232–1235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1232-L1235) `inline void CXmlReader::CXmlParser::PutCharsBack(const CStrStream& rStream)` → [`PutCharsBack`](../../symbols/c0.md#sym-c0c0f6e08481c48e6b408cbe75df5c777bfa1840)
- [L1240–1243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1240-L1243) `inline void CXmlReader::CXmlParser::UnsafePutCharsBack(PCTSTR pszString)` → [`UnsafePutCharsBack`](../../symbols/eb.md#sym-eb4caa66b7cd7c96ee5408818714a215a581ac10)
- [L1248–1251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1248-L1251) `inline void CXmlReader::CXmlParser::UnsafePutCharsBack(const CStrStream& rStream)` → [`UnsafePutCharsBack`](../../symbols/eb.md#sym-eb4caa66b7cd7c96ee5408818714a215a581ac10)
- [L1253–1257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1253-L1257) `inline void CXmlReader::CXmlParser::DeleteSearchTables(void)` → [`DeleteSearchTables`](../../symbols/0f.md#sym-0f1b8b1406f49823591c7fc3f986f858b1209a3f)
- [L1259–1262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1259-L1262) `inline CXmlReader::CXmlParser::~CXmlParser(void)` → [`~CXmlParser`](../../symbols/bb.md#sym-bb985c752c698eeb15cb3a2a94f83f30d38f7ba5)
- [L1268–1271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1268-L1271) `inline CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadNextDtdNode(CXmlNode& rXmlNode)` → [`ReadNextDtdNode`](../../symbols/89.md#sym-890927b45f45edd209c8369fb866969f9dd3b99a)
- [L1276–1279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1276-L1279) `inline CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadDtdNodes(void)` → [`ReadDtdNodes`](../../symbols/11.md#sym-11c810a85cd11e80944f68a5c62d0605e4684563)
- [L1286–1289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1286-L1289) `inline CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadNextDtdNode(CXmlNode& rXmlNode, bool bProcessingEnabled)` → [`ReadNextDtdNode`](../../symbols/89.md#sym-890927b45f45edd209c8369fb866969f9dd3b99a)
- [L1295–1298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1295-L1298) `inline CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadNextXmlNode(CXmlNode& rXmlNode)` → [`ReadNextXmlNode`](../../symbols/ac.md#sym-acc6fd9c14e1b2de6c1bbd951f735b0580dd83dd)
- [L1303–1307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1303-L1307) `inline bool CXmlReader::CXmlInputStream::CheckEncoding()` → [`CheckEncoding`](../../symbols/f9.md#sym-f92cf0afd69f24abe785c57934f7c95208844ed4)
- [L1313–1317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1313-L1317) `inline bool CXmlReader::CXmlInputStream::CheckEncoding(TEXT_ENCODING eDefaultEncoding)` → [`CheckEncoding`](../../symbols/f9.md#sym-f92cf0afd69f24abe785c57934f7c95208844ed4)
- [L1323–1328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1323-L1328) `inline int CXmlReader::ReadNext(CXmlNode& rXmlNode)` → [`ReadNext`](../../symbols/0b.md#sym-0b8256516e78ec472cd064c277b0272594a3a49e)
- [L1333–1336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1333-L1336) `inline bool CXmlReader::CXmlParser::IsEndOfDocument() const` → [`IsEndOfDocument`](../../symbols/d1.md#sym-d108c4fc568f417193ba482b5782d9343f48ad08)
- [L1338–1341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1338-L1341) `inline void CXmlReader::FreeStdEntries(void)` → [`FreeStdEntries`](../../symbols/7f.md#sym-7fe1b41e6ce8eea7f8b52639dab3eb02c0cfc4bd)


### CXmlReader::~CXmlReader — [L582–585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L582-L585)

`inline CXmlReader::~CXmlReader(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L584) **call_expression** `ReleaseInputStream()`


### CXmlReader::CXmlNode::CXmlNode — [L587–591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L587-L591)

`inline CXmlReader::CXmlNode::CXmlNode(void) : m_strNodeName(32), m_strNodeValue(128)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L590) **assignment_expression** `m_eNodeType = XNT_UNDEFINED`


### CXmlReader::CXmlNode::GetNodeType — [L596–599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L596-L599)

`inline CXmlReader::CXmlNode::XML_NODE_TYPE CXmlReader::CXmlNode::GetNodeType(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L598) **return_statement** `return m_eNodeType;`


### CXmlReader::CXmlNode::GetNodeName — [L604–607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L604-L607)

`inline PCTSTR CXmlReader::CXmlNode::GetNodeName(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L606) **cast_expression** `(PCTSTR)m_strNodeName`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L606) **return_statement** `return (PCTSTR)m_strNodeName;`


### CXmlReader::CXmlNode::GetNodeValue — [L612–615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L612-L615)

`inline PCTSTR CXmlReader::CXmlNode::GetNodeValue(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L614) **cast_expression** `(PCTSTR)m_strNodeValue`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L614) **return_statement** `return (PCTSTR)m_strNodeValue;`


### CXmlReader::CXmlNode::GetAttributes — [L620–623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L620-L623)

`inline const CXmlReader::CAttributesList& CXmlReader::CXmlNode::GetAttributes(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L622) **return_statement** `return m_mapAttributes;`


### CXmlReader::GetInputStream — [L628–631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L628-L631)

`inline CInputStream* CXmlReader::GetInputStream(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L630) **call_expression** `m_DecStream.GetInputStream()`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L630) **return_statement** `return m_DecStream.GetInputStream();`


### CXmlReader::GetContentFilter — [L636–639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L636-L639)

`inline DWORD CXmlReader::GetContentFilter(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L638) **return_statement** `return m_dwContentFilter;`


### CXmlReader::SetContentFilter — [L644–648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L644-L648)

`inline void CXmlReader::SetContentFilter(DWORD dwContentFilter)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L646) **assignment_expression** `m_dwContentFilter = dwContentFilter`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L647) **call_expression** `m_XmlParser.ApplyContentFilter()`


### CXmlReader::GetErrorMessage — [L653–656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L653-L656)

`inline PCTSTR CXmlReader::GetErrorMessage(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L655) **return_statement** `return m_pszErrorMessage;`


### CXmlReader::CXmlParser::GetErrorMessage — [L661–664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L661-L664)

`inline PCTSTR CXmlReader::CXmlParser::GetErrorMessage(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L663) **return_statement** `return m_pszErrorMessage;`


### CXmlReader::CXmlInputStream::WriteChar — [L669–673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L669-L673)

`inline void CXmlReader::CXmlInputStream::WriteChar(TCHAR chValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L671) **call_expression** `PrepareBackBuffer(1)`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L672) **call_expression** `UnsafeWriteChar(chValue)`


### CXmlReader::CXmlInputStream::WriteChar — [L679–683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L679-L683)

`inline void CXmlReader::CXmlInputStream::WriteChar(const TCHAR arrChar[2], size_t nCharSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L681) **call_expression** `PrepareBackBuffer(nCharSize)`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L682) **call_expression** `UnsafeWriteChar(arrChar, nCharSize)`


### CXmlReader::CXmlInputStream::PutCharBack — [L688–692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L688-L692)

`inline void CXmlReader::CXmlInputStream::PutCharBack(TCHAR chValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L690) **call_expression** `PrepareBackBuffer(1)`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L691) **call_expression** `UnsafePutCharBack(chValue)`


### CXmlReader::CXmlInputStream::PutCharBack — [L698–702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L698-L702)

`inline void CXmlReader::CXmlInputStream::PutCharBack(const TCHAR arrChar[2], size_t nCharSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L700) **call_expression** `PrepareBackBuffer(nCharSize)`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L701) **call_expression** `UnsafePutCharBack(arrChar, nCharSize)`


### CXmlReader::CXmlInputStream::WriteChars — [L708–712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L708-L712)

`inline void CXmlReader::CXmlInputStream::WriteChars(const TCHAR* pChars, size_t nNumChars)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L710) **call_expression** `PrepareBackBuffer(nNumChars)`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L711) **call_expression** `UnsafeWriteChars(pChars, nNumChars)`


### CXmlReader::CXmlInputStream::PutCharsBack — [L718–722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L718-L722)

`inline void CXmlReader::CXmlInputStream::PutCharsBack(const TCHAR* pChars, size_t nNumChars)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L720) **call_expression** `PrepareBackBuffer(nNumChars)`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L721) **call_expression** `UnsafePutCharsBack(pChars, nNumChars)`


### CXmlReader::CXmlParser::PutCharToStream — [L728–731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L728-L731)

`inline void CXmlReader::CXmlParser::PutCharToStream(CStrStream& rOutputStream, TCHAR chValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L730) **binary_expression** `rOutputStream << chValue`


### CXmlReader::CXmlParser::PutCharToStream — [L738–744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L738-L744)

`inline void CXmlReader::CXmlParser::PutCharToStream(CStrStream& rOutputStream, const TCHAR arrChar[2], size_t nCharSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L740) **binary_expression** `nCharSize <= 2`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L740) **binary_expression** `nCharSize > 0`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L740) **binary_expression** `nCharSize > 0 && nCharSize <= 2`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L740) **call_expression** `_ASSERTE(nCharSize > 0 && nCharSize <= 2)`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L741) **binary_expression** `rOutputStream << arrChar[0]`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L742) **binary_expression** `nCharSize > 1`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L742) **if_statement** `if (nCharSize > 1)`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L743) **binary_expression** `rOutputStream << arrChar[1]`


### CXmlReader::CXmlParser::PutCharsToStream — [L751–755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L751-L755)

`inline void CXmlReader::CXmlParser::PutCharsToStream(CStrStream& rOutputStream, const TCHAR* pChars, size_t nNumChars)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L753) **binary_expression** `nCharNum < nNumChars`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L753) **for_statement** `for (size_t nCharNum = 0; nCharNum < nNumChars; ++nCharNum)`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L753) **init_declarator** `nCharNum = 0`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L753) **update_expression** `++nCharNum`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L754) **binary_expression** `rOutputStream << pChars[nCharNum]`


### CXmlReader::CXmlParser::XmlElementHandler — [L762–765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L762-L765)

`inline CXmlReader::XML_RESULT CXmlReader::CXmlParser::XmlElementHandler(CXmlNode& rXmlNode, PVOID /*pParam*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L764) **call_expression** `TagHandler(rXmlNode, TT_ELEMENT)`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L764) **return_statement** `return TagHandler(rXmlNode, TT_ELEMENT);`


### CXmlReader::CXmlParser::ProcInstrHandler — [L772–775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L772-L775)

`inline CXmlReader::XML_RESULT CXmlReader::CXmlParser::ProcInstrHandler(CXmlNode& rXmlNode, PVOID /*pParam*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L774) **call_expression** `TagHandler(rXmlNode, TT_PROCINSTR)`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L774) **return_statement** `return TagHandler(rXmlNode, TT_PROCINSTR);`


### CXmlReader::CAttributesList::GetCount — [L780–783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L780-L783)

`inline size_t CXmlReader::CAttributesList::GetCount(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L782) **call_expression** `CAttributesListBase::GetCount()`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L782) **return_statement** `return CAttributesListBase::GetCount();`


### CXmlReader::CAttributesList::IsEmpty — [L788–791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L788-L791)

`inline bool CXmlReader::CAttributesList::IsEmpty(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L790) **call_expression** `CAttributesListBase::IsEmpty()`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L790) **return_statement** `return CAttributesListBase::IsEmpty();`


### CXmlReader::CAttributesList::GetAt — [L797–801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L797-L801)

`inline PCTSTR CXmlReader::CAttributesList::GetAt(PCTSTR pszName) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L799) **call_expression** `CAttributesListBase::Lookup(CStrStream(pszName))`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L799) **call_expression** `CStrStream(pszName)`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L799) **init_declarator** `* pStrStream = CAttributesListBase::Lookup(CStrStream(pszName))`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L800) **binary_expression** `(PCTSTR)*pStrStream`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L800) **binary_expression** `pStrStream != NULL`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L800) **conditional_expression** `pStrStream != NULL ? (PCTSTR)*pStrStream : NULL`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L800) **return_statement** `return (pStrStream != NULL ? (PCTSTR)*pStrStream : NULL);`


### CXmlReader::CAttributesList::operator[] — [L807–810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L807-L810)

`inline PCTSTR CXmlReader::CAttributesList::operator[](PCTSTR pszName) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L809) **call_expression** `GetAt(pszName)`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L809) **return_statement** `return GetAt(pszName);`


### CXmlReader::CAttributesList::GetStartPosition — [L815–818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L815-L818)

`inline CXmlReader::CAttributesList::POSITION CXmlReader::CAttributesList::GetStartPosition(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L817) **call_expression** `CAttributesListBase::GetStartPosition()`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L817) **return_statement** `return CAttributesListBase::GetStartPosition();`


### CXmlReader::CAttributesList::GetNextPosition — [L824–827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L824-L827)

`inline CXmlReader::CAttributesList::POSITION CXmlReader::CAttributesList::GetNextPosition(const POSITION& pos) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L826) **call_expression** `CAttributesListBase::GetNextPosition(pos)`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L826) **return_statement** `return CAttributesListBase::GetNextPosition(pos);`


### CXmlReader::CAttributesList::GetNameAt — [L833–836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L833-L836)

`inline PCTSTR CXmlReader::CAttributesList::GetNameAt(const POSITION& pos)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L835) **call_expression** `CAttributesListBase::GetKeyAt(pos)`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L835) **cast_expression** `(PCTSTR)CAttributesListBase::GetKeyAt(pos)`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L835) **return_statement** `return (PCTSTR)CAttributesListBase::GetKeyAt(pos);`


### CXmlReader::CAttributesList::GetValueAt — [L842–845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L842-L845)

`inline PCTSTR CXmlReader::CAttributesList::GetValueAt(const POSITION& pos)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L844) **call_expression** `CAttributesListBase::GetDataAt(pos)`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L844) **cast_expression** `(PCTSTR)CAttributesListBase::GetDataAt(pos)`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L844) **return_statement** `return (PCTSTR)CAttributesListBase::GetDataAt(pos);`


### CXmlReader::CXmlInputStream::IsBackBufferEmpty — [L850–853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L850-L853)

`inline bool CXmlReader::CXmlInputStream::IsBackBufferEmpty(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L852) **binary_expression** `m_nBackBufferReadPos == m_nBackBufferWritePos`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L852) **return_statement** `return (m_nBackBufferReadPos == m_nBackBufferWritePos);`


### CXmlReader::CXmlInputStream::GetBackBufferLength — [L858–863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L858-L863)

`inline size_t CXmlReader::CXmlInputStream::GetBackBufferLength(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L860) **binary_expression** `m_nBackBufferReadPos <= m_nBackBufferWritePos`
- [L860–862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L860-L862) **conditional_expression** `m_nBackBufferReadPos <= m_nBackBufferWritePos ? m_nBackBufferWritePos - m_nBackBufferReadPos : m_nBackBufferSize - m_nBackBufferReadPos + m_nBackBufferWritePos`
- [L860–862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L860-L862) **return_statement** `return (m_nBackBufferReadPos <= m_nBackBufferWritePos ? m_nBackBufferWritePos - m_nBackBufferReadPos : m_nBackBufferSize - m_nBackBufferReadPos + m_nBackBufferWritePos);`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L861) **binary_expression** `m_nBackBufferWritePos - m_nBackBufferReadPos`
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L862) **binary_expression** `m_nBackBufferSize - m_nBackBufferReadPos`
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L862) **binary_expression** `m_nBackBufferSize - m_nBackBufferReadPos + m_nBackBufferWritePos`


### CXmlReader::CXmlInputStream::UnsafeCutChars — [L868–872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L868-L872)

`inline void CXmlReader::CXmlInputStream::UnsafeCutChars(size_t nNumChars)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L870) **binary_expression** `GetBackBufferLength() >= nNumChars`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L870) **call_expression** `GetBackBufferLength()`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L870) **call_expression** `_ASSERTE(GetBackBufferLength() >= nNumChars)`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L871) **assignment_expression** `m_nBackBufferWritePos = (m_nBackBufferWritePos - nNumChars + m_nBackBufferSize) % m_nBackBufferSize`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L871) **binary_expression** `(m_nBackBufferWritePos - nNumChars + m_nBackBufferSize) % m_nBackBufferSize`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L871) **binary_expression** `m_nBackBufferWritePos - nNumChars`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L871) **binary_expression** `m_nBackBufferWritePos - nNumChars + m_nBackBufferSize`


### CXmlReader::CXmlInputStream::UnsafeSkipChars — [L877–882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L877-L882)

`inline void CXmlReader::CXmlInputStream::UnsafeSkipChars(size_t nNumChars)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L879) **binary_expression** `GetBackBufferLength() >= nNumChars`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L879) **call_expression** `GetBackBufferLength()`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L879) **call_expression** `_ASSERTE(GetBackBufferLength() >= nNumChars)`
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L880) **assignment_expression** `m_nBackBufferReadPos += nNumChars`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L881) **assignment_expression** `m_nBackBufferReadPos %= m_nBackBufferSize`


### CXmlReader::CXmlInputStream::UnsafeWriteChar — [L887–892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L887-L892)

`inline void CXmlReader::CXmlInputStream::UnsafeWriteChar(TCHAR chValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L889) **binary_expression** `GetBackBufferLength() < m_nBackBufferSize`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L889) **call_expression** `GetBackBufferLength()`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L889) **call_expression** `_ASSERTE(GetBackBufferLength() < m_nBackBufferSize)`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L890) **assignment_expression** `m_pBackBuffer[m_nBackBufferWritePos] = chValue`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L891) **assignment_expression** `m_nBackBufferWritePos = (m_nBackBufferWritePos + 1) % m_nBackBufferSize`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L891) **binary_expression** `(m_nBackBufferWritePos + 1) % m_nBackBufferSize`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L891) **binary_expression** `m_nBackBufferWritePos + 1`


### CXmlReader::CXmlInputStream::UnsafeWriteChar — [L898–904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L898-L904)

`inline void CXmlReader::CXmlInputStream::UnsafeWriteChar(const TCHAR arrChar[2], size_t nCharSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L900) **binary_expression** `nCharSize < 2`
- [L900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L900) **binary_expression** `nCharSize >= 0`
- [L900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L900) **binary_expression** `nCharSize >= 0 && nCharSize < 2`
- [L900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L900) **call_expression** `_ASSERTE(nCharSize >= 0 && nCharSize < 2)`
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L901) **call_expression** `UnsafeWriteChar(arrChar[0])`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L902) **binary_expression** `nCharSize > 1`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L902) **if_statement** `if (nCharSize > 1)`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L903) **call_expression** `UnsafeWriteChar(arrChar[1])`


### CXmlReader::CXmlInputStream::UnsafePutCharBack — [L909–914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L909-L914)

`inline void CXmlReader::CXmlInputStream::UnsafePutCharBack(TCHAR chValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L911) **binary_expression** `GetBackBufferLength() < m_nBackBufferSize`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L911) **call_expression** `GetBackBufferLength()`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L911) **call_expression** `_ASSERTE(GetBackBufferLength() < m_nBackBufferSize)`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L912) **assignment_expression** `m_nBackBufferReadPos = (m_nBackBufferReadPos - 1 + m_nBackBufferSize) % m_nBackBufferSize`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L912) **binary_expression** `(m_nBackBufferReadPos - 1 + m_nBackBufferSize) % m_nBackBufferSize`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L912) **binary_expression** `m_nBackBufferReadPos - 1`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L912) **binary_expression** `m_nBackBufferReadPos - 1 + m_nBackBufferSize`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L913) **assignment_expression** `m_pBackBuffer[m_nBackBufferReadPos] = chValue`


### CXmlReader::CXmlInputStream::UnsafePutCharBack — [L920–926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L920-L926)

`inline void CXmlReader::CXmlInputStream::UnsafePutCharBack(const TCHAR arrChar[2], size_t nCharSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L922) **binary_expression** `nCharSize < 2`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L922) **binary_expression** `nCharSize >= 0`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L922) **binary_expression** `nCharSize >= 0 && nCharSize < 2`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L922) **call_expression** `_ASSERTE(nCharSize >= 0 && nCharSize < 2)`
- [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L923) **binary_expression** `nCharSize > 1`
- [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L923) **if_statement** `if (nCharSize > 1)`
- [L924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L924) **call_expression** `UnsafePutCharBack(arrChar[1])`
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L925) **call_expression** `UnsafePutCharBack(arrChar[0])`


### CXmlReader::CXmlInputStream::UnsafeWriteChars — [L932–936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L932-L936)

`inline void CXmlReader::CXmlInputStream::UnsafeWriteChars(const TCHAR* pChars, size_t nNumChars)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L934) **binary_expression** `nCharPos < nNumChars`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L934) **for_statement** `for (size_t nCharPos = 0; nCharPos < nNumChars; ++nCharPos)`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L934) **init_declarator** `nCharPos = 0`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L934) **update_expression** `++nCharPos`
- [L935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L935) **call_expression** `UnsafeWriteChar(pChars[nCharPos])`


### CXmlReader::CXmlInputStream::UnsafePutCharsBack — [L942–949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L942-L949)

`inline void CXmlReader::CXmlInputStream::UnsafePutCharsBack(const TCHAR* pChars, size_t nNumChars)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L944) **binary_expression** `nNumChars > 0`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L944) **if_statement** `if (nNumChars > 0)`
- [L946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L946) **binary_expression** `nCharPos >= 0`
- [L946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L946) **binary_expression** `nNumChars - 1`
- [L946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L946) **for_statement** `for (size_t nCharPos = nNumChars - 1; nCharPos >= 0; --nCharPos)`
- [L946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L946) **init_declarator** `nCharPos = nNumChars - 1`
- [L946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L946) **update_expression** `--nCharPos`
- [L947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L947) **call_expression** `UnsafePutCharBack(pChars[nCharPos])`


### CXmlReader::CXmlParser::ReadUntil — [L956–959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L956-L959)

`inline CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadUntil(CStrStream& rOutputStream, PCTSTR pszTerminator)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L958) **call_expression** `ReadUntilEx(&rOutputStream, pszTerminator)`
- [L958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L958) **return_statement** `return ReadUntilEx(&rOutputStream, pszTerminator);`


### CXmlReader::CXmlParser::SkipUntil — [L965–968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L965-L968)

`inline CXmlReader::XML_RESULT CXmlReader::CXmlParser::SkipUntil(PCTSTR pszTerminator)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L967) **call_expression** `ReadUntilEx(NULL, pszTerminator)`
- [L967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L967) **return_statement** `return ReadUntilEx(NULL, pszTerminator);`


### CXmlReader::CXmlParser::ReadName — [L974–977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L974-L977)

`inline CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadName(CStrStream& rOutputStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L976) **call_expression** `ReadNameEx(&rOutputStream)`
- [L976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L976) **return_statement** `return ReadNameEx(&rOutputStream);`


### CXmlReader::CXmlParser::SkipName — [L982–985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L982-L985)

`inline CXmlReader::XML_RESULT CXmlReader::CXmlParser::SkipName(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L984) **call_expression** `ReadNameEx(NULL)`
- [L984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L984) **return_statement** `return ReadNameEx(NULL);`


### CXmlReader::CXmlParser::ReadString — [L991–994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L991-L994)

`inline CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadString(CStrStream& rOutputStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L993) **call_expression** `ReadStringEx(&rOutputStream)`
- [L993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L993) **return_statement** `return ReadStringEx(&rOutputStream);`


### CXmlReader::CXmlParser::SkipString — [L999–1002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L999-L1002)

`inline CXmlReader::XML_RESULT CXmlReader::CXmlParser::SkipString(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1001) **call_expression** `ReadStringEx(NULL)`
- [L1001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1001) **return_statement** `return ReadStringEx(NULL);`


### CXmlReader::CXmlParser::ReadText — [L1010–1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1010-L1013)

`inline CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadText(CStrStream& rOutputStream, PCTSTR pszTerminators, bool bInAttribute)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1012) **call_expression** `ReadTextEx(&rOutputStream, pszTerminators, bInAttribute)`
- [L1012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1012) **return_statement** `return ReadTextEx(&rOutputStream, pszTerminators, bInAttribute);`


### CXmlReader::CXmlInputStream::CXmlInputStream — [L1015–1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1015-L1019)

`inline CXmlReader::CXmlInputStream::CXmlInputStream(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1017) **call_expression** `InitBackBuffer()`
- [L1018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1018) **assignment_expression** `m_pInputStream = NULL`


### CXmlReader::CXmlInputStream::CXmlInputStream — [L1024–1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1024-L1028)

`inline CXmlReader::CXmlInputStream::CXmlInputStream(CCharInputStream* pInputStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1026) **call_expression** `InitBackBuffer()`
- [L1027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1027) **call_expression** `SetInputStream(pInputStream)`


### CXmlReader::CXmlInputStream::GetInputStream — [L1033–1036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1033-L1036)

`inline CCharInputStream* CXmlReader::CXmlInputStream::GetInputStream(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1035) **return_statement** `return m_pInputStream;`


### CXmlReader::CXmlInputStream::~CXmlInputStream — [L1038–1041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1038-L1041)

`inline CXmlReader::CXmlInputStream::~CXmlInputStream()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1040) **delete_expression** `delete[] m_pBackBuffer`


### CXmlReader::CXmlInputStream::GetDecoder — [L1046–1050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1046-L1050)

`inline CBaseDecoder* CXmlReader::CXmlInputStream::GetDecoder(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1048) **binary_expression** `m_pInputStream != NULL`
- [L1048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1048) **call_expression** `_ASSERTE(m_pInputStream != NULL)`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1049) **call_expression** `m_pInputStream->GetDecoder()`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1049) **return_statement** `return m_pInputStream->GetDecoder();`


### CXmlReader::CXmlInputStream::SetDecoder — [L1056–1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1056-L1060)

`inline bool CXmlReader::CXmlInputStream::SetDecoder(CBaseDecoder* pDecoder)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1058) **binary_expression** `m_pInputStream != NULL`
- [L1058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1058) **call_expression** `_ASSERTE(m_pInputStream != NULL)`
- [L1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1059) **call_expression** `m_pInputStream->SetDecoder(pDecoder)`
- [L1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1059) **return_statement** `return m_pInputStream->SetDecoder(pDecoder);`


### CXmlReader::CXmlInputStream::GetName — [L1067–1071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1067-L1071)

`inline bool CXmlReader::CXmlInputStream::GetName(PTSTR pszName, size_t nNameSize) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1069) **binary_expression** `m_pInputStream != NULL`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1069) **call_expression** `_ASSERTE(m_pInputStream != NULL)`
- [L1070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1070) **call_expression** `m_pInputStream->GetName(pszName, nNameSize)`
- [L1070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1070) **return_statement** `return m_pInputStream->GetName(pszName, nNameSize);`


### CXmlReader::CXmlParser::ReadChar — [L1077–1080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1077-L1080)

`inline size_t CXmlReader::CXmlParser::ReadChar(TCHAR arrChar[2])`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1079) **call_expression** `m_rXmlInputStream.ReadChar(arrChar)`
- [L1079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1079) **return_statement** `return m_rXmlInputStream.ReadChar(arrChar);`


### CXmlReader::CXmlParser::PrepareBackBuffer — [L1086–1089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1086-L1089)

`inline void CXmlReader::CXmlParser::PrepareBackBuffer(size_t nNumChars)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1088) **call_expression** `m_rXmlInputStream.PrepareBackBuffer(nNumChars)`


### CXmlReader::CXmlParser::PutCharBack — [L1094–1097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1094-L1097)

`inline void CXmlReader::CXmlParser::PutCharBack(TCHAR chValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1096) **call_expression** `m_rXmlInputStream.PutCharBack(chValue)`


### CXmlReader::CXmlParser::PutCharBack — [L1103–1106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1103-L1106)

`inline void CXmlReader::CXmlParser::PutCharBack(const TCHAR arrChar[2], size_t nCharSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1105) **call_expression** `m_rXmlInputStream.PutCharBack(arrChar, nCharSize)`


### CXmlReader::CXmlParser::PutCharsBack — [L1112–1115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1112-L1115)

`inline void CXmlReader::CXmlParser::PutCharsBack(const TCHAR* pChars, size_t nNumChars)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1114) **call_expression** `m_rXmlInputStream.PutCharsBack(pChars, nNumChars)`


### CXmlReader::CXmlParser::UnsafePutCharBack — [L1120–1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1120-L1123)

`inline void CXmlReader::CXmlParser::UnsafePutCharBack(TCHAR chValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1122) **call_expression** `m_rXmlInputStream.UnsafePutCharBack(chValue)`


### CXmlReader::CXmlParser::UnsafePutCharBack — [L1129–1132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1129-L1132)

`inline void CXmlReader::CXmlParser::UnsafePutCharBack(const TCHAR arrChar[2], size_t nCharSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1131) **call_expression** `m_rXmlInputStream.UnsafePutCharBack(arrChar, nCharSize)`


### CXmlReader::CXmlParser::UnsafePutCharsBack — [L1138–1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1138-L1141)

`inline void CXmlReader::CXmlParser::UnsafePutCharsBack(const TCHAR* pChars, size_t nNumChars)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1140) **call_expression** `m_rXmlInputStream.UnsafePutCharsBack(pChars, nNumChars)`


### CXmlReader::CXmlSearchTable::CXmlSearchTable — [L1143–1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1143-L1146)

`inline CXmlReader::CXmlSearchTable::CXmlSearchTable(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1145) **call_expression** `SetSearchTable(NULL, 0)`


### CXmlReader::CXmlSearchTable::CXmlSearchTable — [L1152–1155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1152-L1155)

`inline CXmlReader::CXmlSearchTable::CXmlSearchTable(CXmlSearchParams arrSearchParams[], size_t nNumParams)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1154) **call_expression** `SetSearchTable(arrSearchParams, nNumParams)`


### CXmlReader::CXmlInputStream::PutCharsBack — [L1160–1163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1160-L1163)

`inline void CXmlReader::CXmlInputStream::PutCharsBack(PCTSTR pszString)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1162) **call_expression** `PutCharsBack(pszString, _tcslen(pszString))`
- [L1162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1162) **call_expression** `_tcslen(pszString)`


### CXmlReader::CXmlInputStream::PutCharsBack — [L1168–1171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1168-L1171)

`inline void CXmlReader::CXmlInputStream::PutCharsBack(const CStrStream& rStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1170) **call_expression** `PutCharsBack((PCTSTR)rStream, rStream.GetLength())`
- [L1170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1170) **call_expression** `rStream.GetLength()`
- [L1170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1170) **cast_expression** `(PCTSTR)rStream`


### CXmlReader::CXmlInputStream::UnsafePutCharsBack — [L1176–1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1176-L1179)

`inline void CXmlReader::CXmlInputStream::UnsafePutCharsBack(PCTSTR pszString)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1178) **call_expression** `UnsafePutCharsBack(pszString, _tcslen(pszString))`
- [L1178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1178) **call_expression** `_tcslen(pszString)`


### CXmlReader::CXmlInputStream::UnsafePutCharsBack — [L1184–1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1184-L1187)

`inline void CXmlReader::CXmlInputStream::UnsafePutCharsBack(const CStrStream& rStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1186) **call_expression** `UnsafePutCharsBack((PCTSTR)rStream, rStream.GetLength())`
- [L1186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1186) **call_expression** `rStream.GetLength()`
- [L1186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1186) **cast_expression** `(PCTSTR)rStream`


### CXmlReader::CXmlInputStream::WriteChars — [L1192–1195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1192-L1195)

`inline void CXmlReader::CXmlInputStream::WriteChars(PCTSTR pszString)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1194) **call_expression** `WriteChars(pszString, _tcslen(pszString))`
- [L1194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1194) **call_expression** `_tcslen(pszString)`


### CXmlReader::CXmlInputStream::WriteChars — [L1200–1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1200-L1203)

`inline void CXmlReader::CXmlInputStream::WriteChars(const CStrStream& rStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1202) **call_expression** `WriteChars((PCTSTR)rStream, rStream.GetLength())`
- [L1202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1202) **call_expression** `rStream.GetLength()`
- [L1202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1202) **cast_expression** `(PCTSTR)rStream`


### CXmlReader::CXmlInputStream::UnsafeWriteChars — [L1208–1211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1208-L1211)

`inline void CXmlReader::CXmlInputStream::UnsafeWriteChars(PCTSTR pszString)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1210) **call_expression** `UnsafeWriteChars(pszString, _tcslen(pszString))`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1210) **call_expression** `_tcslen(pszString)`


### CXmlReader::CXmlInputStream::UnsafeWriteChars — [L1216–1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1216-L1219)

`inline void CXmlReader::CXmlInputStream::UnsafeWriteChars(const CStrStream& rStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1218) **call_expression** `UnsafeWriteChars((PCTSTR)rStream, rStream.GetLength())`
- [L1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1218) **call_expression** `rStream.GetLength()`
- [L1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1218) **cast_expression** `(PCTSTR)rStream`


### CXmlReader::CXmlParser::PutCharsBack — [L1224–1227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1224-L1227)

`inline void CXmlReader::CXmlParser::PutCharsBack(PCTSTR pszString)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1226) **call_expression** `m_rXmlInputStream.PutCharsBack(pszString)`


### CXmlReader::CXmlParser::PutCharsBack — [L1232–1235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1232-L1235)

`inline void CXmlReader::CXmlParser::PutCharsBack(const CStrStream& rStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1234) **call_expression** `m_rXmlInputStream.PutCharsBack(rStream)`


### CXmlReader::CXmlParser::UnsafePutCharsBack — [L1240–1243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1240-L1243)

`inline void CXmlReader::CXmlParser::UnsafePutCharsBack(PCTSTR pszString)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1242) **call_expression** `m_rXmlInputStream.UnsafePutCharsBack(pszString)`


### CXmlReader::CXmlParser::UnsafePutCharsBack — [L1248–1251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1248-L1251)

`inline void CXmlReader::CXmlParser::UnsafePutCharsBack(const CStrStream& rStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1250) **call_expression** `m_rXmlInputStream.UnsafePutCharsBack(rStream)`


### CXmlReader::CXmlParser::DeleteSearchTables — [L1253–1257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1253-L1257)

`inline void CXmlReader::CXmlParser::DeleteSearchTables(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1255) **delete_expression** `delete[] m_arrXmlSearchParams`
- [L1256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1256) **delete_expression** `delete[] m_arrDtdSearchParams`


### CXmlReader::CXmlParser::~CXmlParser — [L1259–1262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1259-L1262)

`inline CXmlReader::CXmlParser::~CXmlParser(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1261) **call_expression** `DeleteSearchTables()`


### CXmlReader::CXmlParser::ReadNextDtdNode — [L1268–1271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1268-L1271)

`inline CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadNextDtdNode(CXmlNode& rXmlNode)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1270) **call_expression** `ReadNextDtdNode(rXmlNode, true)`
- [L1270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1270) **return_statement** `return ReadNextDtdNode(rXmlNode, true);`


### CXmlReader::CXmlParser::ReadDtdNodes — [L1276–1279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1276-L1279)

`inline CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadDtdNodes(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1278) **call_expression** `ReadDtdNodes(true)`
- [L1278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1278) **return_statement** `return ReadDtdNodes(true);`


### CXmlReader::CXmlParser::ReadNextDtdNode — [L1286–1289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1286-L1289)

`inline CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadNextDtdNode(CXmlNode& rXmlNode, bool bProcessingEnabled)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1288) **call_expression** `ReadNextNode(rXmlNode, m_DtdSearchTable, (PVOID)bProcessingEnabled)`
- [L1288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1288) **cast_expression** `(PVOID)bProcessingEnabled`
- [L1288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1288) **return_statement** `return ReadNextNode(rXmlNode, m_DtdSearchTable, (PVOID)bProcessingEnabled);`


### CXmlReader::CXmlParser::ReadNextXmlNode — [L1295–1298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1295-L1298)

`inline CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadNextXmlNode(CXmlNode& rXmlNode)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1297) **call_expression** `ReadNextNode(rXmlNode, m_XmlSearchTable, NULL)`
- [L1297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1297) **return_statement** `return ReadNextNode(rXmlNode, m_XmlSearchTable, NULL);`


### CXmlReader::CXmlInputStream::CheckEncoding — [L1303–1307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1303-L1307)

`inline bool CXmlReader::CXmlInputStream::CheckEncoding()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1305) **binary_expression** `m_pInputStream != NULL`
- [L1305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1305) **call_expression** `_ASSERTE(m_pInputStream != NULL)`
- [L1306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1306) **call_expression** `m_pInputStream->CheckEncoding()`
- [L1306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1306) **return_statement** `return m_pInputStream->CheckEncoding();`


### CXmlReader::CXmlInputStream::CheckEncoding — [L1313–1317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1313-L1317)

`inline bool CXmlReader::CXmlInputStream::CheckEncoding(TEXT_ENCODING eDefaultEncoding)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1315) **binary_expression** `m_pInputStream != NULL`
- [L1315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1315) **call_expression** `_ASSERTE(m_pInputStream != NULL)`
- [L1316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1316) **call_expression** `m_pInputStream->CheckEncoding(eDefaultEncoding)`
- [L1316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1316) **return_statement** `return m_pInputStream->CheckEncoding(eDefaultEncoding);`


### CXmlReader::ReadNext — [L1323–1328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1323-L1328)

`inline int CXmlReader::ReadNext(CXmlNode& rXmlNode)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1325) **call_expression** `m_XmlParser.ReadNextXmlNode(rXmlNode)`
- [L1325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1325) **init_declarator** `nResult = m_XmlParser.ReadNextXmlNode(rXmlNode)`
- [L1326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1326) **assignment_expression** `m_pszErrorMessage = m_XmlParser.m_pszErrorMessage`
- [L1327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1327) **return_statement** `return nResult;`


### CXmlReader::CXmlParser::IsEndOfDocument — [L1333–1336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1333-L1336)

`inline bool CXmlReader::CXmlParser::IsEndOfDocument() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1335) **binary_expression** `(m_eParserState == PS_XML_EPILOGUE \|\| m_eParserState == PS_DTD_DOCUMENT) && m_nNumEntries == 0`
- [L1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1335) **binary_expression** `m_eParserState == PS_DTD_DOCUMENT`
- [L1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1335) **binary_expression** `m_eParserState == PS_XML_EPILOGUE`
- [L1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1335) **binary_expression** `m_eParserState == PS_XML_EPILOGUE \|\| m_eParserState == PS_DTD_DOCUMENT`
- [L1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1335) **binary_expression** `m_nNumEntries == 0`
- [L1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1335) **return_statement** `return ((m_eParserState == PS_XML_EPILOGUE \|\| m_eParserState == PS_DTD_DOCUMENT) && m_nNumEntries == 0);`


### CXmlReader::FreeStdEntries — [L1338–1341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1338-L1341)

`inline void CXmlReader::FreeStdEntries(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1340) **call_expression** `m_mapStdEntities.DeleteAll(true)`


## Call-name cross-reference candidates
- [`ApplyContentFilter`](../../symbols/6b.md#sym-6bfe033859d25fbff78e84633a6d272c9bb36649): [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L647)
- [`CStrStream`](../../symbols/09.md#sym-09f510523493c6d769e4fd0cc97c104d34d9e72c): [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L799)
- [`CheckEncoding`](../../symbols/f9.md#sym-f92cf0afd69f24abe785c57934f7c95208844ed4): [L1306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1306), [L1316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1316)
- [`DeleteAll`](../../symbols/d0.md#sym-d0f7660eebfeaf540723ada3e5df0dfe8036ed06): [L1340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1340)
- [`DeleteSearchTables`](../../symbols/0f.md#sym-0f1b8b1406f49823591c7fc3f986f858b1209a3f): [L1261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1261)
- [`GetAt`](../../symbols/87.md#sym-87a0204a42cc269b84d3956e34a60632083b347a): [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L809)
- [`GetBackBufferLength`](../../symbols/69.md#sym-69c6d8d5f84e5f23ca2ba8bab049d8357f79bba2): [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L870), [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L879), [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L889), [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L911)
- [`GetCount`](../../symbols/81.md#sym-815299f7f5ebb4caa67d646212dcf8f0612c1862): [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L782)
- [`GetDataAt`](../../symbols/f5.md#sym-f51b28655dd9e815b9c76e74f59c43d78825ce29): [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L844)
- [`GetDecoder`](../../symbols/fa.md#sym-fa77fd682fa2d6acd0cd944c0639d9fbea820add): [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1049)
- [`GetInputStream`](../../symbols/af.md#sym-afe3f10d7db8fb81bf61805f31e1ed328938689c): [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L630)
- [`GetKeyAt`](../../symbols/f7.md#sym-f781d255994e42f7741afcccb4567260d2dc807c): [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L835)
- [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L1170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1170), [L1186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1186), [L1202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1202), [L1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1218)
- [`GetName`](../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6): [L1070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1070)
- [`GetNextPosition`](../../symbols/1a.md#sym-1a8476086161dbde39c2e7af3da7410da321a38d): [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L826)
- [`GetStartPosition`](../../symbols/ce.md#sym-ce0f30dac20c4523892af4e83e82198cfb05afcc): [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L817)
- [`InitBackBuffer`](../../symbols/10.md#sym-104834211be2f55f640eafc6b2e98f724c83ad67): [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1017), [L1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1026)
- [`IsEmpty`](../../symbols/00.md#sym-002b9d3672a67b31dde384d5c82b77b20d5c5873): [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L790)
- [`Lookup`](../../symbols/70.md#sym-7015ab4fc4ea24735dbe884238cc1b54bf915eca): [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L799)
- [`PrepareBackBuffer`](../../symbols/60.md#sym-60ec7c484cc7270eec28770738e2d0847b0a5da9): [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L671), [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L681), [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L690), [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L700), [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L710), [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L720), [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1088)
- [`PutCharBack`](../../symbols/11.md#sym-1167486b49d2714faf9490970600bda93ea423fa): [L1096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1096), [L1105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1105)
- [`PutCharsBack`](../../symbols/c0.md#sym-c0c0f6e08481c48e6b408cbe75df5c777bfa1840): [L1114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1114), [L1162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1162), [L1170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1170), [L1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1226), [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1234)
- [`ReadChar`](../../symbols/b3.md#sym-b388ce9346f4326e102ae388cf56e5caf25bbfc1): [L1079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1079)
- [`ReadDtdNodes`](../../symbols/11.md#sym-11c810a85cd11e80944f68a5c62d0605e4684563): [L1278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1278)
- [`ReadNameEx`](../../symbols/48.md#sym-4868768d2c1434f1b943613445ab80fff35488be): [L976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L976), [L984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L984)
- [`ReadNextDtdNode`](../../symbols/89.md#sym-890927b45f45edd209c8369fb866969f9dd3b99a): [L1270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1270)
- [`ReadNextNode`](../../symbols/a9.md#sym-a9fece72d87e7e35bcdec5edfe3bbf569bada70d): [L1288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1288), [L1297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1297)
- [`ReadNextXmlNode`](../../symbols/ac.md#sym-acc6fd9c14e1b2de6c1bbd951f735b0580dd83dd): [L1325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1325)
- [`ReadStringEx`](../../symbols/5a.md#sym-5a22de300565d0bc3680d222bfe33d2f8932874e): [L993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L993), [L1001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1001)
- [`ReadTextEx`](../../symbols/83.md#sym-83eff0b17e1116a1635b4f5cdad8461625183ee8): [L1012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1012)
- [`ReadUntilEx`](../../symbols/21.md#sym-21bcbb2a9a775d0e0093e06f75cb1cf2b98b4033): [L958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L958), [L967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L967)
- [`ReleaseInputStream`](../../symbols/fd.md#sym-fd6b6c1af2b2d02f86c31d9986159204903da3bc): [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L584)
- [`SetDecoder`](../../symbols/8f.md#sym-8fcbbd6a981143825ccec5f28ee87684db905dda): [L1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1059)
- [`SetInputStream`](../../symbols/19.md#sym-19a487835f435e45f5699dbc07bc3efbb141faf4): [L1027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1027)
- [`SetSearchTable`](../../symbols/ff.md#sym-ffb17cbc4dab5ef30a1d5ee02af8a05fa03aba7d): [L1145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1145), [L1154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1154)
- [`TagHandler`](../../symbols/49.md#sym-49a4b9c340203ed53b3138e5bfed1c70f48a0163): [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L764), [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L774)
- [`UnsafePutCharBack`](../../symbols/d1.md#sym-d1bff842302bddb8051167242014eae46e6ab14a): [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L691), [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L701), [L924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L924), [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L925), [L947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L947), [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1122), [L1131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1131)
- [`UnsafePutCharsBack`](../../symbols/eb.md#sym-eb4caa66b7cd7c96ee5408818714a215a581ac10): [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L721), [L1140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1140), [L1178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1178), [L1186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1186), [L1242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1242), [L1250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1250)
- [`UnsafeWriteChar`](../../symbols/ea.md#sym-eafb70dfa41c2c2a3fd6f5402b366c895c653495): [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L672), [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L682), [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L901), [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L903), [L935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L935)
- [`UnsafeWriteChars`](../../symbols/3c.md#sym-3c7dd1d6ed8a6277e38a97a54af320c5c9aeeadc): [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L711), [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1210), [L1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1218)
- [`WriteChars`](../../symbols/5d.md#sym-5d5219ecf1d08b835d8cd559749533bca4a13a91): [L1194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1194), [L1202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1202)
- [`_ASSERTE`](../../symbols/6a.md#sym-6ad00fc48b4947efa21f10cca3c49c9fdb7623ec): [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L740), [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L870), [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L879), [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L889), [L900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L900), [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L911), [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L922), [L1048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1048), [L1058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1058), [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1069), [L1305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1305), [L1315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1315)
- [`_tcslen`](../../symbols/34.md#sym-34a2517e6dd24e3885de3a7ea3e52c73651e95ab): [L1162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1162), [L1178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1178), [L1194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1194), [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L1210)


## Lexical fallback (review macro or parser coverage)
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L124) `XCF_NONE = 0x00,`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L126) `XCF_COMMENT = 0x01,`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L128) `XCF_CDATA = 0x02,`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L130) `XCF_PROCINSTR = 0x04,`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L132) `XCF_WHITESPACES = 0x08,`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L134) `XCF_ALL = 0xFF`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L141) `XGF_ALLOW_NESTED_ELEMENTS = 0x01,`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L143) `XGF_ALLOW_ELEMENT_END = 0x02`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L151) `explicit CXmlReader(CInputStream* pInputStream);`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L159) `void SetInputStream(CInputStream* pInputStream);`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L161) `CInputStream* GetInputStream(void) const;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L171) `int GotoNextElement(CXmlNode& rXmlNode, DWORD dwGotoFlags = XGF_ALLOW_ELEMENT_END);`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L173) `int GotoNextElementEnd(CXmlNode& rXmlNode, DWORD dwGotoFlags = 0);`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L175) `int GotoNextElement(PCTSTR pszName, CXmlNode& rXmlNode, DWORD dwGotoFlags = XGF_ALLOW_ELEMENT_END);`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L177) `int GotoElement(PCTSTR pszName, CXmlNode& rXmlNode, DWORD dwGotoFlags = XGF_ALLOW_ELEMENT_END);`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L179) `int GotoText(CXmlNode& rXmlNode, DWORD dwGotoFlags = XGF_ALLOW_ELEMENT_END);`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L199) `AM_NONE = 0x00,`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L201) `AM_TEXT = 0x01`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L208) `XMLR_ERROR = -1,`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L210) `XMLR_EOF = 0,`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L212) `XMLR_EOS = +1,`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L214) `XMLR_CONTINUE = +2`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L233) `CXmlInputStream(CCharInputStream* pInputStream);`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L237) `CCharInputStream* GetInputStream(void) const;`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L239) `void SetInputStream(CCharInputStream* pInputStream);`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L241) `CBaseDecoder* GetDecoder(void) const;`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L243) `bool SetDecoder(CBaseDecoder* pDecoder);`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h#L259) `void PutCharsBack(const TCHAR* pChars, size_t nNumChars);`
