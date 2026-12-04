# RanSource/BugTrap/XmlReader.cpp — part 2

[Back to file index](XmlReader.cpp.md)

- [L984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L984) **binary_expression** `(*arrCharType & (C1_ALPHA \| C1_DIGIT)) \|\| *arrChar == _T("<string>") \|\| *arrChar == _T("<string>") \|\| *arrChar == _T("<string>")`
- [L984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L984) **binary_expression** `(*arrCharType & (C1_ALPHA \| C1_DIGIT)) \|\| *arrChar == _T("<string>") \|\| *arrChar == _T("<string>") \|\| *arrChar == _T("<string>") \|\| *arrChar == _T("<string>")`
- [L984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L984) **binary_expression** `*arrChar == _T("<string>")`
- [L984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L984) **binary_expression** `*arrCharType & (C1_ALPHA \| C1_DIGIT)`
- [L984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L984) **binary_expression** `C1_ALPHA \| C1_DIGIT`
- [L984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L984) **call_expression** `_T("<string>")`
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L987) **binary_expression** `pOutputStream != NULL`
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L987) **if_statement** `if (pOutputStream != NULL)`
- [L988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L988) **call_expression** `PutCharToStream(*pOutputStream, arrChar, nCharSize)`
- [L990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L990) **binary_expression** `nCharPos > 0`
- [L990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L990) **if_statement** `if (nCharPos > 0)`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L992) **call_expression** `PutCharBack(arrChar, nCharSize)`
- [L993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L993) **return_statement** `return XMLR_CONTINUE;`
- [L997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L997) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedChars`
- [L998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L998) **return_statement** `return XMLR_ERROR;`
- [L1000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1000) **update_expression** `++nCharPos`


### CXmlReader::CAttributesList::CaselessGetAt — [L1008–1018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1008-L1018)

`PCTSTR CXmlReader::CAttributesList::CaselessGetAt(PCTSTR pszName) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1010) **call_expression** `GetStartPosition()`
- [L1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1010) **init_declarator** `posAttr = GetStartPosition()`
- [L1011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1011) **binary_expression** `posAttr != NULL`
- [L1011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1011) **while_statement** `while (posAttr != NULL)`
- [L1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1013) **binary_expression** `_tcsicmp(GetNameAt(posAttr), pszName) == 0`
- [L1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1013) **call_expression** `GetNameAt(posAttr)`
- [L1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1013) **call_expression** `_tcsicmp(GetNameAt(posAttr), pszName)`
- [L1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1013) **if_statement** `if (_tcsicmp(GetNameAt(posAttr), pszName) == 0)`
- [L1014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1014) **call_expression** `GetValueAt(posAttr)`
- [L1014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1014) **return_statement** `return GetValueAt(posAttr);`
- [L1015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1015) **assignment_expression** `posAttr = GetNextPosition(posAttr)`
- [L1015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1015) **call_expression** `GetNextPosition(posAttr)`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1017) **return_statement** `return NULL;`


### CXmlReader::CXmlParser::TagHandler — [L1025–1209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1025-L1209)

`CXmlReader::XML_RESULT CXmlReader::CXmlParser::TagHandler(CXmlNode& rXmlNode, TAG_TYPE eTagType)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1027) **binary_expression** `rXmlNode.m_eNodeType == CXmlNode::XNT_UNDEFINED`
- [L1027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1027) **call_expression** `_ASSERTE(rXmlNode.m_eNodeType == CXmlNode::XNT_UNDEFINED)`
- [L1030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1030) **call_expression** `ReadChar(arrChar, true)`
- [L1030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1030) **init_declarator** `nCharSize = ReadChar(arrChar, true)`
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1031) **binary_expression** `nCharSize == 0`
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1031) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1031) **binary_expression** `nCharSize == MAXSIZE_T`
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1031) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1032) **return_statement** `return XMLR_ERROR;`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1033) **binary_expression** `*arrChar == _T("<string>")`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1033) **call_expression** `_T("<string>")`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1033) **if_statement** `if (*arrChar == _T("<string>"))`
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1035) **binary_expression** `m_eParserState != PS_XML_DOCUMENT`
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1035) **if_statement** `if (m_eParserState != PS_XML_DOCUMENT)`
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1037) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedToken`
- [L1038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1038) **return_statement** `return XMLR_ERROR;`
- [L1040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1040) **binary_expression** `eTagType != TT_ELEMENT`
- [L1040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1040) **if_statement** `if (eTagType != TT_ELEMENT)`
- [L1042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1042) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedChars`
- [L1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1043) **return_statement** `return XMLR_ERROR;`
- [L1045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1045) **assignment_expression** `rXmlNode.m_eNodeType = CXmlNode::XNT_ELEMENT_END`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1049) **switch_statement** `switch (eTagType)`
- [L1051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1051) **case_statement** `case TT_ELEMENT`
- [L1052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1052) **binary_expression** `m_eParserState != PS_XML_UNDEFINED`
- [L1052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1052) **if_statement** `if (m_eParserState != PS_XML_UNDEFINED && m_eParserState != PS_XML_PROLOGUE && m_eParserState != PS_XML_DOCUMENT)`
- [L1052–1053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1052-L1053) **binary_expression** `m_eParserState != PS_XML_UNDEFINED && m_eParserState != PS_XML_PROLOGUE`
- [L1052–1054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1052-L1054) **binary_expression** `m_eParserState != PS_XML_UNDEFINED && m_eParserState != PS_XML_PROLOGUE && m_eParserState != PS_XML_DOCUMENT`
- [L1053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1053) **binary_expression** `m_eParserState != PS_XML_PROLOGUE`
- [L1054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1054) **binary_expression** `m_eParserState != PS_XML_DOCUMENT`
- [L1056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1056) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedToken`
- [L1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1057) **return_statement** `return XMLR_ERROR;`
- [L1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1059) **assignment_expression** `rXmlNode.m_eNodeType = CXmlNode::XNT_ELEMENT_BEGIN`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1060) **break_statement** `break;`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1061) **case_statement** `case TT_PROCINSTR`
- [L1062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1062) **binary_expression** `m_eParserState != PS_XML_UNDEFINED`
- [L1062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1062) **if_statement** `if (m_eParserState != PS_XML_UNDEFINED && m_eParserState != PS_XML_PROLOGUE && m_eParserState != PS_XML_DOCUMENT && m_eParserState != PS_XML_EPILOGUE && m_eParserState != PS_DTD_UNDEFINED && m_eParserState != PS_DTD_DOCUMENT && m_eParserState != PS_EMBEDDED_DTD)`
- [L1062–1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1062-L1063) **binary_expression** `m_eParserState != PS_XML_UNDEFINED && m_eParserState != PS_XML_PROLOGUE`
- [L1062–1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1062-L1064) **binary_expression** `m_eParserState != PS_XML_UNDEFINED && m_eParserState != PS_XML_PROLOGUE && m_eParserState != PS_XML_DOCUMENT`
- [L1062–1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1062-L1065) **binary_expression** `m_eParserState != PS_XML_UNDEFINED && m_eParserState != PS_XML_PROLOGUE && m_eParserState != PS_XML_DOCUMENT && m_eParserState != PS_XML_EPILOGUE`
- [L1062–1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1062-L1066) **binary_expression** `m_eParserState != PS_XML_UNDEFINED && m_eParserState != PS_XML_PROLOGUE && m_eParserState != PS_XML_DOCUMENT && m_eParserState != PS_XML_EPILOGUE && m_eParserState != PS_DTD_UNDEFINED`
- [L1062–1067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1062-L1067) **binary_expression** `m_eParserState != PS_XML_UNDEFINED && m_eParserState != PS_XML_PROLOGUE && m_eParserState != PS_XML_DOCUMENT && m_eParserState != PS_XML_EPILOGUE && m_eParserState != PS_DTD_UNDEFINED && m_eParserState != PS_DTD_DOCUMENT`
- [L1062–1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1062-L1068) **binary_expression** `m_eParserState != PS_XML_UNDEFINED && m_eParserState != PS_XML_PROLOGUE && m_eParserState != PS_XML_DOCUMENT && m_eParserState != PS_XML_EPILOGUE && m_eParserState != PS_DTD_UNDEFINED && m_eParserState != PS_DTD_DOCUMENT && m_eParserState != PS_EMBEDDED_DTD`
- [L1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1063) **binary_expression** `m_eParserState != PS_XML_PROLOGUE`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1064) **binary_expression** `m_eParserState != PS_XML_DOCUMENT`
- [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1065) **binary_expression** `m_eParserState != PS_XML_EPILOGUE`
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1066) **binary_expression** `m_eParserState != PS_DTD_UNDEFINED`
- [L1067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1067) **binary_expression** `m_eParserState != PS_DTD_DOCUMENT`
- [L1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1068) **binary_expression** `m_eParserState != PS_EMBEDDED_DTD`
- [L1070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1070) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedToken`
- [L1071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1071) **return_statement** `return XMLR_ERROR;`
- [L1073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1073) **assignment_expression** `rXmlNode.m_eNodeType = CXmlNode::XNT_PROCINSTR`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1074) **break_statement** `break;`
- [L1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1075) **case_statement** `default`
- [L1076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1076) **call_expression** `_ASSERT(FALSE)`
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1077) **assignment_expression** `m_pszErrorMessage = g_pszXmlInternalError`
- [L1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1078) **return_statement** `return XMLR_ERROR;`
- [L1080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1080) **call_expression** `PutCharBack(arrChar, nCharSize)`
- [L1082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1082) **assignment_expression** `eResult = ReadName(rXmlNode.m_strNodeName)`
- [L1082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1082) **call_expression** `ReadName(rXmlNode.m_strNodeName)`
- [L1083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1083) **binary_expression** `eResult != XMLR_CONTINUE`
- [L1083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1083) **if_statement** `if (eResult != XMLR_CONTINUE)`
- [L1084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1084) **return_statement** `return XMLR_ERROR;`
- [L1085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1085) **for_statement** `for (;;)`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1087) **assignment_expression** `nCharSize = ReadNonSpaceChar(arrChar)`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1087) **call_expression** `ReadNonSpaceChar(arrChar)`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1088) **binary_expression** `nCharSize == 0`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1088) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1088) **binary_expression** `nCharSize == MAXSIZE_T`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1088) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L1089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1089) **return_statement** `return XMLR_ERROR;`
- [L1090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1090) **init_declarator** `& arrOpenElements = m_rReader.m_arrOpenElements`
- [L1091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1091) **switch_statement** `switch (eTagType)`
- [L1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1093) **case_statement** `case TT_ELEMENT`
- [L1094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1094) **binary_expression** `*arrChar == _T("<string>")`
- [L1094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1094) **call_expression** `_T("<string>")`
- [L1094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1094) **if_statement** `if (*arrChar == _T("<string>"))`
- [L1096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1096) **binary_expression** `rXmlNode.m_eNodeType == CXmlNode::XNT_ELEMENT_END`
- [L1096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1096) **if_statement** `if (rXmlNode.m_eNodeType == CXmlNode::XNT_ELEMENT_END)`
- [L1098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1098) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedChars`
- [L1099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1099) **return_statement** `return XMLR_ERROR;`
- [L1101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1101) **assignment_expression** `rXmlNode.m_eNodeType = CXmlNode::XNT_ELEMENT`
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1102) **assignment_expression** `nCharSize = ReadChar(arrChar, true)`
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1102) **call_expression** `ReadChar(arrChar, true)`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1103) **binary_expression** `nCharSize == 0`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1103) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1103) **binary_expression** `nCharSize == MAXSIZE_T`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1103) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1104) **return_statement** `return XMLR_ERROR;`
- [L1105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1105) **binary_expression** `*arrChar != _T("<string>")`
- [L1105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1105) **call_expression** `_T("<string>")`
- [L1105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1105) **if_statement** `if (*arrChar != _T("<string>"))`
- [L1107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1107) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedChars`
- [L1108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1108) **return_statement** `return XMLR_ERROR;`
- [L1110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1110) **call_expression** `arrOpenElements.IsEmpty()`
- [L1110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1110) **if_statement** `if (arrOpenElements.IsEmpty())`
- [L1111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1111) **assignment_expression** `m_eParserState = PS_XML_EPILOGUE`
- [L1113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1113) **assignment_expression** `m_eParserState = PS_XML_DOCUMENT`
- [L1114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1114) **return_statement** `return XMLR_EOS;`
- [L1116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1116) **binary_expression** `*arrChar == _T("<string>")`
- [L1116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1116) **call_expression** `_T("<string>")`
- [L1116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1116) **if_statement** `if (*arrChar == _T("<string>"))`
- [L1118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1118) **binary_expression** `rXmlNode.m_eNodeType == CXmlNode::XNT_ELEMENT_END`
- [L1118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1118) **if_statement** `if (rXmlNode.m_eNodeType == CXmlNode::XNT_ELEMENT_END)`
- [L1120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1120) **binary_expression** `arrOpenElements.GetCount() - 1`
- [L1120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1120) **call_expression** `arrOpenElements.GetCount()`
- [L1120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1120) **init_declarator** `nLastElement = arrOpenElements.GetCount() - 1`
- [L1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1121) **binary_expression** `nLastElement == MAXSIZE_T`
- [L1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1121) **if_statement** `if (nLastElement == MAXSIZE_T \|\| _tcscmp(arrOpenElements.GetAt(nLastElement), rXmlNode.m_strNodeName) != 0)`
- [L1121–1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1121-L1122) **binary_expression** `nLastElement == MAXSIZE_T \|\| _tcscmp(arrOpenElements.GetAt(nLastElement), rXmlNode.m_strNodeName) != 0`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1122) **binary_expression** `_tcscmp(arrOpenElements.GetAt(nLastElement), rXmlNode.m_strNodeName) != 0`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1122) **call_expression** `_tcscmp(arrOpenElements.GetAt(nLastElement), rXmlNode.m_strNodeName)`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1122) **call_expression** `arrOpenElements.GetAt(nLastElement)`
- [L1124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1124) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorInvalidClosingElement`
- [L1125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1125) **return_statement** `return XMLR_ERROR;`
- [L1127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1127) **call_expression** `arrOpenElements.DeleteItem(nLastElement)`
- [L1128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1128) **binary_expression** `m_eParserState == PS_XML_DOCUMENT`
- [L1128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1128) **call_expression** `_ASSERTE(m_eParserState == PS_XML_DOCUMENT)`
- [L1129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1129) **binary_expression** `nLastElement == 0`
- [L1129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1129) **if_statement** `if (nLastElement == 0)`
- [L1130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1130) **assignment_expression** `m_eParserState = PS_XML_EPILOGUE`
- [L1134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1134) **call_expression** `arrOpenElements.AddItem(rXmlNode.m_strNodeName)`
- [L1135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1135) **assignment_expression** `m_eParserState = PS_XML_DOCUMENT`
- [L1137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1137) **return_statement** `return XMLR_EOS;`
- [L1139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1139) **break_statement** `break;`
- [L1140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1140) **case_statement** `case TT_PROCINSTR`
- [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1141) **binary_expression** `*arrChar == _T("<string>")`
- [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1141) **call_expression** `_T("<string>")`
- [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1141) **if_statement** `if (*arrChar == _T("<string>"))`
- [L1143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1143) **assignment_expression** `nCharSize = ReadChar(arrChar, true)`
- [L1143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1143) **call_expression** `ReadChar(arrChar, true)`
- [L1144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1144) **binary_expression** `nCharSize == 0`
- [L1144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1144) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L1144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1144) **binary_expression** `nCharSize == MAXSIZE_T`
- [L1144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1144) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L1145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1145) **return_statement** `return XMLR_ERROR;`
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1146) **binary_expression** `*arrChar != _T("<string>")`
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1146) **call_expression** `_T("<string>")`
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1146) **if_statement** `if (*arrChar != _T("<string>"))`
- [L1148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1148) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedChars`
- [L1149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1149) **return_statement** `return XMLR_ERROR;`
- [L1151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1151) **binary_expression** `_tcsicmp(rXmlNode.m_strNodeName, _T("<string>")) == 0`
- [L1151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1151) **call_expression** `_T("<string>")`
- [L1151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1151) **call_expression** `_tcsicmp(rXmlNode.m_strNodeName, _T("<string>"))`
- [L1151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1151) **if_statement** `if (_tcsicmp(rXmlNode.m_strNodeName, _T("<string>")) == 0)`
- [L1153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1153) **binary_expression** `m_eParserState == PS_XML_UNDEFINED`
- [L1153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1153) **if_statement** `if (m_eParserState == PS_XML_UNDEFINED)`
- [L1155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1155) **assignment_expression** `m_eParserState = PS_XML_PROLOGUE`
- [L1157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1157) **binary_expression** `m_eParserState == PS_DTD_UNDEFINED`
- [L1157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1157) **if_statement** `if (m_eParserState == PS_DTD_UNDEFINED)`
- [L1159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1159) **assignment_expression** `m_eParserState = PS_DTD_DOCUMENT`
- [L1163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1163) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedToken`
- [L1164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1164) **return_statement** `return XMLR_ERROR;`
- [L1166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1166) **init_declarator** `& rAttributes = rXmlNode.m_mapAttributes`
- [L1167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1167) **call_expression** `_T("<string>")`
- [L1167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1167) **call_expression** `rAttributes.CaselessGetAt(_T("<string>"))`
- [L1167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1167) **init_declarator** `pszEncoding = rAttributes.CaselessGetAt(_T("<string>"))`
- [L1168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1168) **binary_expression** `pszEncoding != NULL`
- [L1168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1168) **call_expression** `CBaseDecoder::GetDecoder(pszEncoding)`
- [L1168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1168) **call_expression** `CUTF8Decoder::GetInstance()`
- [L1168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1168) **conditional_expression** `pszEncoding != NULL ? CBaseDecoder::GetDecoder(pszEncoding) : &CUTF8Decoder::GetInstance()`
- [L1168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1168) **init_declarator** `* pDecoder = pszEncoding != NULL ? CBaseDecoder::GetDecoder(pszEncoding) : &CUTF8Decoder::GetInstance()`
- [L1169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1169) **call_expression** `m_rXmlInputStream.SetDecoder(pDecoder)`
- [L1171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1171) **binary_expression** `(m_rReader.m_dwContentFilter & XCF_PROCINSTR) != 0`
- [L1171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1171) **binary_expression** `m_rReader.m_dwContentFilter & XCF_PROCINSTR`
- [L1171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1171) **if_statement** `if ((m_rReader.m_dwContentFilter & XCF_PROCINSTR) != 0)`
- [L1173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1173) **call_expression** `rXmlNode.Reset()`
- [L1174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1174) **return_statement** `return XMLR_CONTINUE;`
- [L1177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1177) **return_statement** `return XMLR_EOS;`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1179) **break_statement** `break;`
- [L1180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1180) **case_statement** `default`
- [L1181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1181) **call_expression** `_ASSERT(FALSE)`
- [L1182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1182) **assignment_expression** `m_pszErrorMessage = g_pszXmlInternalError`
- [L1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1183) **return_statement** `return XMLR_ERROR;`
- [L1185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1185) **binary_expression** `rXmlNode.m_eNodeType == CXmlNode::XNT_ELEMENT_END`
- [L1185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1185) **if_statement** `if (rXmlNode.m_eNodeType == CXmlNode::XNT_ELEMENT_END)`
- [L1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1187) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedChars`
- [L1188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1188) **return_statement** `return XMLR_ERROR;`
- [L1190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1190) **call_expression** `PutCharBack(arrChar, nCharSize)`
- [L1191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1191) **init_declarator** `strAtrrName(32)`
- [L1192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1192) **assignment_expression** `eResult = ReadName(strAtrrName)`
- [L1192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1192) **call_expression** `ReadName(strAtrrName)`
- [L1193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1193) **binary_expression** `eResult != XMLR_CONTINUE`
- [L1193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1193) **if_statement** `if (eResult != XMLR_CONTINUE)`
- [L1194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1194) **return_statement** `return XMLR_ERROR;`
- [L1195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1195) **assignment_expression** `nCharSize = ReadNonSpaceChar(arrChar)`
- [L1195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1195) **call_expression** `ReadNonSpaceChar(arrChar)`
- [L1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1196) **binary_expression** `nCharSize == 0`
- [L1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1196) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1196) **binary_expression** `nCharSize == MAXSIZE_T`
- [L1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1196) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1197) **return_statement** `return XMLR_ERROR;`
- [L1198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1198) **binary_expression** `*arrChar != _T("<string>")`
- [L1198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1198) **call_expression** `_T("<string>")`
- [L1198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1198) **if_statement** `if (*arrChar != _T("<string>"))`
- [L1200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1200) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedChars`
- [L1201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1201) **return_statement** `return XMLR_ERROR;`
- [L1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1203) **init_declarator** `& rAttributes = rXmlNode.m_mapAttributes`
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1204) **call_expression** `rAttributes.GetAt(strAtrrName)`
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1204) **init_declarator** `& rAttrValue = rAttributes.GetAt(strAtrrName)`
- [L1205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1205) **assignment_expression** `eResult = ReadString(rAttrValue)`
- [L1205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1205) **call_expression** `ReadString(rAttrValue)`
- [L1206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1206) **binary_expression** `eResult != XMLR_CONTINUE`
- [L1206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1206) **if_statement** `if (eResult != XMLR_CONTINUE)`
- [L1207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1207) **return_statement** `return XMLR_ERROR;`


### CXmlReader::CXmlParser::ReadStringEx — [L1215–1245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1215-L1245)

`CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadStringEx(CStrStream* pOutputStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1218) **call_expression** `ReadNonSpaceChar(arrChar)`
- [L1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1218) **init_declarator** `nCharSize = ReadNonSpaceChar(arrChar)`
- [L1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1219) **binary_expression** `nCharSize == 0`
- [L1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1219) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1219) **binary_expression** `nCharSize == MAXSIZE_T`
- [L1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1219) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L1220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1220) **return_statement** `return XMLR_ERROR;`
- [L1221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1221) **call_expression** `_T("<string>")`
- [L1221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1221) **init_declarator** `szQuote[2] = { *arrChar, _T("<string>") }`
- [L1222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1222) **binary_expression** `*szQuote != _T("<string>")`
- [L1222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1222) **binary_expression** `*szQuote != _T("<string>") && *szQuote != _T("<string>")`
- [L1222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1222) **call_expression** `_T("<string>")`
- [L1222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1222) **if_statement** `if (*szQuote != _T("<string>") && *szQuote != _T("<string>"))`
- [L1224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1224) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedChars`
- [L1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1225) **return_statement** `return XMLR_ERROR;`
- [L1227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1227) **call_expression** `ReadTextEx(pOutputStream, szQuote, true)`
- [L1227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1227) **init_declarator** `eResult = ReadTextEx(pOutputStream, szQuote, true)`
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1228) **binary_expression** `eResult == XMLR_EOF`
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1228) **if_statement** `if (eResult == XMLR_EOF)`
- [L1230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1230) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedEndOfStream`
- [L1231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1231) **return_statement** `return XMLR_ERROR;`
- [L1233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1233) **binary_expression** `eResult != XMLR_CONTINUE`
- [L1233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1233) **if_statement** `if (eResult != XMLR_CONTINUE)`
- [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1234) **return_statement** `return XMLR_ERROR;`
- [L1235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1235) **assignment_expression** `nCharSize = ReadChar(arrChar, true)`
- [L1235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1235) **call_expression** `ReadChar(arrChar, true)`
- [L1236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1236) **binary_expression** `nCharSize == 0`
- [L1236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1236) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L1236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1236) **binary_expression** `nCharSize == MAXSIZE_T`
- [L1236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1236) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L1237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1237) **return_statement** `return XMLR_ERROR;`
- [L1238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1238) **binary_expression** `*arrChar == *szQuote`
- [L1238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1238) **call_expression** `_ASSERTE(*arrChar == *szQuote)`
- [L1239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1239) **binary_expression** `*arrChar != *szQuote`
- [L1239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1239) **if_statement** `if (*arrChar != *szQuote)`
- [L1241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1241) **assignment_expression** `m_pszErrorMessage = g_pszXmlInternalError`
- [L1242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1242) **return_statement** `return XMLR_ERROR;`
- [L1244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1244) **return_statement** `return XMLR_CONTINUE;`


### CXmlReader::CXmlParser::CommentHandler — [L1252–1281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1252-L1281)

`CXmlReader::XML_RESULT CXmlReader::CXmlParser::CommentHandler(CXmlNode& rXmlNode, PVOID /*pParam*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1254) **binary_expression** `m_eParserState == PS_XML_UNDEFINED`
- [L1254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1254) **if_statement** `if (m_eParserState == PS_XML_UNDEFINED)`
- [L1255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1255) **assignment_expression** `m_eParserState = PS_XML_PROLOGUE`
- [L1256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1256) **binary_expression** `m_eParserState == PS_DTD_UNDEFINED`
- [L1256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1256) **if_statement** `if (m_eParserState == PS_DTD_UNDEFINED)`
- [L1257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1257) **assignment_expression** `m_eParserState = PS_DTD_DOCUMENT`
- [L1258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1258) **binary_expression** `rXmlNode.m_eNodeType == CXmlNode::XNT_UNDEFINED`
- [L1258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1258) **call_expression** `_ASSERTE(rXmlNode.m_eNodeType == CXmlNode::XNT_UNDEFINED)`
- [L1260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1260) **binary_expression** `(m_rReader.m_dwContentFilter & XCF_COMMENT) != 0`
- [L1260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1260) **binary_expression** `m_rReader.m_dwContentFilter & XCF_COMMENT`
- [L1260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1260) **init_declarator** `bSkipComments = (m_rReader.m_dwContentFilter & XCF_COMMENT) != 0`
- [L1261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1261) **if_statement** `if (! bSkipComments)`
- [L1261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1261) **unary_expression** `! bSkipComments`
- [L1263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1263) **assignment_expression** `rXmlNode.m_eNodeType = CXmlNode::XNT_COMMENT`
- [L1264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1264) **assignment_expression** `pOutputStream = &rXmlNode.m_strNodeValue`
- [L1267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1267) **assignment_expression** `pOutputStream = NULL`
- [L1268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1268) **call_expression** `ReadUntilEx(pOutputStream, _T("<string>"))`
- [L1268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1268) **call_expression** `_T("<string>")`
- [L1268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1268) **init_declarator** `eResult = ReadUntilEx(pOutputStream, _T("<string>"))`
- [L1269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1269) **binary_expression** `eResult != XMLR_CONTINUE`
- [L1269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1269) **if_statement** `if (eResult != XMLR_CONTINUE)`
- [L1270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1270) **return_statement** `return XMLR_ERROR;`
- [L1272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1272) **call_expression** `ReadChar(arrChar, true)`
- [L1272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1272) **init_declarator** `nCharSize = ReadChar(arrChar, true)`
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1273) **binary_expression** `nCharSize == 0`
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1273) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1273) **binary_expression** `nCharSize == MAXSIZE_T`
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1273) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L1274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1274) **return_statement** `return XMLR_ERROR;`
- [L1275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1275) **binary_expression** `*arrChar != _T("<string>")`
- [L1275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1275) **call_expression** `_T("<string>")`
- [L1275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1275) **if_statement** `if (*arrChar != _T("<string>"))`
- [L1277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1277) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedChars`
- [L1278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1278) **return_statement** `return XMLR_ERROR;`
- [L1280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1280) **conditional_expression** `bSkipComments ? XMLR_CONTINUE : XMLR_EOS`
- [L1280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1280) **return_statement** `return (bSkipComments ? XMLR_CONTINUE : XMLR_EOS);`


### CXmlReader::CXmlParser::XmlCDataHandler — [L1288–1312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1288-L1312)

`CXmlReader::XML_RESULT CXmlReader::CXmlParser::XmlCDataHandler(CXmlNode& rXmlNode, PVOID /*pParam*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1290) **binary_expression** `m_eParserState != PS_XML_DOCUMENT`
- [L1290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1290) **if_statement** `if (m_eParserState != PS_XML_DOCUMENT)`
- [L1292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1292) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedToken`
- [L1293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1293) **return_statement** `return XMLR_ERROR;`
- [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1296) **binary_expression** `(m_rReader.m_dwContentFilter & XCF_CDATA) != 0`
- [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1296) **binary_expression** `m_rReader.m_dwContentFilter & XCF_CDATA`
- [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1296) **if_statement** `if ((m_rReader.m_dwContentFilter & XCF_CDATA) != 0)`
- [L1298–1300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1298-L1300) **call_expression** `_ASSERTE( rXmlNode.m_eNodeType == CXmlNode::XNT_UNDEFINED \|\| rXmlNode.m_eNodeType == CXmlNode::XNT_TEXT)`
- [L1299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1299) **binary_expression** `rXmlNode.m_eNodeType == CXmlNode::XNT_UNDEFINED`
- [L1299–1300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1299-L1300) **binary_expression** `rXmlNode.m_eNodeType == CXmlNode::XNT_UNDEFINED \|\| rXmlNode.m_eNodeType == CXmlNode::XNT_TEXT`
- [L1300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1300) **binary_expression** `rXmlNode.m_eNodeType == CXmlNode::XNT_TEXT`
- [L1301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1301) **assignment_expression** `rXmlNode.m_eNodeType = CXmlNode::XNT_TEXT`
- [L1302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1302) **assignment_expression** `eResult = ReadUntil(rXmlNode.m_strNodeValue, _T("<string>"))`
- [L1302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1302) **call_expression** `ReadUntil(rXmlNode.m_strNodeValue, _T("<string>"))`
- [L1302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1302) **call_expression** `_T("<string>")`
- [L1303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1303) **binary_expression** `eResult == XMLR_CONTINUE`
- [L1303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1303) **conditional_expression** `eResult == XMLR_CONTINUE ? XMLR_CONTINUE : XMLR_ERROR`
- [L1303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1303) **return_statement** `return (eResult == XMLR_CONTINUE ? XMLR_CONTINUE : XMLR_ERROR);`
- [L1307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1307) **binary_expression** `rXmlNode.m_eNodeType == CXmlNode::XNT_UNDEFINED`
- [L1307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1307) **call_expression** `_ASSERTE(rXmlNode.m_eNodeType == CXmlNode::XNT_UNDEFINED)`
- [L1308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1308) **assignment_expression** `rXmlNode.m_eNodeType = CXmlNode::XNT_CDATA`
- [L1309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1309) **assignment_expression** `eResult = ReadUntil(rXmlNode.m_strNodeValue, _T("<string>"))`
- [L1309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1309) **call_expression** `ReadUntil(rXmlNode.m_strNodeValue, _T("<string>"))`
- [L1309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1309) **call_expression** `_T("<string>")`
- [L1310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1310) **binary_expression** `eResult == XMLR_CONTINUE`
- [L1310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1310) **conditional_expression** `eResult == XMLR_CONTINUE ? XMLR_EOS : XMLR_ERROR`
- [L1310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1310) **return_statement** `return (eResult == XMLR_CONTINUE ? XMLR_EOS : XMLR_ERROR);`


### CXmlReader::CXmlParser::CreateInputStream — [L1318–1364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1318-L1364)

`CInputStream* CXmlReader::CXmlParser::CreateInputStream(PCTSTR pszUrl)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1321) **call_expression** `PathIsURL(pszUrl)`
- [L1321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1321) **if_statement** `if (PathIsURL(pszUrl))`
- [L1323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1323) **call_expression** `UrlIsFileUrl(pszUrl)`
- [L1323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1323) **if_statement** `if (UrlIsFileUrl(pszUrl))`
- [L1325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1325) **call_expression** `countof(szPath)`
- [L1325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1325) **init_declarator** `dwPathLength = countof(szPath)`
- [L1326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1326) **call_expression** `PathCreateFromUrl(pszUrl, szPath, &dwPathLength, 0)`
- [L1326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1326) **call_expression** `SUCCEEDED(PathCreateFromUrl(pszUrl, szPath, &dwPathLength, 0))`
- [L1326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1326) **if_statement** `if (SUCCEEDED(PathCreateFromUrl(pszUrl, szPath, &dwPathLength, 0)))`
- [L1328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1328) **assignment_expression** `pszUrl = szPath`
- [L1332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1332) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorInvalidUrl`
- [L1333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1333) **return_statement** `return NULL;`
- [L1339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1339) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnuspportedUrlScheme`
- [L1340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1340) **return_statement** `return NULL;`
- [L1344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1344) **call_expression** `PathIsRelative(pszUrl)`
- [L1344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1344) **if_statement** `if (PathIsRelative(pszUrl) && m_rXmlInputStream.GetName(szFileName, countof(szFileName)))`
- [L1344–1345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1344-L1345) **binary_expression** `PathIsRelative(pszUrl) && m_rXmlInputStream.GetName(szFileName, countof(szFileName))`
- [L1345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1345) **call_expression** `countof(szFileName)`
- [L1345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1345) **call_expression** `m_rXmlInputStream.GetName(szFileName, countof(szFileName))`
- [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1347) **call_expression** `PathRemoveFileSpec(szFileName)`
- [L1348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1348) **call_expression** `PathAppend(szFileName, pszUrl)`
- [L1349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1349) **assignment_expression** `pszUrl = szFileName`
- [L1351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1351) **init_declarator** `* pFileStream = new CFileStream()`
- [L1351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1351) **new_expression** `new CFileStream()`
- [L1352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1352) **binary_expression** `pFileStream == NULL`
- [L1352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1352) **if_statement** `if (pFileStream == NULL)`
- [L1354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1354) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorOutOfMemory`
- [L1355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1355) **return_statement** `return NULL;`
- [L1357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1357) **call_expression** `pFileStream->Open(pszUrl, OPEN_EXISTING, GENERIC_READ, FILE_SHARE_READ)`
- [L1357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1357) **if_statement** `if (! pFileStream->Open(pszUrl, OPEN_EXISTING, GENERIC_READ, FILE_SHARE_READ))`
- [L1357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1357) **unary_expression** `! pFileStream->Open(pszUrl, OPEN_EXISTING, GENERIC_READ, FILE_SHARE_READ)`
- [L1359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1359) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorCantOpenExternalResource`
- [L1360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1360) **delete_expression** `delete pFileStream`
- [L1361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1361) **return_statement** `return NULL;`
- [L1363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1363) **return_statement** `return pFileStream;`


### CXmlReader::CXmlParser::ReadExternalName — [L1370–1388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1370-L1388)

`CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadExternalName(CStrStream& rExternalName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1372) **init_declarator** `strNameType(16)`
- [L1373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1373) **call_expression** `ReadName(strNameType)`
- [L1373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1373) **init_declarator** `eResult = ReadName(strNameType)`
- [L1374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1374) **binary_expression** `eResult != XMLR_CONTINUE`
- [L1374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1374) **if_statement** `if (eResult != XMLR_CONTINUE)`
- [L1375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1375) **return_statement** `return XMLR_ERROR;`
- [L1376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1376) **binary_expression** `_tcscmp(strNameType, _T("<string>")) == 0`
- [L1376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1376) **call_expression** `_T("<string>")`
- [L1376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1376) **call_expression** `_tcscmp(strNameType, _T("<string>"))`
- [L1376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1376) **if_statement** `if (_tcscmp(strNameType, _T("<string>")) == 0)`
- [L1378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1378) **assignment_expression** `eResult = SkipString()`
- [L1378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1378) **call_expression** `SkipString()`
- [L1379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1379) **binary_expression** `eResult != XMLR_CONTINUE`
- [L1379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1379) **if_statement** `if (eResult != XMLR_CONTINUE)`
- [L1380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1380) **return_statement** `return XMLR_ERROR;`
- [L1382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1382) **binary_expression** `_tcscmp(strNameType, _T("<string>")) != 0`
- [L1382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1382) **call_expression** `_T("<string>")`
- [L1382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1382) **call_expression** `_tcscmp(strNameType, _T("<string>"))`
- [L1382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1382) **if_statement** `if (_tcscmp(strNameType, _T("<string>")) != 0)`
- [L1384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1384) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedToken`
- [L1385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1385) **return_statement** `return XMLR_ERROR;`
- [L1387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1387) **call_expression** `ReadString(rExternalName)`
- [L1387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1387) **return_statement** `return ReadString(rExternalName);`


### CXmlReader::CXmlParser::DocTypeHandler — [L1395–1469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1395-L1469)

`CXmlReader::XML_RESULT CXmlReader::CXmlParser::DocTypeHandler(CXmlNode& /*rXmlNode*/, PVOID /*pParam*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1397) **binary_expression** `m_eParserState != PS_XML_PROLOGUE`
- [L1397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1397) **binary_expression** `m_eParserState != PS_XML_UNDEFINED`
- [L1397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1397) **binary_expression** `m_eParserState != PS_XML_UNDEFINED && m_eParserState != PS_XML_PROLOGUE`
- [L1397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1397) **if_statement** `if (m_eParserState != PS_XML_UNDEFINED && m_eParserState != PS_XML_PROLOGUE)`
- [L1399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1399) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedToken`
- [L1400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1400) **return_statement** `return XMLR_ERROR;`
- [L1402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1402) **assignment_expression** `m_eParserState = PS_XML_PROLOGUE`
- [L1403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1403) **call_expression** `SkipSpaces(true)`
- [L1403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1403) **init_declarator** `eResult = SkipSpaces(true)`
- [L1404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1404) **binary_expression** `eResult != XMLR_CONTINUE`
- [L1404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1404) **if_statement** `if (eResult != XMLR_CONTINUE)`
- [L1405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1405) **return_statement** `return XMLR_ERROR;`
- [L1406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1406) **assignment_expression** `eResult = SkipName()`
- [L1406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1406) **call_expression** `SkipName()`
- [L1407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1407) **binary_expression** `eResult != XMLR_CONTINUE`
- [L1407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1407) **if_statement** `if (eResult != XMLR_CONTINUE)`
- [L1408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1408) **return_statement** `return XMLR_ERROR;`
- [L1410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1410) **call_expression** `ReadNonSpaceChar(arrChar)`
- [L1410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1410) **init_declarator** `nCharSize = ReadNonSpaceChar(arrChar)`
- [L1411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1411) **binary_expression** `nCharSize == 0`
- [L1411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1411) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L1411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1411) **binary_expression** `nCharSize == MAXSIZE_T`
- [L1411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1411) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L1412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1412) **return_statement** `return XMLR_ERROR;`
- [L1413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1413) **binary_expression** `*arrChar != _T("<string>")`
- [L1413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1413) **binary_expression** `*arrChar != _T("<string>") && *arrChar != _T("<string>")`
- [L1413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1413) **call_expression** `_T("<string>")`
- [L1413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1413) **if_statement** `if (*arrChar != _T("<string>") && *arrChar != _T("<string>"))`
- [L1415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1415) **call_expression** `PutCharBack(arrChar, nCharSize)`
- [L1417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1417) **assignment_expression** `eResult = ReadExternalName(strDtdName)`
- [L1417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1417) **call_expression** `ReadExternalName(strDtdName)`
- [L1418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1418) **binary_expression** `eResult != XMLR_CONTINUE`
- [L1418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1418) **if_statement** `if (eResult != XMLR_CONTINUE)`
- [L1419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1419) **return_statement** `return XMLR_ERROR;`
- [L1420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1420) **call_expression** `CreateInputStream(strDtdName)`
- [L1420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1420) **init_declarator** `* pInputStream = CreateInputStream(strDtdName)`
- [L1421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1421) **binary_expression** `pInputStream == NULL`
- [L1421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1421) **if_statement** `if (pInputStream == NULL)`
- [L1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1422) **return_statement** `return XMLR_ERROR;`
- [L1424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1424) **init_declarator** `xmlInputSteam(&decInputStream)`
- [L1425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1425) **call_expression** `xmlInputSteam.CheckEncoding(TXTENC_UTF8)`
- [L1427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1427) **assignment_expression** `eResult = xmlParser.ReadDtdNodes()`
- [L1427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1427) **call_expression** `xmlParser.ReadDtdNodes()`
- [L1428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1428) **call_expression** `decInputStream.SetInputStream(NULL)`
- [L1429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1429) **call_expression** `xmlInputSteam.SetInputStream(NULL)`
- [L1430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1430) **delete_expression** `delete pInputStream`
- [L1431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1431) **assignment_expression** `pInputStream = NULL`
- [L1432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1432) **binary_expression** `eResult != XMLR_CONTINUE`
- [L1432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1432) **binary_expression** `eResult != XMLR_CONTINUE && eResult != XMLR_EOS`
- [L1432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1432) **binary_expression** `eResult != XMLR_EOS`
- [L1432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1432) **call_expression** `_ASSERTE(eResult != XMLR_CONTINUE && eResult != XMLR_EOS)`
- [L1433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1433) **binary_expression** `eResult == XMLR_CONTINUE`
- [L1433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1433) **binary_expression** `eResult == XMLR_CONTINUE \|\| eResult == XMLR_EOS`
- [L1433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1433) **binary_expression** `eResult == XMLR_EOS`
- [L1433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1433) **if_statement** `if (eResult == XMLR_CONTINUE \|\| eResult == XMLR_EOS)`
- [L1435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1435) **assignment_expression** `m_pszErrorMessage = g_pszXmlInternalError`
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1436) **return_statement** `return XMLR_ERROR;`
- [L1438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1438) **binary_expression** `eResult != XMLR_EOF`
- [L1438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1438) **if_statement** `if (eResult != XMLR_EOF)`
- [L1440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1440) **assignment_expression** `m_pszErrorMessage = xmlParser.m_pszErrorMessage`
- [L1441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1441) **return_statement** `return XMLR_ERROR;`
- [L1443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1443) **assignment_expression** `nCharSize = ReadNonSpaceChar(arrChar)`
- [L1443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1443) **call_expression** `ReadNonSpaceChar(arrChar)`
- [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1444) **binary_expression** `nCharSize == 0`
- [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1444) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1444) **binary_expression** `nCharSize == MAXSIZE_T`
- [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1444) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L1445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1445) **return_statement** `return XMLR_ERROR;`
- [L1447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1447) **binary_expression** `*arrChar == _T("<string>")`
- [L1447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1447) **call_expression** `_T("<string>")`
- [L1447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1447) **if_statement** `if (*arrChar == _T("<string>"))`
- [L1449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1449) **assignment_expression** `eResult = ReadDtdNodes()`
- [L1449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1449) **call_expression** `ReadDtdNodes()`
- [L1450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1450) **binary_expression** `eResult != XMLR_CONTINUE`
- [L1450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1450) **binary_expression** `eResult != XMLR_CONTINUE && eResult != XMLR_EOS`
- [L1450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1450) **binary_expression** `eResult != XMLR_EOS`
- [L1450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1450) **call_expression** `_ASSERTE(eResult != XMLR_CONTINUE && eResult != XMLR_EOS)`
- [L1451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1451) **binary_expression** `eResult == XMLR_CONTINUE`
- [L1451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1451) **binary_expression** `eResult == XMLR_CONTINUE \|\| eResult == XMLR_EOS`
- [L1451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1451) **binary_expression** `eResult == XMLR_EOS`
- [L1451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1451) **if_statement** `if (eResult == XMLR_CONTINUE \|\| eResult == XMLR_EOS)`
- [L1453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1453) **assignment_expression** `m_pszErrorMessage = g_pszXmlInternalError`
- [L1454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1454) **return_statement** `return XMLR_ERROR;`
- [L1456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1456) **binary_expression** `eResult != XMLR_EOF`
- [L1456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1456) **if_statement** `if (eResult != XMLR_EOF)`
- [L1457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1457) **return_statement** `return XMLR_ERROR;`
- [L1458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1458) **assignment_expression** `nCharSize = ReadNonSpaceChar(arrChar)`
- [L1458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1458) **call_expression** `ReadNonSpaceChar(arrChar)`
- [L1459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1459) **binary_expression** `nCharSize == 0`
- [L1459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1459) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L1459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1459) **binary_expression** `nCharSize == MAXSIZE_T`
- [L1459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1459) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L1460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1460) **return_statement** `return XMLR_ERROR;`
- [L1462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1462) **binary_expression** `*arrChar != _T("<string>")`
- [L1462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1462) **call_expression** `_T("<string>")`
- [L1462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1462) **if_statement** `if (*arrChar != _T("<string>"))`
- [L1464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1464) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedChars`
- [L1465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1465) **return_statement** `return XMLR_ERROR;`
- [L1467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1467) **assignment_expression** `m_eParserState = PS_XML_DOCUMENT`
- [L1468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1468) **return_statement** `return XMLR_CONTINUE;`


### CXmlReader::CXmlParser::DtdEntityHandler — [L1476–1596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1476-L1596)

`CXmlReader::XML_RESULT CXmlReader::CXmlParser::DtdEntityHandler(CXmlNode& /*rXmlNode*/, PVOID pParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1478) **binary_expression** `m_eParserState == PS_DTD_UNDEFINED`
- [L1478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1478) **if_statement** `if (m_eParserState == PS_DTD_UNDEFINED)`
- [L1480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1480) **assignment_expression** `m_eParserState = PS_DTD_DOCUMENT`
- [L1482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1482) **binary_expression** `m_eParserState != PS_DTD_DOCUMENT`
- [L1482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1482) **binary_expression** `m_eParserState != PS_DTD_DOCUMENT && m_eParserState != PS_EMBEDDED_DTD`
- [L1482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1482) **binary_expression** `m_eParserState != PS_EMBEDDED_DTD`
- [L1482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1482) **if_statement** `if (m_eParserState != PS_DTD_DOCUMENT && m_eParserState != PS_EMBEDDED_DTD)`
- [L1484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1484) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedToken`
- [L1485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1485) **return_statement** `return XMLR_ERROR;`
- [L1487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1487) **binary_expression** `pParam != NULL`
- [L1487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1487) **init_declarator** `bProcessingEnabled = pParam != NULL`
- [L1488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1488) **call_expression** `SkipSpaces(true)`
- [L1488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1488) **init_declarator** `eResult = SkipSpaces(true)`
- [L1489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1489) **binary_expression** `eResult != XMLR_CONTINUE`
- [L1489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1489) **if_statement** `if (eResult != XMLR_CONTINUE)`
- [L1490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1490) **return_statement** `return XMLR_ERROR;`
- [L1492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1492) **call_expression** `ReadNonSpaceChar(arrChar)`
- [L1492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1492) **init_declarator** `nCharSize = ReadNonSpaceChar(arrChar)`
- [L1493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1493) **binary_expression** `nCharSize == 0`
- [L1493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1493) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L1493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1493) **binary_expression** `nCharSize == MAXSIZE_T`
- [L1493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1493) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L1494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1494) **return_statement** `return XMLR_ERROR;`
- [L1496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1496) **binary_expression** `*arrChar == _T("<string>")`
- [L1496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1496) **call_expression** `_T("<string>")`
- [L1496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1496) **if_statement** `if (*arrChar == _T("<string>"))`
- [L1498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1498) **assignment_expression** `bDtdEntity = true`
- [L1499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1499) **assignment_expression** `eResult = SkipSpaces(true)`
- [L1499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1499) **call_expression** `SkipSpaces(true)`
- [L1500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1500) **binary_expression** `eResult != XMLR_CONTINUE`
- [L1500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1500) **if_statement** `if (eResult != XMLR_CONTINUE)`
- [L1501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1501) **return_statement** `return XMLR_ERROR;`
- [L1505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1505) **assignment_expression** `bDtdEntity = false`
- [L1506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1506) **call_expression** `PutCharBack(arrChar, nCharSize)`
- [L1508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1508) **init_declarator** `strEntityName(32)`
- [L1509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1509) **assignment_expression** `eResult = ReadName(strEntityName)`
- [L1509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1509) **call_expression** `ReadName(strEntityName)`
- [L1510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1510) **binary_expression** `eResult != XMLR_CONTINUE`
- [L1510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1510) **if_statement** `if (eResult != XMLR_CONTINUE)`
- [L1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1511) **return_statement** `return XMLR_ERROR;`
- [L1512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1512) **assignment_expression** `nCharSize = ReadNonSpaceChar(arrChar)`
- [L1512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1512) **call_expression** `ReadNonSpaceChar(arrChar)`
- [L1513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1513) **binary_expression** `nCharSize == 0`
- [L1513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1513) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L1513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1513) **binary_expression** `nCharSize == MAXSIZE_T`
- [L1513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1513) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L1514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1514) **return_statement** `return XMLR_ERROR;`
- [L1515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1515) **call_expression** `PutCharBack(arrChar, nCharSize)`
- [L1516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1516) **binary_expression** `*arrChar == _T("<string>")`
- [L1516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1516) **binary_expression** `*arrChar == _T("<string>") \|\| *arrChar == _T("<string>")`
- [L1516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1516) **call_expression** `_T("<string>")`
- [L1516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1516) **if_statement** `if (*arrChar == _T("<string>") \|\| *arrChar == _T("<string>"))`
- [L1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1519) **init_declarator** `strEntityValue(128)`
- [L1520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1520) **assignment_expression** `eResult = ReadString(strEntityValue)`
- [L1520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1520) **call_expression** `ReadString(strEntityValue)`
- [L1521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1521) **binary_expression** `eResult != XMLR_CONTINUE`
- [L1521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1521) **if_statement** `if (eResult != XMLR_CONTINUE)`
- [L1522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1522) **return_statement** `return XMLR_ERROR;`
- [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1523) **if_statement** `if (bProcessingEnabled)`
- [L1525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1525) **conditional_expression** `bDtdEntity ? m_rReader.m_mapDtdEntities : m_rReader.m_mapXmlEntities`
- [L1525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1525) **init_declarator** `& rMapEntities = bDtdEntity ? m_rReader.m_mapDtdEntities : m_rReader.m_mapXmlEntities`
- [L1526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1526) **call_expression** `rMapEntities.SetAt(strEntityName, strEntityValue)`
- [L1528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1528) **assignment_expression** `nCharSize = ReadNonSpaceChar(arrChar)`
- [L1528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1528) **call_expression** `ReadNonSpaceChar(arrChar)`
- [L1529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1529) **binary_expression** `nCharSize == 0`
- [L1529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1529) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L1529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1529) **binary_expression** `nCharSize == MAXSIZE_T`
- [L1529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1529) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L1530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1530) **return_statement** `return XMLR_ERROR;`
- [L1531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1531) **binary_expression** `*arrChar != _T("<string>")`
- [L1531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1531) **call_expression** `_T("<string>")`
- [L1531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1531) **if_statement** `if (*arrChar != _T("<string>"))`
- [L1533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1533) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedChars`
- [L1534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1534) **return_statement** `return XMLR_ERROR;`
- [L1536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1536) **return_statement** `return XMLR_CONTINUE;`
- [L1542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1542) **assignment_expression** `eResult = ReadExternalName(strEntityPath)`
- [L1542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1542) **call_expression** `ReadExternalName(strEntityPath)`
- [L1543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1543) **binary_expression** `eResult != XMLR_CONTINUE`
- [L1543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1543) **if_statement** `if (eResult != XMLR_CONTINUE)`
- [L1544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1544) **return_statement** `return XMLR_ERROR;`
- [L1545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1545) **assignment_expression** `nCharSize = ReadNonSpaceChar(arrChar)`
- [L1545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1545) **call_expression** `ReadNonSpaceChar(arrChar)`
- [L1546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1546) **binary_expression** `nCharSize == 0`
- [L1546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1546) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L1546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1546) **binary_expression** `nCharSize == MAXSIZE_T`
- [L1546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1546) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L1547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1547) **return_statement** `return XMLR_ERROR;`
- [L1548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1548) **binary_expression** `*arrChar != _T("<string>")`
- [L1548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1548) **call_expression** `_T("<string>")`
- [L1548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1548) **if_statement** `if (*arrChar != _T("<string>"))`
- [L1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1550) **call_expression** `PutCharBack(arrChar, nCharSize)`
- [L1551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1551) **init_declarator** `strNData(16)`
- [L1552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1552) **assignment_expression** `eResult = ReadName(strNData)`
- [L1552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1552) **call_expression** `ReadName(strNData)`
- [L1553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1553) **binary_expression** `eResult != XMLR_CONTINUE`
- [L1553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1553) **if_statement** `if (eResult != XMLR_CONTINUE)`
- [L1554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1554) **return_statement** `return XMLR_ERROR;`
- [L1555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1555) **binary_expression** `_tcscmp(strNData, _T("<string>")) != 0`
- [L1555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1555) **call_expression** `_T("<string>")`
- [L1555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1555) **call_expression** `_tcscmp(strNData, _T("<string>"))`
- [L1555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1555) **if_statement** `if (_tcscmp(strNData, _T("<string>")) != 0)`
- [L1557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1557) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedToken`
- [L1558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1558) **return_statement** `return XMLR_ERROR;`
- [L1560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1560) **assignment_expression** `eResult = SkipName()`
- [L1560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1560) **call_expression** `SkipName()`
- [L1561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1561) **binary_expression** `eResult != XMLR_CONTINUE`
- [L1561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1561) **if_statement** `if (eResult != XMLR_CONTINUE)`
- [L1562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1562) **return_statement** `return XMLR_ERROR;`
- [L1563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1563) **assignment_expression** `nCharSize = ReadNonSpaceChar(arrChar)`
- [L1563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1563) **call_expression** `ReadNonSpaceChar(arrChar)`
- [L1564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1564) **binary_expression** `nCharSize == 0`
- [L1564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1564) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L1564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1564) **binary_expression** `nCharSize == MAXSIZE_T`
- [L1564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1564) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L1565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1565) **return_statement** `return XMLR_ERROR;`
- [L1566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1566) **binary_expression** `*arrChar != _T("<string>")`
- [L1566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1566) **call_expression** `_T("<string>")`
- [L1566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1566) **if_statement** `if (*arrChar != _T("<string>"))`
- [L1568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1568) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedChars`
- [L1569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1569) **return_statement** `return XMLR_ERROR;`
- [L1572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1572) **if_statement** `if (bProcessingEnabled)`
- [L1574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1574) **call_expression** `CreateInputStream(strEntityName)`
- [L1574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1574) **init_declarator** `* pInputStream = CreateInputStream(strEntityName)`
- [L1575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1575) **binary_expression** `pInputStream == NULL`
- [L1575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1575) **if_statement** `if (pInputStream == NULL)`
- [L1576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1576) **return_statement** `return XMLR_ERROR;`
- [L1578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1578) **call_expression** `decInputStream.CheckEncoding(TXTENC_UTF8)`
- [L1579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1579) **init_declarator** `strEntityValue(128)`
- [L1580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1580) **for_statement** `for (;;)`
- [L1583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1583) **call_expression** `decInputStream.ReadChar(arrChar)`
- [L1583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1583) **init_declarator** `nCharSize = decInputStream.ReadChar(arrChar)`
- [L1584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1584) **binary_expression** `nCharSize == 0`
- [L1584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1584) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L1584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1584) **binary_expression** `nCharSize == MAXSIZE_T`
- [L1584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1584) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L1585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1585) **break_statement** `break;`
- [L1586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1586) **call_expression** `PutCharToStream(strEntityValue, arrChar, nCharSize)`
- [L1588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1588) **call_expression** `decInputStream.SetInputStream(NULL)`
- [L1589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1589) **delete_expression** `delete pInputStream`
- [L1590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1590) **assignment_expression** `pInputStream = NULL`
- [L1591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1591) **conditional_expression** `bDtdEntity ? m_rReader.m_mapDtdEntities : m_rReader.m_mapXmlEntities`
- [L1591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1591) **init_declarator** `& rMapEntities = bDtdEntity ? m_rReader.m_mapDtdEntities : m_rReader.m_mapXmlEntities`
- [L1592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1592) **call_expression** `rMapEntities.SetAt(strEntityName, strEntityValue)`
- [L1594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1594) **return_statement** `return XMLR_CONTINUE;`


### CXmlReader::CXmlParser::DtdCondtionHandler — [L1603–1669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1603-L1669)

`CXmlReader::XML_RESULT CXmlReader::CXmlParser::DtdCondtionHandler(CXmlNode& /*rXmlNode*/, PVOID pParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1605) **binary_expression** `m_eParserState == PS_DTD_UNDEFINED`
- [L1605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1605) **if_statement** `if (m_eParserState == PS_DTD_UNDEFINED)`
- [L1607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1607) **assignment_expression** `m_eParserState = PS_DTD_DOCUMENT`
- [L1609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1609) **binary_expression** `m_eParserState != PS_DTD_DOCUMENT`
- [L1609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1609) **binary_expression** `m_eParserState != PS_DTD_DOCUMENT && m_eParserState != PS_EMBEDDED_DTD`
- [L1609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1609) **binary_expression** `m_eParserState != PS_EMBEDDED_DTD`
- [L1609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1609) **if_statement** `if (m_eParserState != PS_DTD_DOCUMENT && m_eParserState != PS_EMBEDDED_DTD)`
- [L1611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1611) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedToken`
- [L1612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1612) **return_statement** `return XMLR_ERROR;`
- [L1616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1616) **init_declarator** `strCondition(16)`
- [L1618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1618) **for_statement** `for (;;)`
- [L1620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1620) **assignment_expression** `nCharSize = ReadNonSpaceChar(arrChar)`
- [L1620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1620) **call_expression** `ReadNonSpaceChar(arrChar)`
- [L1621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1621) **binary_expression** `nCharSize == 0`
- [L1621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1621) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L1621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1621) **binary_expression** `nCharSize == MAXSIZE_T`
- [L1621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1621) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L1622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1622) **return_statement** `return XMLR_ERROR;`
- [L1623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1623) **binary_expression** `*arrChar != _T("<string>")`
- [L1623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1623) **call_expression** `_T("<string>")`
- [L1623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1623) **if_statement** `if (*arrChar != _T("<string>"))`
- [L1625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1625) **call_expression** `PutCharBack(arrChar, nCharSize)`
- [L1626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1626) **assignment_expression** `eResult = ReadName(strCondition)`
- [L1626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1626) **call_expression** `ReadName(strCondition)`
- [L1627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1627) **binary_expression** `eResult != XMLR_CONTINUE`
- [L1627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1627) **if_statement** `if (eResult != XMLR_CONTINUE)`
- [L1628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1628) **return_statement** `return XMLR_ERROR;`
- [L1629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1629) **break_statement** `break;`
- [L1634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1634) **assignment_expression** `eResult = ReadEntity(nValueLength)`
- [L1634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1634) **call_expression** `ReadEntity(nValueLength)`
- [L1635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1635) **binary_expression** `eResult != XMLR_CONTINUE`
- [L1635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1635) **if_statement** `if (eResult != XMLR_CONTINUE)`
- [L1636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1636) **return_statement** `return XMLR_ERROR;`
- [L1639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1639) **binary_expression** `pParam != NULL`
- [L1639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1639) **init_declarator** `bProcessingEnabled = pParam != NULL`
- [L1640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1640) **binary_expression** `_tcscmp(strCondition, _T("<string>")) == 0`
- [L1640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1640) **call_expression** `_T("<string>")`
- [L1640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1640) **call_expression** `_tcscmp(strCondition, _T("<string>"))`
- [L1640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1640) **if_statement** `if (_tcscmp(strCondition, _T("<string>")) == 0)`
- [L1642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1642) **assignment_expression** `bProcessingEnabled = false`
- [L1644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1644) **binary_expression** `_tcscmp(strCondition, _T("<string>")) != 0`
- [L1644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1644) **call_expression** `_T("<string>")`
- [L1644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1644) **call_expression** `_tcscmp(strCondition, _T("<string>"))`
- [L1644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1644) **if_statement** `if (_tcscmp(strCondition, _T("<string>")) != 0)`
- [L1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1646) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedToken`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1647) **return_statement** `return XMLR_ERROR;`
- [L1649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1649) **assignment_expression** `nCharSize = ReadNonSpaceChar(arrChar)`
- [L1649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1649) **call_expression** `ReadNonSpaceChar(arrChar)`
- [L1650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1650) **binary_expression** `nCharSize == 0`
- [L1650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1650) **binary_expression** `nCharSize == 0 \|\| nCharSize == MAXSIZE_T`
- [L1650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1650) **binary_expression** `nCharSize == MAXSIZE_T`
- [L1650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1650) **if_statement** `if (nCharSize == 0 \|\| nCharSize == MAXSIZE_T)`
- [L1651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1651) **return_statement** `return XMLR_ERROR;`
- [L1652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1652) **binary_expression** `*arrChar != _T("<string>")`
- [L1652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1652) **call_expression** `_T("<string>")`
- [L1652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1652) **if_statement** `if (*arrChar != _T("<string>"))`
- [L1654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1654) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedChars`
- [L1655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1655) **return_statement** `return XMLR_ERROR;`
- [L1657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1657) **update_expression** `++m_nNumEntries`
- [L1658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1658) **assignment_expression** `eResult = ReadDtdNodes(bProcessingEnabled)`
- [L1658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1658) **call_expression** `ReadDtdNodes(bProcessingEnabled)`
- [L1659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1659) **binary_expression** `eResult != XMLR_CONTINUE`
- [L1659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1659) **binary_expression** `eResult != XMLR_CONTINUE && eResult != XMLR_EOS`
- [L1659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1659) **binary_expression** `eResult != XMLR_EOS`
- [L1659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1659) **call_expression** `_ASSERTE(eResult != XMLR_CONTINUE && eResult != XMLR_EOS)`
- [L1660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1660) **binary_expression** `eResult == XMLR_CONTINUE`
- [L1660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1660) **binary_expression** `eResult == XMLR_CONTINUE \|\| eResult == XMLR_EOS`
- [L1660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1660) **binary_expression** `eResult == XMLR_EOS`
- [L1660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1660) **if_statement** `if (eResult == XMLR_CONTINUE \|\| eResult == XMLR_EOS)`
- [L1662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1662) **assignment_expression** `m_pszErrorMessage = g_pszXmlInternalError`
- [L1663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1663) **return_statement** `return XMLR_ERROR;`
- [L1665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1665) **binary_expression** `eResult != XMLR_EOF`
- [L1665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1665) **if_statement** `if (eResult != XMLR_EOF)`
- [L1666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1666) **return_statement** `return XMLR_ERROR;`
- [L1667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1667) **update_expression** `--m_nNumEntries`
- [L1668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1668) **return_statement** `return XMLR_CONTINUE;`


### CXmlReader::CXmlParser::DtdCondtionEndHandler — [L1676–1684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1676-L1684)

`CXmlReader::XML_RESULT CXmlReader::CXmlParser::DtdCondtionEndHandler(CXmlNode& /*rXmlNode*/, PVOID /*pParam*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1678) **binary_expression** `m_eParserState != PS_DTD_DOCUMENT`
- [L1678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1678) **binary_expression** `m_eParserState != PS_DTD_DOCUMENT && m_eParserState != PS_EMBEDDED_DTD`
- [L1678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1678) **binary_expression** `m_eParserState != PS_DTD_DOCUMENT && m_eParserState != PS_EMBEDDED_DTD && m_nNumEntries == 0`
- [L1678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1678) **binary_expression** `m_eParserState != PS_EMBEDDED_DTD`
- [L1678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1678) **binary_expression** `m_nNumEntries == 0`
- [L1678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1678) **if_statement** `if (m_eParserState != PS_DTD_DOCUMENT && m_eParserState != PS_EMBEDDED_DTD && m_nNumEntries == 0)`
- [L1680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1680) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedToken`
- [L1681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1681) **return_statement** `return XMLR_ERROR;`
- [L1683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1683) **return_statement** `return XMLR_EOF;`


### CXmlReader::CXmlParser::DtdEndHandler — [L1691–1699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1691-L1699)

`CXmlReader::XML_RESULT CXmlReader::CXmlParser::DtdEndHandler(CXmlNode& /*rXmlNode*/, PVOID /*pParam*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1693) **binary_expression** `m_eParserState != PS_EMBEDDED_DTD`
- [L1693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1693) **binary_expression** `m_eParserState != PS_EMBEDDED_DTD && m_nNumEntries != 0`
- [L1693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1693) **binary_expression** `m_nNumEntries != 0`
- [L1693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1693) **if_statement** `if (m_eParserState != PS_EMBEDDED_DTD && m_nNumEntries != 0)`
- [L1695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1695) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedToken`
- [L1696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1696) **return_statement** `return XMLR_ERROR;`
- [L1698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1698) **return_statement** `return XMLR_EOF;`


### CXmlReader::CXmlParser::DtdDeclarationHandler — [L1706–1719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1706-L1719)

`CXmlReader::XML_RESULT CXmlReader::CXmlParser::DtdDeclarationHandler(CXmlNode& /*rXmlNode*/, PVOID /*pParam*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1708) **binary_expression** `m_eParserState == PS_DTD_UNDEFINED`
- [L1708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1708) **if_statement** `if (m_eParserState == PS_DTD_UNDEFINED)`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1710) **assignment_expression** `m_eParserState = PS_DTD_DOCUMENT`
- [L1712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1712) **binary_expression** `m_eParserState != PS_DTD_DOCUMENT`
- [L1712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1712) **binary_expression** `m_eParserState != PS_DTD_DOCUMENT && m_eParserState != PS_EMBEDDED_DTD`
- [L1712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1712) **binary_expression** `m_eParserState != PS_EMBEDDED_DTD`
- [L1712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1712) **if_statement** `if (m_eParserState != PS_DTD_DOCUMENT && m_eParserState != PS_EMBEDDED_DTD)`
- [L1714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1714) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedToken`
- [L1715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1715) **return_statement** `return XMLR_ERROR;`
- [L1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1717) **call_expression** `SkipUntil(_T("<string>"))`
- [L1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1717) **call_expression** `_T("<string>")`
- [L1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1717) **init_declarator** `eResult = SkipUntil(_T("<string>"))`
- [L1718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1718) **binary_expression** `eResult == XMLR_CONTINUE`
- [L1718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1718) **conditional_expression** `eResult == XMLR_CONTINUE ? XMLR_EOS : XMLR_ERROR`
- [L1718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1718) **return_statement** `return (eResult == XMLR_CONTINUE ? XMLR_EOS : XMLR_ERROR);`


### CXmlReader::CXmlParser::ReadNextNode — [L1727–1764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1727-L1764)

`CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadNextNode(CXmlNode& rXmlNode, CXmlSearchTable& rSearchTable, PVOID pParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1729) **for_statement** `for (;;)`
- [L1731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1731) **call_expression** `ProcessNode(rXmlNode, rSearchTable, pParam)`
- [L1731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1731) **init_declarator** `eResult = ProcessNode(rXmlNode, rSearchTable, pParam)`
- [L1732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1732) **switch_statement** `switch (eResult)`
- [L1734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1734) **case_statement** `case XMLR_CONTINUE`
- [L1735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1735) **continue_statement** `continue;`
- [L1736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1736) **case_statement** `case XMLR_EOS`
- [L1737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1737) **binary_expression** `rXmlNode.m_eNodeType == CXmlNode::XNT_UNDEFINED`
- [L1737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1737) **if_statement** `if (rXmlNode.m_eNodeType == CXmlNode::XNT_UNDEFINED)`
- [L1738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1738) **continue_statement** `continue;`
- [L1739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1739) **binary_expression** `rXmlNode.m_eNodeType == CXmlNode::XNT_TEXT`
- [L1739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1739) **if_statement** `if (rXmlNode.m_eNodeType == CXmlNode::XNT_TEXT)`
- [L1741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1741) **binary_expression** `m_eParserState != PS_XML_DOCUMENT`
- [L1741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1741) **if_statement** `if (m_eParserState != PS_XML_DOCUMENT)`
- [L1743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1743) **call_expression** `_ASSERT(FALSE)`
- [L1744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1744) **call_expression** `rXmlNode.Reset()`
- [L1745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1745) **continue_statement** `continue;`
- [L1747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1747) **binary_expression** `(m_rReader.m_dwContentFilter & XCF_WHITESPACES) != 0`
- [L1747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1747) **binary_expression** `m_rReader.m_dwContentFilter & XCF_WHITESPACES`
- [L1747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1747) **if_statement** `if ((m_rReader.m_dwContentFilter & XCF_WHITESPACES) != 0)`
- [L1749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1749) **call_expression** `rXmlNode.m_strNodeValue.Trim()`
- [L1750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1750) **call_expression** `rXmlNode.m_strNodeValue.IsEmpty()`
- [L1750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1750) **if_statement** `if (rXmlNode.m_strNodeValue.IsEmpty())`
- [L1752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1752) **call_expression** `rXmlNode.Reset()`
- [L1753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1753) **continue_statement** `continue;`
- [L1757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1757) **break_statement** `break;`
- [L1758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1758) **case_statement** `case XMLR_EOF`
- [L1759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1759) **call_expression** `rXmlNode.Reset()`
- [L1760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1760) **break_statement** `break;`
- [L1762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1762) **return_statement** `return eResult;`


### CXmlReader::CXmlParser::ReadDtdNodes — [L1770–1785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1770-L1785)

`CXmlReader::XML_RESULT CXmlReader::CXmlParser::ReadDtdNodes(bool bProcessingEnabled)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1772–1776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1772-L1776) **call_expression** `_ASSERTE( m_eParserState == PS_DTD_UNDEFINED \|\| m_eParserState == PS_DTD_DOCUMENT \|\| m_eParserState == PS_EMBEDDED_DTD \|\| m_eParserState == PS_XML_PROLOGUE)`
- [L1773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1773) **binary_expression** `m_eParserState == PS_DTD_UNDEFINED`
- [L1773–1774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1773-L1774) **binary_expression** `m_eParserState == PS_DTD_UNDEFINED \|\| m_eParserState == PS_DTD_DOCUMENT`
- [L1773–1775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1773-L1775) **binary_expression** `m_eParserState == PS_DTD_UNDEFINED \|\| m_eParserState == PS_DTD_DOCUMENT \|\| m_eParserState == PS_EMBEDDED_DTD`
- [L1773–1776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1773-L1776) **binary_expression** `m_eParserState == PS_DTD_UNDEFINED \|\| m_eParserState == PS_DTD_DOCUMENT \|\| m_eParserState == PS_EMBEDDED_DTD \|\| m_eParserState == PS_XML_PROLOGUE`
- [L1774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1774) **binary_expression** `m_eParserState == PS_DTD_DOCUMENT`
- [L1775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1775) **binary_expression** `m_eParserState == PS_EMBEDDED_DTD`
- [L1776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1776) **binary_expression** `m_eParserState == PS_XML_PROLOGUE`
- [L1777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1777) **binary_expression** `m_eParserState == PS_XML_PROLOGUE`
- [L1777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1777) **if_statement** `if (m_eParserState == PS_XML_PROLOGUE)`
- [L1778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1778) **assignment_expression** `m_eParserState = PS_EMBEDDED_DTD`
- [L1781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1781) **do_statement** `do`
- [L1782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1782) **assignment_expression** `eResult = ReadNextDtdNode(xmlNode, bProcessingEnabled)`
- [L1782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1782) **call_expression** `ReadNextDtdNode(xmlNode, bProcessingEnabled)`
- [L1783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1783) **binary_expression** `eResult == XMLR_EOS`
- [L1784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1784) **return_statement** `return eResult;`


### CXmlReader::GotoNextElement — [L1792–1821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1792-L1821)

`int CXmlReader::GotoNextElement(CXmlNode& rXmlNode, DWORD dwGotoFlags)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1794) **for_statement** `for (;;)`
- [L1796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1796) **call_expression** `ReadNext(rXmlNode)`
- [L1796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1796) **init_declarator** `iResult = ReadNext(rXmlNode)`
- [L1797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1797) **binary_expression** `iResult == 0`
- [L1797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1797) **if_statement** `if (iResult == 0)`
- [L1799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1799) **binary_expression** `dwGotoFlags & XGF_ALLOW_ELEMENT_END`
- [L1799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1799) **if_statement** `if (dwGotoFlags & XGF_ALLOW_ELEMENT_END)`
- [L1800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1800) **return_statement** `return XMLR_EOF;`
- [L1801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1801) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedEndOfStream`
- [L1802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1802) **return_statement** `return XMLR_ERROR;`
- [L1804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1804) **binary_expression** `iResult == MAXSIZE_T`
- [L1804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1804) **if_statement** `if (iResult == MAXSIZE_T)`
- [L1806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1806) **return_statement** `return XMLR_ERROR;`
- [L1808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1808) **binary_expression** `rXmlNode.m_eNodeType == CXmlNode::XNT_ELEMENT`
- [L1808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1808) **if_statement** `if (rXmlNode.m_eNodeType == CXmlNode::XNT_ELEMENT \|\| rXmlNode.m_eNodeType == CXmlNode::XNT_ELEMENT_BEGIN)`
- [L1808–1809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1808-L1809) **binary_expression** `rXmlNode.m_eNodeType == CXmlNode::XNT_ELEMENT \|\| rXmlNode.m_eNodeType == CXmlNode::XNT_ELEMENT_BEGIN`
- [L1809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1809) **binary_expression** `rXmlNode.m_eNodeType == CXmlNode::XNT_ELEMENT_BEGIN`
- [L1811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1811) **return_statement** `return XMLR_EOS;`
- [L1813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1813) **binary_expression** `rXmlNode.m_eNodeType == CXmlNode::XNT_ELEMENT_END`
- [L1813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1813) **if_statement** `if (rXmlNode.m_eNodeType == CXmlNode::XNT_ELEMENT_END)`
- [L1815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1815) **binary_expression** `dwGotoFlags & XGF_ALLOW_ELEMENT_END`
- [L1815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1815) **if_statement** `if (dwGotoFlags & XGF_ALLOW_ELEMENT_END)`
- [L1816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1816) **return_statement** `return XMLR_EOS;`
- [L1817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1817) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedEndOfElement`
- [L1818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1818) **return_statement** `return XMLR_ERROR;`


### CXmlReader::GotoNextElementEnd — [L1827–1859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1827-L1859)

`int CXmlReader::GotoNextElementEnd(CXmlNode& rXmlNode, DWORD dwGotoFlags)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1829) **init_declarator** `iNestedCount = 0`
- [L1830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1830) **for_statement** `for (;;)`
- [L1832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1832) **call_expression** `ReadNext(rXmlNode)`
- [L1832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1832) **init_declarator** `iResult = ReadNext(rXmlNode)`
- [L1833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1833) **binary_expression** `iResult == 0`
- [L1833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1833) **if_statement** `if (iResult == 0)`
- [L1835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1835) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedEndOfStream`
- [L1836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1836) **return_statement** `return XMLR_ERROR;`
- [L1838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1838) **binary_expression** `iResult == MAXSIZE_T`
- [L1838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1838) **if_statement** `if (iResult == MAXSIZE_T)`
- [L1840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1840) **return_statement** `return XMLR_ERROR;`
- [L1842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1842) **binary_expression** `rXmlNode.m_eNodeType == CXmlNode::XNT_ELEMENT_BEGIN`
- [L1842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1842) **if_statement** `if (rXmlNode.m_eNodeType == CXmlNode::XNT_ELEMENT_BEGIN)`
- [L1844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1844) **binary_expression** `(dwGotoFlags & XGF_ALLOW_NESTED_ELEMENTS) == 0`
- [L1844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1844) **binary_expression** `dwGotoFlags & XGF_ALLOW_NESTED_ELEMENTS`
- [L1844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1844) **binary_expression** `iNestedCount > 0`
- [L1844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1844) **binary_expression** `iNestedCount > 0 && (dwGotoFlags & XGF_ALLOW_NESTED_ELEMENTS) == 0`
- [L1844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1844) **if_statement** `if (iNestedCount > 0 && (dwGotoFlags & XGF_ALLOW_NESTED_ELEMENTS) == 0)`
- [L1846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1846) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedElement`
- [L1847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1847) **return_statement** `return XMLR_ERROR;`
- [L1849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1849) **update_expression** `++iNestedCount`
- [L1851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1851) **binary_expression** `rXmlNode.m_eNodeType == CXmlNode::XNT_ELEMENT_END`
- [L1851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1851) **if_statement** `if (rXmlNode.m_eNodeType == CXmlNode::XNT_ELEMENT_END)`
- [L1853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1853) **binary_expression** `iNestedCount > 0`
- [L1853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1853) **if_statement** `if (iNestedCount > 0)`
- [L1854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1854) **update_expression** `--iNestedCount`
- [L1856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1856) **return_statement** `return XMLR_EOS;`


### CXmlReader::GotoNextElement — [L1867–1883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1867-L1883)

`int CXmlReader::GotoNextElement(PCTSTR pszName, CXmlNode& rXmlNode, DWORD dwGotoFlags)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1869) **call_expression** `GotoNextElement(rXmlNode, dwGotoFlags)`
- [L1869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1869) **init_declarator** `iResult = GotoNextElement(rXmlNode, dwGotoFlags)`
- [L1870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1870) **binary_expression** `iResult <= 0`
- [L1870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1870) **if_statement** `if (iResult <= 0)`
- [L1871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1871) **return_statement** `return iResult;`
- [L1872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1872) **binary_expression** `rXmlNode.m_eNodeType == CXmlNode::XNT_ELEMENT_END`
- [L1872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1872) **if_statement** `if (rXmlNode.m_eNodeType == CXmlNode::XNT_ELEMENT_END)`
- [L1874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1874) **binary_expression** `dwGotoFlags & XGF_ALLOW_ELEMENT_END`
- [L1874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1874) **call_expression** `_ASSERTE(dwGotoFlags & XGF_ALLOW_ELEMENT_END)`
- [L1875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1875) **return_statement** `return XMLR_EOS;`
- [L1877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1877) **binary_expression** `_tcscmp(rXmlNode.m_strNodeName, pszName) != 0`
- [L1877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1877) **call_expression** `_tcscmp(rXmlNode.m_strNodeName, pszName)`
- [L1877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1877) **if_statement** `if (_tcscmp(rXmlNode.m_strNodeName, pszName) != 0)`
- [L1879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1879) **assignment_expression** `m_pszErrorMessage = g_pszXmlErrorUnexpectedElement`
- [L1880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp#L1880) **return_statement** `return XMLR_ERROR;`
