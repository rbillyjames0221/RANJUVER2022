# RanSource/Lib_Engine/GUInterface/tinyxml.h — part 1

[Back to file index](tinyxml.h.md)

## Includes
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L34) `ctype.h` — external/unresolved
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L36) `stdio.h` — external/unresolved
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L37) `stdlib.h` — external/unresolved
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L38) `string.h` — external/unresolved
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L39) `assert.h` — external/unresolved
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L48) `string` — external/unresolved
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L49) `iostream` — external/unresolved
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L50) `sstream` — external/unresolved
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L53) `tinystr.h` — external/unresolved


## Types, fields, declarations, enumerators and macros
- [L27–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L27-L28) **preproc_def** `#define TINYXML_INCLUDED`
- [L43–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L43-L44) **preproc_def** `#define DEBUG`
- [L46–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L46-L47) **preproc_def** `#define TIXML_USE_STL`
- [L51–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L51-L52) **preproc_def** `#define TIXML_STRING std::string`
- [L54–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L54-L55) **preproc_def** `#define TIXML_STRING TiXmlString`
- [L61–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L61-L62) **preproc_def** `#define TIXML_SAFE`
- [L66–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L66-L67) **preproc_def** `#define TIXML_SNPRINTF _snprintf_s`
- [L67–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L67-L68) **preproc_def** `#define TIXML_SNSCANF _snscanf_s`
- [L71–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L71-L72) **preproc_def** `#define TIXML_SNPRINTF _snprintf`
- [L72–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L72-L73) **preproc_def** `#define TIXML_SNSCANF _snscanf`
- [L76–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L76-L77) **preproc_def** `#define TIXML_SNPRINTF snprintf`
- [L77–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L77-L78) **preproc_def** `#define TIXML_SNSCANF snscanf`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L81) **class_specifier** `TiXmlDocument`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L82) **class_specifier** `TiXmlElement`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L83) **class_specifier** `TiXmlComment`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L84) **class_specifier** `TiXmlUnknown`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L85) **class_specifier** `TiXmlAttribute`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L86) **class_specifier** `TiXmlText`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L87) **class_specifier** `TiXmlDeclaration`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L88) **class_specifier** `TiXmlParsingData`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L90) **declaration** `const int TIXML_MAJOR_VERSION = 2;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L91) **declaration** `const int TIXML_MINOR_VERSION = 5;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L92) **declaration** `const int TIXML_PATCH_VERSION = 2;`
- [L97–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L97-L104) **struct_specifier** `TiXmlCursor`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L102) **field_declaration** `int row;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L103) **field_declaration** `int col;`
- [L125–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L125-L148) **class_specifier** `TiXmlVisitor`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L153) **enumerator** `TIXML_SUCCESS`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L154) **enumerator** `TIXML_NO_ATTRIBUTE`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L155) **enumerator** `TIXML_WRONG_TYPE`
- [L160–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L160-L165) **enum_specifier** `TiXmlEncoding`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L162) **enumerator** `TIXML_ENCODING_UNKNOWN`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L163) **enumerator** `TIXML_ENCODING_UTF8`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L164) **enumerator** `TIXML_ENCODING_LEGACY`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L167) **declaration** `const TiXmlEncoding TIXML_DEFAULT_ENCODING = TIXML_ENCODING_UNKNOWN;`
- [L191–411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L191-L411) **class_specifier** `TiXmlBase`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L210) **field_declaration** `virtual void Print( FILE* cfile, int depth ) const = 0;`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L211) **field_declaration** `virtual void PrintData ( TIXML_STRING& data, int depth ) = 0;`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L251) **field_declaration** `static const int utf8ByteTable[256];`
- [L253–255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L253-L255) **field_declaration** `virtual const char* Parse( const char* p, TiXmlParsingData* data, TiXmlEncoding encoding /*= TIXML_ENCODING_UNKNOWN */ ) = 0;`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L259) **enumerator** `TIXML_NO_ERROR = 0`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L260) **enumerator** `TIXML_ERROR`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L261) **enumerator** `TIXML_ERROR_OPENING_FILE`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L262) **enumerator** `TIXML_ERROR_OUT_OF_MEMORY`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L263) **enumerator** `TIXML_ERROR_PARSING_ELEMENT`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L264) **enumerator** `TIXML_ERROR_FAILED_TO_READ_ELEMENT_NAME`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L265) **enumerator** `TIXML_ERROR_READING_ELEMENT_VALUE`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L266) **enumerator** `TIXML_ERROR_READING_ATTRIBUTES`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L267) **enumerator** `TIXML_ERROR_PARSING_EMPTY`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L268) **enumerator** `TIXML_ERROR_READING_END_TAG`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L269) **enumerator** `TIXML_ERROR_PARSING_UNKNOWN`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L270) **enumerator** `TIXML_ERROR_PARSING_COMMENT`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L271) **enumerator** `TIXML_ERROR_PARSING_DECLARATION`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L272) **enumerator** `TIXML_ERROR_DOCUMENT_EMPTY`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L273) **enumerator** `TIXML_ERROR_EMBEDDED_NULL`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L274) **enumerator** `TIXML_ERROR_PARSING_CDATA`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L275) **enumerator** `TIXML_ERROR_DOCUMENT_TOP_ONLY`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L277) **enumerator** `TIXML_ERROR_STRING_COUNT`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L282) **field_declaration** `static const char* SkipWhiteSpace( const char*, TiXmlEncoding encoding );`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L295) **field_declaration** `static bool StreamWhiteSpace( std::istream * in, TIXML_STRING * tag );`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L296) **field_declaration** `static bool StreamTo( std::istream * in, int character, TIXML_STRING * tag );`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L303) **field_declaration** `static const char* ReadName( const char* p, TIXML_STRING* name, TiXmlEncoding encoding );`
- [L308–313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L308-L313) **field_declaration** `static const char* ReadText( const char* in, // where to start TIXML_STRING* text, // the string read bool ignoreWhiteSpace, // whether to keep the white space const char* endTag, // what ends this text bool ignoreCase, // whether to ignore case in the end tag TiXmlEncoding encoding );`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L316) **field_declaration** `static const char* GetEntity( const char* in, char* value, int* length, TiXmlEncoding encoding );`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L358) **field_declaration** `static void PutString( const TIXML_STRING& str, TIXML_STRING* out );`
- [L363–366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L363-L366) **field_declaration** `static bool StringEqual( const char* p, const char* endTag, bool ignoreCase, TiXmlEncoding encoding );`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L368) **field_declaration** `static const char* errorString[ TIXML_ERROR_STRING_COUNT ];`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L370) **field_declaration** `TiXmlCursor location;`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L373) **field_declaration** `void* userData;`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L377) **field_declaration** `static int IsAlpha( unsigned char anyByte, TiXmlEncoding encoding );`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L378) **field_declaration** `static int IsAlphaNum( unsigned char anyByte, TiXmlEncoding encoding );`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L391) **field_declaration** `static void ConvertUTF32ToUTF8( unsigned long input, char* output, int* length );`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L394) **declaration** `TiXmlBase( const TiXmlBase& );`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L395) **field_declaration** `void operator=( const TiXmlBase& base );`
- [L397–402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L397-L402) **struct_specifier** `Entity`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L399) **field_declaration** `const char* str;`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L400) **field_declaration** `unsigned int strLength;`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L401) **field_declaration** `char chr;`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L405) **enumerator** `NUM_ENTITY = 5`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L406) **enumerator** `MAX_ENTITY_LENGTH = 6`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L409) **field_declaration** `static Entity entity[ NUM_ENTITY ];`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L410) **field_declaration** `static bool condenseWhiteSpace;`
- [L420–764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L420-L764) **class_specifier** `TiXmlNode`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L431) **declaration** `std::istream& operator >> (std::istream& in, TiXmlNode& base);`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L449) **declaration** `std::ostream& operator<< (std::ostream& out, const TiXmlNode& base);`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L452) **declaration** `std::string& operator<< (std::string& out, const TiXmlNode& base );`
- [L459–468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L459-L468) **enum_specifier** `NodeType`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L461) **enumerator** `DOCUMENT`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L462) **enumerator** `ELEMENT`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L463) **enumerator** `COMMENT`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L464) **enumerator** `UNKNOWN`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L465) **enumerator** `TEXT`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L466) **enumerator** `DECLARATION`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L467) **enumerator** `TYPECOUNT`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L470) **declaration** `virtual ~TiXmlNode();`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L511) **field_declaration** `void Clear();`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L519) **field_declaration** `const TiXmlNode* FirstChild( const char * value ) const;`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L529) **field_declaration** `const TiXmlNode* LastChild( const char * value ) const;`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L557) **field_declaration** `const TiXmlNode* IterateChildren( const TiXmlNode* previous ) const;`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L563) **field_declaration** `const TiXmlNode* IterateChildren( const char * value, const TiXmlNode* previous ) const;`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L576) **field_declaration** `TiXmlNode* InsertEndChild( const TiXmlNode& addThis );`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L588) **field_declaration** `TiXmlNode* LinkEndChild( TiXmlNode* addThis );`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L593) **field_declaration** `TiXmlNode* InsertBeforeChild( TiXmlNode* beforeThis, const TiXmlNode& addThis );`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L598) **field_declaration** `TiXmlNode* InsertAfterChild( TiXmlNode* afterThis, const TiXmlNode& addThis );`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L603) **field_declaration** `TiXmlNode* ReplaceChild( TiXmlNode* replaceThis, const TiXmlNode& withThis );`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L606) **field_declaration** `bool RemoveChild( TiXmlNode* removeThis );`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L613) **field_declaration** `const TiXmlNode* PreviousSibling( const char * ) const;`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L630) **field_declaration** `const TiXmlNode* NextSibling( const char * ) const;`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L639) **field_declaration** `const TiXmlElement* NextSiblingElement() const;`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L648) **field_declaration** `const TiXmlElement* NextSiblingElement( const char * ) const;`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L659) **field_declaration** `const TiXmlElement* FirstChildElement() const;`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L665) **field_declaration** `const TiXmlElement* FirstChildElement( const char * _value ) const;`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L684) **field_declaration** `const TiXmlDocument* GetDocument() const;`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L709) **field_declaration** `virtual TiXmlNode* Clone() const = 0;`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L733) **field_declaration** `virtual bool Accept( TiXmlVisitor* visitor ) const = 0;`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L736) **declaration** `TiXmlNode( NodeType _type );`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L740) **field_declaration** `void CopyTo( TiXmlNode* target ) const;`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L744) **field_declaration** `virtual void StreamIn( std::istream* in, TIXML_STRING* tag ) = 0;`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L748) **field_declaration** `TiXmlNode* Identify( const char* start, TiXmlEncoding encoding );`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L750) **field_declaration** `TiXmlNode* parent;`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L751) **field_declaration** `NodeType type;`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L753) **field_declaration** `TiXmlNode* firstChild;`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L754) **field_declaration** `TiXmlNode* lastChild;`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L756) **field_declaration** `TIXML_STRING value;`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L758) **field_declaration** `TiXmlNode* prev;`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L759) **field_declaration** `TiXmlNode* next;`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L762) **declaration** `TiXmlNode( const TiXmlNode& );`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L763) **field_declaration** `void operator=( const TiXmlNode& base );`
- [L774–885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L774-L885) **class_specifier** `TiXmlAttribute`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L811) **field_declaration** `int IntValue() const;`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L812) **field_declaration** `double DoubleValue() const;`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L826) **field_declaration** `int QueryIntValue( int* _value ) const;`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L828) **field_declaration** `int QueryDoubleValue( double* _value ) const;`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L833) **field_declaration** `void SetIntValue( int _value );`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L834) **field_declaration** `void SetDoubleValue( double _value );`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L844) **field_declaration** `const TiXmlAttribute* Next() const;`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L850) **field_declaration** `const TiXmlAttribute* Previous() const;`
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L862) **field_declaration** `virtual const char* Parse( const char* p, TiXmlParsingData* data, TiXmlEncoding encoding );`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L868) **field_declaration** `void Print( FILE* cfile, int depth, TIXML_STRING* str ) const;`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L870) **field_declaration** `virtual void PrintData( TIXML_STRING& data, int depth );`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L877) **declaration** `TiXmlAttribute( const TiXmlAttribute& );`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L878) **field_declaration** `void operator=( const TiXmlAttribute& base );`
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L880) **field_declaration** `TiXmlDocument* document;`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L881) **field_declaration** `TIXML_STRING name;`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L882) **field_declaration** `TIXML_STRING value;`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L883) **field_declaration** `TiXmlAttribute* prev;`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L884) **field_declaration** `TiXmlAttribute* next;`
- [L900–933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L900-L933) **class_specifier** `TiXmlAttributeSet`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L903) **declaration** `TiXmlAttributeSet();`
- [L904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L904) **declaration** `~TiXmlAttributeSet();`
- [L906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L906) **field_declaration** `void Add( TiXmlAttribute* attribute );`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L907) **field_declaration** `void Remove( TiXmlAttribute* attribute );`
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L914) **field_declaration** `const TiXmlAttribute* Find( const char* _name ) const;`
- [L919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L919) **field_declaration** `const TiXmlAttribute* Find( const std::string& _name ) const;`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L929) **declaration** `TiXmlAttributeSet( const TiXmlAttributeSet& );`
- [L930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L930) **field_declaration** `void operator=( const TiXmlAttributeSet& );`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L932) **field_declaration** `TiXmlAttribute sentinel;`
- [L940–1128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L940-L1128) **class_specifier** `TiXmlElement`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L944) **declaration** `TiXmlElement (const char * in_value);`
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L948) **declaration** `TiXmlElement( const std::string& _value );`
- [L951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L951) **declaration** `TiXmlElement( const TiXmlElement& );`
- [L953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L953) **field_declaration** `void operator=( const TiXmlElement& base );`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L955) **declaration** `virtual ~TiXmlElement();`
- [L960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L960) **field_declaration** `const char* Attribute( const char* name ) const;`
- [L968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L968) **field_declaration** `const char* Attribute( const char* name, int* i ) const;`
- [L976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L976) **field_declaration** `const char* Attribute( const char* name, double* d ) const;`
- [L985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L985) **field_declaration** `int QueryIntAttribute( const char* name, int* _value ) const;`
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L987) **field_declaration** `int QueryDoubleAttribute( const char* name, double* _value ) const;`
- [L1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1021) **field_declaration** `void SetAttribute( const char* name, const char * _value );`
- [L1024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1024) **field_declaration** `const std::string* Attribute( const std::string& name ) const;`
- [L1025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1025) **field_declaration** `const std::string* Attribute( const std::string& name, int* i ) const;`
- [L1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1026) **field_declaration** `const std::string* Attribute( const std::string& name, double* d ) const;`
- [L1027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1027) **field_declaration** `int QueryIntAttribute( const std::string& name, int* _value ) const;`
- [L1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1028) **field_declaration** `int QueryDoubleAttribute( const std::string& name, double* _value ) const;`
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1031) **field_declaration** `void SetAttribute( const std::string& name, const std::string& _value );`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1033) **field_declaration** `void SetAttribute( const std::string& name, int _value );`
- [L1039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1039) **field_declaration** `void SetAttribute( const char * name, int value );`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1044) **field_declaration** `void SetDoubleAttribute( const char * name, double value );`
- [L1048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1048) **field_declaration** `void RemoveAttribute( const char * name );`
- [L1090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1090) **field_declaration** `const char* GetText() const;`
- [L1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1093) **field_declaration** `virtual TiXmlNode* Clone() const;`
- [L1095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1095) **field_declaration** `virtual void Print( FILE* cfile, int depth ) const;`
- [L1096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1096) **field_declaration** `virtual void PrintData( TIXML_STRING& data, int depth );`
- [L1101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1101) **field_declaration** `virtual const char* Parse( const char* p, TiXmlParsingData* data, TiXmlEncoding encoding );`
- [L1108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1108) **field_declaration** `virtual bool Accept( TiXmlVisitor* visitor ) const;`
- [L1112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1112) **field_declaration** `void CopyTo( TiXmlElement* target ) const;`
- [L1113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1113) **field_declaration** `void ClearThis();`
- [L1117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1117) **field_declaration** `virtual void StreamIn( std::istream * in, TIXML_STRING * tag );`
- [L1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1123) **field_declaration** `const char* ReadValue( const char* in, TiXmlParsingData* prevData, TiXmlEncoding encoding );`
- [L1127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1127) **field_declaration** `TiXmlAttributeSet attributeSet;`
- [L1133–1176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1133-L1176) **class_specifier** `TiXmlComment`
- [L1142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1142) **declaration** `TiXmlComment( const TiXmlComment& );`
- [L1143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1143) **field_declaration** `void operator=( const TiXmlComment& base );`
- [L1148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1148) **field_declaration** `virtual TiXmlNode* Clone() const;`
- [L1150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1150) **field_declaration** `virtual void Print( FILE* cfile, int depth ) const;`
- [L1151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1151) **field_declaration** `virtual void PrintData( TIXML_STRING& data, int depth );`
- [L1156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1156) **field_declaration** `virtual const char* Parse( const char* p, TiXmlParsingData* data, TiXmlEncoding encoding );`
- [L1163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1163) **field_declaration** `virtual bool Accept( TiXmlVisitor* visitor ) const;`
- [L1166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1166) **field_declaration** `void CopyTo( TiXmlComment* target ) const;`
- [L1170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1170) **field_declaration** `virtual void StreamIn( std::istream * in, TIXML_STRING * tag );`
- [L1184–1242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1184-L1242) **class_specifier** `TiXmlText`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1212) **field_declaration** `virtual void Print( FILE* cfile, int depth ) const;`
- [L1213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1213) **field_declaration** `virtual void PrintData( TIXML_STRING& data, int depth );`
- [L1220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1220) **field_declaration** `virtual const char* Parse( const char* p, TiXmlParsingData* data, TiXmlEncoding encoding );`
- [L1227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1227) **field_declaration** `virtual bool Accept( TiXmlVisitor* content ) const;`
- [L1231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1231) **field_declaration** `virtual TiXmlNode* Clone() const;`
- [L1232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1232) **field_declaration** `void CopyTo( TiXmlText* target ) const;`
- [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1234) **field_declaration** `bool Blank() const;`
- [L1237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1237) **field_declaration** `virtual void StreamIn( std::istream * in, TIXML_STRING * tag );`
- [L1241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1241) **field_declaration** `bool cdata;`
- [L1258–1319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1258-L1319) **class_specifier** `TiXmlDeclaration`
- [L1266–1268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1266-L1268) **declaration** `TiXmlDeclaration( const std::string& _version, const std::string& _encoding, const std::string& _standalone );`
- [L1272–1274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1272-L1274) **declaration** `TiXmlDeclaration( const char* _version, const char* _encoding, const char* _standalone );`
- [L1276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1276) **declaration** `TiXmlDeclaration( const TiXmlDeclaration& copy );`
- [L1277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1277) **field_declaration** `void operator=( const TiXmlDeclaration& copy );`
- [L1289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1289) **field_declaration** `virtual TiXmlNode* Clone() const;`
- [L1291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1291) **field_declaration** `virtual void Print( FILE* cfile, int depth, TIXML_STRING* str ) const;`
- [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1296) **field_declaration** `virtual void PrintData( TIXML_STRING& data, int depth );`
- [L1298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1298) **field_declaration** `virtual const char* Parse( const char* p, TiXmlParsingData* data, TiXmlEncoding encoding );`
- [L1305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1305) **field_declaration** `virtual bool Accept( TiXmlVisitor* visitor ) const;`
- [L1308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1308) **field_declaration** `void CopyTo( TiXmlDeclaration* target ) const;`
- [L1311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1311) **field_declaration** `virtual void StreamIn( std::istream * in, TIXML_STRING * tag );`
- [L1316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1316) **field_declaration** `TIXML_STRING version;`
- [L1317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1317) **field_declaration** `TIXML_STRING encoding;`
- [L1318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1318) **field_declaration** `TIXML_STRING standalone;`
- [L1329–1362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1329-L1362) **class_specifier** `TiXmlUnknown`
- [L1339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1339) **field_declaration** `virtual TiXmlNode* Clone() const;`
- [L1341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1341) **field_declaration** `virtual void Print( FILE* cfile, int depth ) const;`
- [L1342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1342) **field_declaration** `virtual void PrintData( TIXML_STRING& data, int depth );`
- [L1344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1344) **field_declaration** `virtual const char* Parse( const char* p, TiXmlParsingData* data, TiXmlEncoding encoding );`
- [L1351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1351) **field_declaration** `virtual bool Accept( TiXmlVisitor* content ) const;`
- [L1354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1354) **field_declaration** `void CopyTo( TiXmlUnknown* target ) const;`
- [L1357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1357) **field_declaration** `virtual void StreamIn( std::istream * in, TIXML_STRING * tag );`
- [L1369–1552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1369-L1552) **class_specifier** `TiXmlDocument`
- [L1373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1373) **declaration** `TiXmlDocument();`
- [L1375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1375) **declaration** `TiXmlDocument( const char * documentName );`
- [L1379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1379) **declaration** `TiXmlDocument( const std::string& documentName );`
- [L1382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1382) **declaration** `TiXmlDocument( const TiXmlDocument& copy );`
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1383) **field_declaration** `void operator=( const TiXmlDocument& copy );`
- [L1391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1391) **field_declaration** `bool LoadFile( TiXmlEncoding encoding = TIXML_DEFAULT_ENCODING );`
- [L1393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1393) **field_declaration** `bool SaveFile() const;`
- [L1395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1395) **field_declaration** `bool LoadFile( const char * filename, TiXmlEncoding encoding = TIXML_DEFAULT_ENCODING );`
- [L1397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1397) **field_declaration** `bool SaveFile( const char * filename ) const;`
- [L1403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1403) **field_declaration** `bool LoadFile( FILE*, TiXmlEncoding encoding = TIXML_DEFAULT_ENCODING );`
- [L1405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1405) **field_declaration** `bool SaveFile( FILE* ) const;`
- [L1407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1407) **field_declaration** `bool LoadString ( const char* szXmlData, TiXmlEncoding encoding = TIXML_DEFAULT_ENCODING );`
- [L1409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1409) **field_declaration** `bool SaveData();`
- [L1430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1430) **field_declaration** `virtual const char* Parse( const char* p, TiXmlParsingData* data = 0, TiXmlEncoding encoding = TIXML_DEFAULT_ENCODING );`
- [L1512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1512) **field_declaration** `virtual void Print( FILE* cfile, int depth = 0 ) const;`
- [L1513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1513) **field_declaration** `virtual void PrintData ( TIXML_STRING& data, int depth = 0 );`
- [L1516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1516) **field_declaration** `void SetError( int err, const char* errorLocation, TiXmlParsingData* prevData, TiXmlEncoding encoding );`
- [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1523) **field_declaration** `virtual bool Accept( TiXmlVisitor* content ) const;`
- [L1529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1529) **field_declaration** `virtual TiXmlNode* Clone() const;`
- [L1531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1531) **field_declaration** `virtual void StreamIn( std::istream * in, TIXML_STRING * tag );`
- [L1535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1535) **field_declaration** `void CopyTo( TiXmlDocument* target ) const;`
- [L1537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1537) **field_declaration** `bool error;`
- [L1538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1538) **field_declaration** `int errorId;`
- [L1539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1539) **field_declaration** `TIXML_STRING errorDesc;`
- [L1540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1540) **field_declaration** `int tabsize;`
- [L1541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1541) **field_declaration** `TiXmlCursor errorLocation;`
- [L1542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1542) **field_declaration** `bool useMicrosoftBOM;`
- [L1544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1544) **field_declaration** `TIXML_STRING m_data;`
- [L1546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1546) **field_declaration** `bool bUseXmlCrypt;`
- [L1635–1712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1635-L1712) **class_specifier** `TiXmlHandle`
- [L1645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1645) **field_declaration** `TiXmlHandle FirstChild() const;`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1647) **field_declaration** `TiXmlHandle FirstChild( const char * value ) const;`
- [L1649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1649) **field_declaration** `TiXmlHandle FirstChildElement() const;`
- [L1651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1651) **field_declaration** `TiXmlHandle FirstChildElement( const char * value ) const;`
- [L1656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1656) **field_declaration** `TiXmlHandle Child( const char* value, int index ) const;`
- [L1660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1660) **field_declaration** `TiXmlHandle Child( int index ) const;`
- [L1665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1665) **field_declaration** `TiXmlHandle ChildElement( const char* value, int index ) const;`
- [L1670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1670) **field_declaration** `TiXmlHandle ChildElement( int index ) const;`
- [L1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1711) **field_declaration** `TiXmlNode* node;`
- [L1734–1795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1734-L1795) **class_specifier** `TiXmlPrinter`
- [L1740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1740) **field_declaration** `virtual bool VisitEnter( const TiXmlDocument& doc );`
- [L1741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1741) **field_declaration** `virtual bool VisitExit( const TiXmlDocument& doc );`
- [L1743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1743) **field_declaration** `virtual bool VisitEnter( const TiXmlElement& element, const TiXmlAttribute* firstAttribute );`
- [L1744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1744) **field_declaration** `virtual bool VisitExit( const TiXmlElement& element );`
- [L1746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1746) **field_declaration** `virtual bool Visit( const TiXmlDeclaration& declaration );`
- [L1747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1747) **field_declaration** `virtual bool Visit( const TiXmlText& text );`
- [L1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1748) **field_declaration** `virtual bool Visit( const TiXmlComment& comment );`
- [L1749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1749) **field_declaration** `virtual bool Visit( const TiXmlUnknown& unknown );`
- [L1790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1790) **field_declaration** `int depth;`
- [L1791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1791) **field_declaration** `bool simpleTextPrint;`
- [L1792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1792) **field_declaration** `TIXML_STRING buffer;`
- [L1793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1793) **field_declaration** `TIXML_STRING indent;`
- [L1794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1794) **field_declaration** `TIXML_STRING lineBreak;`


## Conditional compilation and directives
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L26) `#ifndef TINYXML_INCLUDED`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L27) `#define TINYXML_INCLUDED`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L29) `#ifdef _MSC_VER`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L33) `#endif`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L42) `#if defined( _DEBUG ) && !defined( DEBUG )`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L43) `#define DEBUG`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L44) `#endif`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L46) `#define TIXML_USE_STL`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L47) `#ifdef TIXML_USE_STL`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L51) `#define TIXML_STRING std::string`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L52) `#else`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L54) `#define TIXML_STRING TiXmlString`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L55) `#endif`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L61) `#define TIXML_SAFE`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L63) `#ifdef TIXML_SAFE`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L64) `#if defined(_MSC_VER) && (_MSC_VER >= 1400 )`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L66) `#define TIXML_SNPRINTF _snprintf_s`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L67) `#define TIXML_SNSCANF _snscanf_s`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L68) `#elif defined(_MSC_VER) && (_MSC_VER >= 1200 )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L71) `#define TIXML_SNPRINTF _snprintf`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L72) `#define TIXML_SNSCANF _snscanf`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L73) `#elif defined(__GNUC__) && (__GNUC__ >= 3 )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L76) `#define TIXML_SNPRINTF snprintf`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L77) `#define TIXML_SNSCANF snscanf`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L78) `#endif`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L79) `#endif`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L294) `#ifdef TIXML_USE_STL`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L297) `#endif`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L426) `#ifdef TIXML_USE_STL`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L454) `#endif`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L486) `#ifdef TIXML_USE_STL`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L492) `#endif`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L505) `#ifdef TIXML_USE_STL`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L508) `#endif`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L534) `#ifdef TIXML_USE_STL`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L539) `#endif`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L568) `#ifdef TIXML_USE_STL`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L571) `#endif`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L618) `#ifdef TIXML_USE_STL`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L623) `#endif`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L653) `#ifdef TIXML_USE_STL`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L656) `#endif`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L670) `#ifdef TIXML_USE_STL`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L673) `#endif`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L742) `#ifdef TIXML_USE_STL`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L745) `#endif`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L786) `#ifdef TIXML_USE_STL`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L795) `#endif`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L808) `#ifdef TIXML_USE_STL`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L810) `#endif`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L836) `#ifdef TIXML_USE_STL`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L841) `#endif`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L918) `#ifdef TIXML_USE_STL`
- [L924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L924) `#endif`
- [L946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L946) `#ifdef TIXML_USE_STL`
- [L949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L949) `#endif`
- [L997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L997) `#ifdef TIXML_USE_STL`
- [L1016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1016) `#endif`
- [L1023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1023) `#ifdef TIXML_USE_STL`
- [L1034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1034) `#endif`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1049) `#ifdef TIXML_USE_STL`
- [L1051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1051) `#endif`
- [L1116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1116) `#ifdef TIXML_USE_STL`
- [L1118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1118) `#endif`
- [L1169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1169) `#ifdef TIXML_USE_STL`
- [L1171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1171) `#endif`
- [L1199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1199) `#ifdef TIXML_USE_STL`
- [L1206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1206) `#endif`
- [L1236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1236) `#ifdef TIXML_USE_STL`
- [L1238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1238) `#endif`
- [L1264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1264) `#ifdef TIXML_USE_STL`
- [L1269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1269) `#endif`
- [L1310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1310) `#ifdef TIXML_USE_STL`
- [L1312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1312) `#endif`
- [L1356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1356) `#ifdef TIXML_USE_STL`
- [L1358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1358) `#endif`
- [L1377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1377) `#ifdef TIXML_USE_STL`
- [L1380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1380) `#endif`
- [L1411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1411) `#ifdef TIXML_USE_STL`
- [L1424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1424) `#endif`
- [L1530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1530) `#ifdef TIXML_USE_STL`
- [L1532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1532) `#endif`
- [L1672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1672) `#ifdef TIXML_USE_STL`
- [L1678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1678) `#endif`
- [L1776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1776) `#ifdef TIXML_USE_STL`
- [L1779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1779) `#endif`
- [L1798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1798) `#ifdef _MSC_VER`
- [L1800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1800) `#endif`
- [L1802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1802) `#endif`


## Function list
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L99) `TiXmlCursor()` → [`TiXmlCursor`](../../../symbols/f9.md#sym-f91d6a7dd979dbb6156ffebdee8fa12ef4393614)
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L100) `void Clear()` → [`Clear`](../../../symbols/71.md#sym-719ea396ad92e01b4757ec2b93bb1e5f270f771d)
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L128) `virtual ~TiXmlVisitor()` → [`~TiXmlVisitor`](../../../symbols/2e.md#sym-2efaf8f9e0fb4a5f18685bac78fbb1f9d84c1e4f)
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L131) `virtual bool VisitEnter( const TiXmlDocument& doc )` → [`VisitEnter`](../../../symbols/ed.md#sym-ed6987e8c7efb277a275663b0aa55baaa99a1be8)
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L133) `virtual bool VisitExit( const TiXmlDocument& doc )` → [`VisitExit`](../../../symbols/ae.md#sym-aed5515474feacc1ed82788fd82053b5075fb428)
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L136) `virtual bool VisitEnter( const TiXmlElement& element, const TiXmlAttribute* firstAttribute )` → [`VisitEnter`](../../../symbols/ed.md#sym-ed6987e8c7efb277a275663b0aa55baaa99a1be8)
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L138) `virtual bool VisitExit( const TiXmlElement& element )` → [`VisitExit`](../../../symbols/ae.md#sym-aed5515474feacc1ed82788fd82053b5075fb428)
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L141) `virtual bool Visit( const TiXmlDeclaration& declaration )` → [`Visit`](../../../symbols/7c.md#sym-7c9a8664b15c7dee7f596b0f90d4f31cc93f1293)
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L143) `virtual bool Visit( const TiXmlText& text )` → [`Visit`](../../../symbols/7c.md#sym-7c9a8664b15c7dee7f596b0f90d4f31cc93f1293)
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L145) `virtual bool Visit( const TiXmlComment& comment )` → [`Visit`](../../../symbols/7c.md#sym-7c9a8664b15c7dee7f596b0f90d4f31cc93f1293)
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L147) `virtual bool Visit( const TiXmlUnknown& unknown )` → [`Visit`](../../../symbols/7c.md#sym-7c9a8664b15c7dee7f596b0f90d4f31cc93f1293)
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L198) `TiXmlBase() : userData(0)` → [`TiXmlBase`](../../../symbols/37.md#sym-3724bc10aecc0b8679a413edaf37b9179da628ba)
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L199) `virtual ~TiXmlBase()` → [`~TiXmlBase`](../../../symbols/cf.md#sym-cf27ed3c3299c12bdbc49c94b6ee29cc267ebeb7)
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L219) `static void SetCondenseWhiteSpace( bool condense )` → [`SetCondenseWhiteSpace`](../../../symbols/38.md#sym-38dd6b04c6ee6928572fa0ec9f0ae66ad381846f)
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L222) `static bool IsWhiteSpaceCondensed()` → [`IsWhiteSpaceCondensed`](../../../symbols/f6.md#sym-f68b3164d21197ed0e8d005e8c2e85e33229ee31)
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L242) `int Row() const` → [`Row`](../../../symbols/9b.md#sym-9bf7a8e8909bfd491b38561a42bb2559669d5c63)
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L243) `int Column() const` → [`Column`](../../../symbols/65.md#sym-65ba00e95e60fb8971e699c771908e7c41d91624)
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L245) `void SetUserData( void* user )` → [`SetUserData`](../../../symbols/ac.md#sym-ac1ce57b68c57571e28300071a55bc523443d1a2)
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L246) `void* GetUserData()` → [`GetUserData`](../../../symbols/bb.md#sym-bbfe8a2f798a2e5ead287748c96ee89278a97ad0)
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L247) `const void* GetUserData() const` → [`GetUserData`](../../../symbols/bb.md#sym-bbfe8a2f798a2e5ead287748c96ee89278a97ad0)
- [L283–286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L283-L286) `inline static bool IsWhiteSpace( char c )` → [`IsWhiteSpace`](../../../symbols/0b.md#sym-0b5c645c1cdb862cb42f77629b8b06eccc1a6ffe)
- [L287–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L287-L292) `inline static bool IsWhiteSpace( int c )` → [`IsWhiteSpace`](../../../symbols/0b.md#sym-0b5c645c1cdb862cb42f77629b8b06eccc1a6ffe)
- [L320–354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L320-L354) `inline static const char* GetChar( const char* p, char* _value, int* length, TiXmlEncoding encoding )` → [`GetChar`](../../../symbols/ff.md#sym-ff1e53c965210183a3567ac7d7f481777fb5b5bf)
- [L379–390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L379-L390) `inline static int ToLower( int v, TiXmlEncoding encoding )` → [`ToLower`](../../../symbols/24.md#sym-2458b21542ecbc0f90f413b7ee46521686d711b0)
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L484) `const char *Value() const` → [`Value`](../../../symbols/8d.md#sym-8dce170de238b1feda2ecd9674ea3ca0d068fbcb)
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L491) `const std::string& ValueStr() const` → [`ValueStr`](../../../symbols/da.md#sym-da7bc997ec27122ae21b5142b35c67bcecb1774a)
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L503) `void SetValue(const char * _value)` → [`SetValue`](../../../symbols/fc.md#sym-fc71e83ff796b32382ffabce6100248f19fc7e79)
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L507) `void SetValue( const std::string& _value )` → [`SetValue`](../../../symbols/fc.md#sym-fc71e83ff796b32382ffabce6100248f19fc7e79)
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L514) `TiXmlNode* Parent()` → [`Parent`](../../../symbols/23.md#sym-23d692f07a3fb646a8e54fcd2dc724f4ea2ed2c6)
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L515) `const TiXmlNode* Parent() const` → [`Parent`](../../../symbols/23.md#sym-23d692f07a3fb646a8e54fcd2dc724f4ea2ed2c6)
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L517) `const TiXmlNode* FirstChild() const` → [`FirstChild`](../../../symbols/1d.md#sym-1dc1dc180f0ad2cbf9f37eb8610a9dcb6bf83313)
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L518) `TiXmlNode* FirstChild()` → [`FirstChild`](../../../symbols/1d.md#sym-1dc1dc180f0ad2cbf9f37eb8610a9dcb6bf83313)
- [L521–525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L521-L525) `TiXmlNode* FirstChild( const char * _value )` → [`FirstChild`](../../../symbols/1d.md#sym-1dc1dc180f0ad2cbf9f37eb8610a9dcb6bf83313)
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L526) `const TiXmlNode* LastChild() const` → [`LastChild`](../../../symbols/4b.md#sym-4bfc32c7c0c032715151ab5f6bdd9f28dd4f8a0f)
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L527) `TiXmlNode* LastChild()` → [`LastChild`](../../../symbols/4b.md#sym-4bfc32c7c0c032715151ab5f6bdd9f28dd4f8a0f)
- [L530–532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L530-L532) `TiXmlNode* LastChild( const char * _value )` → [`LastChild`](../../../symbols/4b.md#sym-4bfc32c7c0c032715151ab5f6bdd9f28dd4f8a0f)
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L535) `const TiXmlNode* FirstChild( const std::string& _value ) const` → [`FirstChild`](../../../symbols/1d.md#sym-1dc1dc180f0ad2cbf9f37eb8610a9dcb6bf83313)
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L536) `TiXmlNode* FirstChild( const std::string& _value )` → [`FirstChild`](../../../symbols/1d.md#sym-1dc1dc180f0ad2cbf9f37eb8610a9dcb6bf83313)
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L537) `const TiXmlNode* LastChild( const std::string& _value ) const` → [`LastChild`](../../../symbols/4b.md#sym-4bfc32c7c0c032715151ab5f6bdd9f28dd4f8a0f)
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L538) `TiXmlNode* LastChild( const std::string& _value )` → [`LastChild`](../../../symbols/4b.md#sym-4bfc32c7c0c032715151ab5f6bdd9f28dd4f8a0f)
- [L558–560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L558-L560) `TiXmlNode* IterateChildren( const TiXmlNode* previous )` → [`IterateChildren`](../../../symbols/ff.md#sym-ff9c203fdb1ef76a979c4a0896d62745c596a165)
- [L564–566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L564-L566) `TiXmlNode* IterateChildren( const char * _value, const TiXmlNode* previous )` → [`IterateChildren`](../../../symbols/ff.md#sym-ff9c203fdb1ef76a979c4a0896d62745c596a165)
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L569) `const TiXmlNode* IterateChildren( const std::string& _value, const TiXmlNode* previous ) const` → [`IterateChildren`](../../../symbols/ff.md#sym-ff9c203fdb1ef76a979c4a0896d62745c596a165)
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L570) `TiXmlNode* IterateChildren( const std::string& _value, const TiXmlNode* previous )` → [`IterateChildren`](../../../symbols/ff.md#sym-ff9c203fdb1ef76a979c4a0896d62745c596a165)
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L609) `const TiXmlNode* PreviousSibling() const` → [`PreviousSibling`](../../../symbols/85.md#sym-85cad316d122f8fac72ddb454b1cb046a871d983)
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L610) `TiXmlNode* PreviousSibling()` → [`PreviousSibling`](../../../symbols/85.md#sym-85cad316d122f8fac72ddb454b1cb046a871d983)
- [L614–616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L614-L616) `TiXmlNode* PreviousSibling( const char *_prev )` → [`PreviousSibling`](../../../symbols/85.md#sym-85cad316d122f8fac72ddb454b1cb046a871d983)
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L619) `const TiXmlNode* PreviousSibling( const std::string& _value ) const` → [`PreviousSibling`](../../../symbols/85.md#sym-85cad316d122f8fac72ddb454b1cb046a871d983)
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L620) `TiXmlNode* PreviousSibling( const std::string& _value )` → [`PreviousSibling`](../../../symbols/85.md#sym-85cad316d122f8fac72ddb454b1cb046a871d983)
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L621) `const TiXmlNode* NextSibling( const std::string& _value) const` → [`NextSibling`](../../../symbols/9d.md#sym-9d211e79ba8dc1d842d54c9cd9c4a38eb92d5c6a)
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L622) `TiXmlNode* NextSibling( const std::string& _value)` → [`NextSibling`](../../../symbols/9d.md#sym-9d211e79ba8dc1d842d54c9cd9c4a38eb92d5c6a)
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L626) `const TiXmlNode* NextSibling() const` → [`NextSibling`](../../../symbols/9d.md#sym-9d211e79ba8dc1d842d54c9cd9c4a38eb92d5c6a)
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L627) `TiXmlNode* NextSibling()` → [`NextSibling`](../../../symbols/9d.md#sym-9d211e79ba8dc1d842d54c9cd9c4a38eb92d5c6a)
- [L631–633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L631-L633) `TiXmlNode* NextSibling( const char* _next )` → [`NextSibling`](../../../symbols/9d.md#sym-9d211e79ba8dc1d842d54c9cd9c4a38eb92d5c6a)
- [L640–642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L640-L642) `TiXmlElement* NextSiblingElement()` → [`NextSiblingElement`](../../../symbols/1e.md#sym-1ee0c274b885362986613566b780ee44a25aa0e0)
- [L649–651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L649-L651) `TiXmlElement* NextSiblingElement( const char *_next )` → [`NextSiblingElement`](../../../symbols/1e.md#sym-1ee0c274b885362986613566b780ee44a25aa0e0)
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L654) `const TiXmlElement* NextSiblingElement( const std::string& _value) const` → [`NextSiblingElement`](../../../symbols/1e.md#sym-1ee0c274b885362986613566b780ee44a25aa0e0)
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L655) `TiXmlElement* NextSiblingElement( const std::string& _value)` → [`NextSiblingElement`](../../../symbols/1e.md#sym-1ee0c274b885362986613566b780ee44a25aa0e0)
- [L660–662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L660-L662) `TiXmlElement* FirstChildElement()` → [`FirstChildElement`](../../../symbols/4c.md#sym-4c914fec1c1bc551ccdaa8edccca3d30a945a4cb)
- [L666–668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L666-L668) `TiXmlElement* FirstChildElement( const char * _value )` → [`FirstChildElement`](../../../symbols/4c.md#sym-4c914fec1c1bc551ccdaa8edccca3d30a945a4cb)
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L671) `const TiXmlElement* FirstChildElement( const std::string& _value ) const` → [`FirstChildElement`](../../../symbols/4c.md#sym-4c914fec1c1bc551ccdaa8edccca3d30a945a4cb)
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L672) `TiXmlElement* FirstChildElement( const std::string& _value )` → [`FirstChildElement`](../../../symbols/4c.md#sym-4c914fec1c1bc551ccdaa8edccca3d30a945a4cb)
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L679) `int Type() const` → [`Type`](../../../symbols/3d.md#sym-3deb7456519697ecf4eefc455516c969a3681bae)
- [L685–687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L685-L687) `TiXmlDocument* GetDocument()` → [`GetDocument`](../../../symbols/06.md#sym-06dbdbffd00fbf9e4a21d8a8c4f5261614b2313d)
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L690) `bool NoChildren() const` → [`NoChildren`](../../../symbols/dc.md#sym-dca7a0cfc02f7327bc2ab8f07568cbb74718a6cf)
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L692) `virtual const TiXmlDocument* ToDocument() const` → [`ToDocument`](../../../symbols/65.md#sym-658195becbe7b2363d807304747cb5b9d8007c54)
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L693) `virtual const TiXmlElement* ToElement() const` → [`ToElement`](../../../symbols/ce.md#sym-cefd6c62378f1833fbfd261b48932f2efa2bc483)
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L694) `virtual const TiXmlComment* ToComment() const` → [`ToComment`](../../../symbols/fe.md#sym-feb41c90d0cca93a998af52751e6c7847e90c3c4)
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L695) `virtual const TiXmlUnknown* ToUnknown() const` → [`ToUnknown`](../../../symbols/9c.md#sym-9ca55f298f445e837a56f86d8108d552e95d99fa)
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L696) `virtual const TiXmlText* ToText() const` → [`ToText`](../../../symbols/10.md#sym-10503d7350970175c906d8e68f405f2dcc18dbb2)
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L697) `virtual const TiXmlDeclaration* ToDeclaration() const` → [`ToDeclaration`](../../../symbols/e0.md#sym-e011956e953b82f1526dabace2d4e8196051760c)
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L699) `virtual TiXmlDocument* ToDocument()` → [`ToDocument`](../../../symbols/65.md#sym-658195becbe7b2363d807304747cb5b9d8007c54)
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L700) `virtual TiXmlElement* ToElement()` → [`ToElement`](../../../symbols/ce.md#sym-cefd6c62378f1833fbfd261b48932f2efa2bc483)
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L701) `virtual TiXmlComment* ToComment()` → [`ToComment`](../../../symbols/fe.md#sym-feb41c90d0cca93a998af52751e6c7847e90c3c4)
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L702) `virtual TiXmlUnknown* ToUnknown()` → [`ToUnknown`](../../../symbols/9c.md#sym-9ca55f298f445e837a56f86d8108d552e95d99fa)
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L703) `virtual TiXmlText* ToText()` → [`ToText`](../../../symbols/10.md#sym-10503d7350970175c906d8e68f405f2dcc18dbb2)
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L704) `virtual TiXmlDeclaration* ToDeclaration()` → [`ToDeclaration`](../../../symbols/e0.md#sym-e011956e953b82f1526dabace2d4e8196051760c)
- [L780–784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L780-L784) `TiXmlAttribute() : TiXmlBase()` → [`TiXmlAttribute`](../../../symbols/62.md#sym-624725ba5ca19873c00952fb8720043daeb83b02)
- [L788–794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L788-L794) `TiXmlAttribute( const std::string& _name, const std::string& _value )` → [`TiXmlAttribute`](../../../symbols/62.md#sym-624725ba5ca19873c00952fb8720043daeb83b02)
- [L798–804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L798-L804) `TiXmlAttribute( const char * _name, const char * _value )` → [`TiXmlAttribute`](../../../symbols/62.md#sym-624725ba5ca19873c00952fb8720043daeb83b02)
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L806) `const char* Name() const` → [`Name`](../../../symbols/70.md#sym-709a23220f2c3d64d1e1d6d18c4d5280f8d82fca)
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L807) `const char* Value() const` → [`Value`](../../../symbols/8d.md#sym-8dce170de238b1feda2ecd9674ea3ca0d068fbcb)
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L809) `const std::string& ValueStr() const` → [`ValueStr`](../../../symbols/da.md#sym-da7bc997ec27122ae21b5142b35c67bcecb1774a)
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L815) `const TIXML_STRING& NameTStr() const` → [`NameTStr`](../../../symbols/a8.md#sym-a8cc370ef0054ea97ececb107aa3ad96a79a86c9)
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L830) `void SetName( const char* _name )` → [`SetName`](../../../symbols/55.md#sym-552bedada06b44f5db06cc1e92215581dbe18119)
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L831) `void SetValue( const char* _value )` → [`SetValue`](../../../symbols/fc.md#sym-fc71e83ff796b32382ffabce6100248f19fc7e79)
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L838) `void SetName( const std::string& _name )` → [`SetName`](../../../symbols/55.md#sym-552bedada06b44f5db06cc1e92215581dbe18119)
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L840) `void SetValue( const std::string& _value )` → [`SetValue`](../../../symbols/fc.md#sym-fc71e83ff796b32382ffabce6100248f19fc7e79)
- [L845–847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L845-L847) `TiXmlAttribute* Next()` → [`Next`](../../../symbols/bc.md#sym-bc981983e7f547dc62e19a1e383acfe00782a6d5)
- [L851–853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L851-L853) `TiXmlAttribute* Previous()` → [`Previous`](../../../symbols/50.md#sym-50f94286ba30706a19070d3ec0a0c8d34d6cf6eb)
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L855) `bool operator==( const TiXmlAttribute& rhs ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L856) `bool operator<( const TiXmlAttribute& rhs ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L857) `bool operator>( const TiXmlAttribute& rhs ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L865–867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L865-L867) `virtual void Print( FILE* cfile, int depth ) const` → [`Print`](../../../symbols/5b.md#sym-5b221e9c2a451799d8f37e2b9874409d5e03ab05)
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L874) `void SetDocument( TiXmlDocument* doc )` → [`SetDocument`](../../../symbols/ac.md#sym-ac5ca0bcc4c40b0a97eb51ed5eab35f6e60424e3)
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L909) `const TiXmlAttribute* First() const` → [`First`](../../../symbols/91.md#sym-916a78d701ded328cd66da58a97ef8cd28a99e84)
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L910) `TiXmlAttribute* First()` → [`First`](../../../symbols/91.md#sym-916a78d701ded328cd66da58a97ef8cd28a99e84)
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L911) `const TiXmlAttribute* Last() const` → [`Last`](../../../symbols/d1.md#sym-d1c69a859a9638b242f2dabf8acf1c0b1450ce6b)
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L912) `TiXmlAttribute* Last()` → [`Last`](../../../symbols/d1.md#sym-d1c69a859a9638b242f2dabf8acf1c0b1450ce6b)
- [L915–917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L915-L917) `TiXmlAttribute* Find( const char* _name )` → [`Find`](../../../symbols/df.md#sym-df251b06eefdaa932e97b54fbe9a74d3e606fa61)
- [L920–922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L920-L922) `TiXmlAttribute* Find( const std::string& _name )` → [`Find`](../../../symbols/df.md#sym-df251b06eefdaa932e97b54fbe9a74d3e606fa61)
- [L989–996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L989-L996) `int QueryFloatAttribute( const char* name, float* _value ) const` → [`QueryFloatAttribute`](../../../symbols/d0.md#sym-d0b180d7ead3738568cc5a4ed2391338cf83a56f)
- [L1004–1015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1004-L1015) `int QueryValueAttribute( const std::string& name, T* outValue ) const` → [`QueryValueAttribute`](../../../symbols/d4.md#sym-d4089d1ca8dc42dde0617e8b3a1b377f3b7d4228)
- [L1050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1050) `void RemoveAttribute( const std::string& name )` → [`RemoveAttribute`](../../../symbols/3b.md#sym-3bb0e81cbc16c30f8704c5ff1850e8127eb963a7)
- [L1053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1053) `const TiXmlAttribute* FirstAttribute() const` → [`FirstAttribute`](../../../symbols/16.md#sym-16eab1a018552fd5f72d7926effb7f25fb66d2ce)
- [L1054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1054) `TiXmlAttribute* FirstAttribute()` → [`FirstAttribute`](../../../symbols/16.md#sym-16eab1a018552fd5f72d7926effb7f25fb66d2ce)
- [L1055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1055) `const TiXmlAttribute* LastAttribute() const` → [`LastAttribute`](../../../symbols/2f.md#sym-2f971e131bb93bebf99d44d866500ac87452928b)
- [L1056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1056) `TiXmlAttribute* LastAttribute()` → [`LastAttribute`](../../../symbols/2f.md#sym-2f971e131bb93bebf99d44d866500ac87452928b)
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1103) `virtual const TiXmlElement* ToElement() const` → [`ToElement`](../../../symbols/ce.md#sym-cefd6c62378f1833fbfd261b48932f2efa2bc483)
- [L1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1104) `virtual TiXmlElement* ToElement()` → [`ToElement`](../../../symbols/ce.md#sym-cefd6c62378f1833fbfd261b48932f2efa2bc483)
- [L1137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1137) `TiXmlComment() : TiXmlNode( TiXmlNode::COMMENT )` → [`TiXmlComment`](../../../symbols/84.md#sym-84fad98345f4f18ecc36d3dd4812923e854c9ecd)
- [L1139–1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1139-L1141) `TiXmlComment( const char* _value ) : TiXmlNode( TiXmlNode::COMMENT )` → [`TiXmlComment`](../../../symbols/84.md#sym-84fad98345f4f18ecc36d3dd4812923e854c9ecd)
- [L1145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1145) `virtual ~TiXmlComment()` → [`~TiXmlComment`](../../../symbols/8d.md#sym-8dc10455e514570be9751a850c7c803f9cc72973)
- [L1158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1158) `virtual const TiXmlComment* ToComment() const` → [`ToComment`](../../../symbols/fe.md#sym-feb41c90d0cca93a998af52751e6c7847e90c3c4)
- [L1159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1159) `virtual TiXmlComment* ToComment()` → [`ToComment`](../../../symbols/fe.md#sym-feb41c90d0cca93a998af52751e6c7847e90c3c4)
- [L1192–1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1192-L1196) `TiXmlText (const char * initValue ) : TiXmlNode (TiXmlNode::TEXT)` → [`TiXmlText`](../../../symbols/00.md#sym-001a867a9ca8cc0e25a82943bfbfb1247dc917e1)
- [L1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1197) `virtual ~TiXmlText()` → [`~TiXmlText`](../../../symbols/e7.md#sym-e761d1025a576dddf9f5f0b54187c496e6c3c515)
- [L1201–1205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1201-L1205) `TiXmlText( const std::string& initValue ) : TiXmlNode (TiXmlNode::TEXT)` → [`TiXmlText`](../../../symbols/00.md#sym-001a867a9ca8cc0e25a82943bfbfb1247dc917e1)
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1208) `TiXmlText( const TiXmlText& copy ) : TiXmlNode( TiXmlNode::TEXT )` → [`TiXmlText`](../../../symbols/00.md#sym-001a867a9ca8cc0e25a82943bfbfb1247dc917e1)
- [L1209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1209) `void operator=( const TiXmlText& base )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1216) `bool CDATA() const` → [`CDATA`](../../../symbols/49.md#sym-494bff78142278bf15c7806a089d7c002766f8bd)
- [L1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1218) `void SetCDATA( bool _cdata )` → [`SetCDATA`](../../../symbols/16.md#sym-16b931520d2fb71eaaae20386a747a9c1d9b7766)
- [L1222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1222) `virtual const TiXmlText* ToText() const` → [`ToText`](../../../symbols/10.md#sym-10503d7350970175c906d8e68f405f2dcc18dbb2)
- [L1223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1223) `virtual TiXmlText* ToText()` → [`ToText`](../../../symbols/10.md#sym-10503d7350970175c906d8e68f405f2dcc18dbb2)
- [L1262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1262) `TiXmlDeclaration() : TiXmlNode( TiXmlNode::DECLARATION )` → [`TiXmlDeclaration`](../../../symbols/96.md#sym-9619b0912aa98289464f8f246622fac16507540f)
- [L1279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1279) `virtual ~TiXmlDeclaration()` → [`~TiXmlDeclaration`](../../../symbols/7b.md#sym-7b26d8201e2e5eb6da27c2498bd29a7a882fc45e)
- [L1282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1282) `const char *Version() const` → [`Version`](../../../symbols/2d.md#sym-2da600bf9404843107a9531694f654e5662959e0)
- [L1284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1284) `const char *Encoding() const` → [`Encoding`](../../../symbols/58.md#sym-5821fec7ee87050117e2081a31b307f34868a8ad)
- [L1286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1286) `const char *Standalone() const` → [`Standalone`](../../../symbols/1d.md#sym-1d10323c27ec5f9982ad73377fd582ff949840f8)
- [L1292–1294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1292-L1294) `virtual void Print( FILE* cfile, int depth ) const` → [`Print`](../../../symbols/5b.md#sym-5b221e9c2a451799d8f37e2b9874409d5e03ab05)
- [L1300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1300) `virtual const TiXmlDeclaration* ToDeclaration() const` → [`ToDeclaration`](../../../symbols/e0.md#sym-e011956e953b82f1526dabace2d4e8196051760c)
- [L1301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1301) `virtual TiXmlDeclaration* ToDeclaration()` → [`ToDeclaration`](../../../symbols/e0.md#sym-e011956e953b82f1526dabace2d4e8196051760c)
- [L1332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1332) `TiXmlUnknown() : TiXmlNode( TiXmlNode::UNKNOWN )` → [`TiXmlUnknown`](../../../symbols/77.md#sym-7704866831449fcf74c71e2caad52ead21592b6e)
- [L1333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1333) `virtual ~TiXmlUnknown()` → [`~TiXmlUnknown`](../../../symbols/ba.md#sym-ba3fc176294cb08d3d91017581bd4a0788c85ff1)
- [L1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1335) `TiXmlUnknown( const TiXmlUnknown& copy ) : TiXmlNode( TiXmlNode::UNKNOWN )` → [`TiXmlUnknown`](../../../symbols/77.md#sym-7704866831449fcf74c71e2caad52ead21592b6e)
- [L1336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1336) `void operator=( const TiXmlUnknown& copy )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1346) `virtual const TiXmlUnknown* ToUnknown() const` → [`ToUnknown`](../../../symbols/9c.md#sym-9ca55f298f445e837a56f86d8108d552e95d99fa)
- [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1347) `virtual TiXmlUnknown* ToUnknown()` → [`ToUnknown`](../../../symbols/9c.md#sym-9ca55f298f445e837a56f86d8108d552e95d99fa)
- [L1385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1385) `virtual ~TiXmlDocument()` → [`~TiXmlDocument`](../../../symbols/fd.md#sym-fd67df9d914dcc3d3a1bf1c8fa7203d5c4ecc008)
- [L1412–1417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1412-L1417) `bool LoadFile( const std::string& filename, TiXmlEncoding encoding = TIXML_DEFAULT_ENCODING ) ///< STL std::string version.` → [`LoadFile`](../../../symbols/59.md#sym-59ee7110b16f2ee9279e975045a71b3b2753da6e)
- [L1418–1423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1418-L1423) `bool SaveFile( const std::string& filename ) const ///< STL std::string version.` → [`SaveFile`](../../../symbols/0e.md#sym-0e0d43cdc131307f5e55c025312a19deda084b31)
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1436) `const TiXmlElement* RootElement() const` → [`RootElement`](../../../symbols/89.md#sym-897ea73fc228e8283351a808c16c1b303e1eed56)
- [L1437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1437) `TiXmlElement* RootElement()` → [`RootElement`](../../../symbols/89.md#sym-897ea73fc228e8283351a808c16c1b303e1eed56)
- [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1444) `bool Error() const` → [`Error`](../../../symbols/7f.md#sym-7f2f6a15cf8da2b27e5a4af47b58e7ad71c0b3d9)
- [L1447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1447) `const char * ErrorDesc() const` → [`ErrorDesc`](../../../symbols/e4.md#sym-e4d29012d96b69cfd6279211198e54f08a8bb157)
- [L1452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1452) `int ErrorId() const` → [`ErrorId`](../../../symbols/86.md#sym-8653ebfb1122782659bb9bf674894b27a7fac245)
- [L1461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1461) `int ErrorRow() const` → [`ErrorRow`](../../../symbols/e9.md#sym-e9b92eda71a10fe00a3f1fb151f3c1a199f8b4eb)
- [L1462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1462) `int ErrorCol() const` → [`ErrorCol`](../../../symbols/34.md#sym-34fd034f483e077626f1b2a2871dc34236b640bc)
- [L1488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1488) `void SetTabSize( int _tabsize )` → [`SetTabSize`](../../../symbols/59.md#sym-599f06acd9f4f7de044ff1fd9d5c228f769633eb)
- [L1490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1490) `int TabSize() const` → [`TabSize`](../../../symbols/b2.md#sym-b27e0fddd76d479a8ee482e2a5ff9c1e61deff7d)
- [L1495–1500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1495-L1500) `void ClearError()` → [`ClearError`](../../../symbols/72.md#sym-72e4ba3984e2d4babe8ea4ebb442688dd9c56be0)
- [L1503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1503) `void Print() const` → [`Print`](../../../symbols/5b.md#sym-5b221e9c2a451799d8f37e2b9874409d5e03ab05)
- [L1518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1518) `virtual const TiXmlDocument* ToDocument() const` → [`ToDocument`](../../../symbols/65.md#sym-658195becbe7b2363d807304747cb5b9d8007c54)
- [L1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1519) `virtual TiXmlDocument* ToDocument()` → [`ToDocument`](../../../symbols/65.md#sym-658195becbe7b2363d807304747cb5b9d8007c54)
- [L1525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1525) `std::string& GetFileData()` → [`GetFileData`](../../../symbols/57.md#sym-577bb3c2f353783646d988c020e355e5bf18832b)
- [L1549–1551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1549-L1551) `void SetXMLCrypt( bool bUseCrypt )` → [`SetXMLCrypt`](../../../symbols/b6.md#sym-b6db379fef996e9858895934d9f63aaa5444bb3f)
- [L1639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1639) `TiXmlHandle( TiXmlNode* _node )` → [`TiXmlHandle`](../../../symbols/47.md#sym-4766a187a51cc7484d79ac708bc94d00f6dc2896)
- [L1641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1641) `TiXmlHandle( const TiXmlHandle& ref )` → [`TiXmlHandle`](../../../symbols/47.md#sym-4766a187a51cc7484d79ac708bc94d00f6dc2896)
- [L1642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1642) `TiXmlHandle operator=( const TiXmlHandle& ref )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1673) `TiXmlHandle FirstChild( const std::string& _value ) const` → [`FirstChild`](../../../symbols/1d.md#sym-1dc1dc180f0ad2cbf9f37eb8610a9dcb6bf83313)
- [L1674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1674) `TiXmlHandle FirstChildElement( const std::string& _value ) const` → [`FirstChildElement`](../../../symbols/4c.md#sym-4c914fec1c1bc551ccdaa8edccca3d30a945a4cb)
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1676) `TiXmlHandle Child( const std::string& _value, int index ) const` → [`Child`](../../../symbols/68.md#sym-6842c74c4d5122bd28c5c4fc9d30c451e8a95d41)
- [L1677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1677) `TiXmlHandle ChildElement( const std::string& _value, int index ) const` → [`ChildElement`](../../../symbols/e5.md#sym-e532ad46cdb96a5f2e1106ef63db94d9493ce904)
- [L1682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1682) `TiXmlNode* ToNode() const` → [`ToNode`](../../../symbols/af.md#sym-af9d0b661778db9bfbc73c1de2654632ad3ee66b)
- [L1685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1685) `TiXmlElement* ToElement() const` → [`ToElement`](../../../symbols/ce.md#sym-cefd6c62378f1833fbfd261b48932f2efa2bc483)
- [L1688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1688) `TiXmlText* ToText() const` → [`ToText`](../../../symbols/10.md#sym-10503d7350970175c906d8e68f405f2dcc18dbb2)
- [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1691) `TiXmlUnknown* ToUnknown() const` → [`ToUnknown`](../../../symbols/9c.md#sym-9ca55f298f445e837a56f86d8108d552e95d99fa)
- [L1696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1696) `TiXmlNode* Node() const` → [`Node`](../../../symbols/26.md#sym-260f7a8cd4f6938b3cc185a619847cb83d670219)
- [L1700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1700) `TiXmlElement* Element() const` → [`Element`](../../../symbols/49.md#sym-49fa9fd831096c82ab950bc7aa0a0a7ef8a10998)
- [L1704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1704) `TiXmlText* Text() const` → [`Text`](../../../symbols/c3.md#sym-c3328c39b0e29f78e9ff45db674248b1d245887d)
- [L1708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1708) `TiXmlUnknown* Unknown() const` → [`Unknown`](../../../symbols/bc.md#sym-bc7819b34ff87570745fbe461e36a16f80e562ce)
- [L1737–1738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1737-L1738) `TiXmlPrinter() : depth( 0 ), simpleTextPrint( false ), buffer(), indent( "<string>" ), lineBreak( "<string>" )` → [`TiXmlPrinter`](../../../symbols/11.md#sym-11771bbaf3f1e6cf690737c870b089bff8d00342)
- [L1754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1754) `void SetIndent( const char* _indent )` → [`SetIndent`](../../../symbols/b5.md#sym-b5d32a80f44ce4305579818626acbe93f86283f5)
- [L1756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1756) `const char* Indent()` → [`Indent`](../../../symbols/aa.md#sym-aacf42132cce6cf5c1608a5d27f90fcbf93ae851)
- [L1761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1761) `void SetLineBreak( const char* _lineBreak )` → [`SetLineBreak`](../../../symbols/2a.md#sym-2a86e213770e77455d0947141e3edac3dd2bdfe2)
- [L1763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1763) `const char* LineBreak()` → [`LineBreak`](../../../symbols/e8.md#sym-e8c498991e3efc462ff15c8526c74f52cd12885f)
- [L1768–1770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1768-L1770) `void SetStreamPrinting()` → [`SetStreamPrinting`](../../../symbols/6d.md#sym-6dc4a7e5e704dd039d8e5ec31058ecdb88212e0b)
- [L1772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1772) `const char* CStr()` → [`CStr`](../../../symbols/c8.md#sym-c855bb9cac705e9e3b723e75b21f4d07cd808dc4)
- [L1774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1774) `size_t Size()` → [`Size`](../../../symbols/b7.md#sym-b7152342a267362add3c0d7f69f720f7a9c76c9e)
- [L1778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1778) `const std::string& Str()` → [`Str`](../../../symbols/5d.md#sym-5dfe08d5f0fd501cb4cb5c9b5ab1306e28c9aaa5)
- [L1782–1785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1782-L1785) `void DoIndent()` → [`DoIndent`](../../../symbols/27.md#sym-271149128861f3c0f47af4474018070774fc8146)
- [L1786–1788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1786-L1788) `void DoLineBreak()` → [`DoLineBreak`](../../../symbols/b0.md#sym-b0daab57fbc800477169c60d65c1a195097dce62)


### TiXmlCursor — [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L99)

`TiXmlCursor()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L99) **call_expression** `Clear()`


### Clear — [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L100)

`void Clear()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L100) **assignment_expression** `col = -1`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L100) **assignment_expression** `row = col = -1`


### ~TiXmlVisitor — [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L128)

`virtual ~TiXmlVisitor()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### VisitEnter — [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L131)

`virtual bool VisitEnter( const TiXmlDocument& doc )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L131) **return_statement** `return true;`


### VisitExit — [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L133)

`virtual bool VisitExit( const TiXmlDocument& doc )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L133) **return_statement** `return true;`


### VisitEnter — [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L136)

`virtual bool VisitEnter( const TiXmlElement& element, const TiXmlAttribute* firstAttribute )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L136) **return_statement** `return true;`


### VisitExit — [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L138)

`virtual bool VisitExit( const TiXmlElement& element )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L138) **return_statement** `return true;`


### Visit — [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L141)

`virtual bool Visit( const TiXmlDeclaration& declaration )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L141) **return_statement** `return true;`


### Visit — [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L143)

`virtual bool Visit( const TiXmlText& text )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L143) **return_statement** `return true;`


### Visit — [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L145)

`virtual bool Visit( const TiXmlComment& comment )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L145) **return_statement** `return true;`


### Visit — [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L147)

`virtual bool Visit( const TiXmlUnknown& unknown )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L147) **return_statement** `return true;`


### TiXmlBase — [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L198)

`TiXmlBase() : userData(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### ~TiXmlBase — [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L199)

`virtual ~TiXmlBase()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### SetCondenseWhiteSpace — [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L219)

`static void SetCondenseWhiteSpace( bool condense )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L219) **assignment_expression** `condenseWhiteSpace = condense`


### IsWhiteSpaceCondensed — [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L222)

`static bool IsWhiteSpaceCondensed()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L222) **return_statement** `return condenseWhiteSpace;`


### Row — [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L242)

`int Row() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L242) **binary_expression** `location.row + 1`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L242) **return_statement** `return location.row + 1;`


### Column — [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L243)

`int Column() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L243) **binary_expression** `location.col + 1`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L243) **return_statement** `return location.col + 1;`


### SetUserData — [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L245)

`void SetUserData( void* user )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L245) **assignment_expression** `userData = user`


### GetUserData — [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L246)

`void* GetUserData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L246) **return_statement** `return userData;`


### GetUserData — [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L247)

`const void* GetUserData() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L247) **return_statement** `return userData;`


### IsWhiteSpace — [L283–286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L283-L286)

`inline static bool IsWhiteSpace( char c )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L285) **binary_expression** `c == "<string>"`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L285) **binary_expression** `isspace( (unsigned char) c ) \|\| c == "<string>"`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L285) **binary_expression** `isspace( (unsigned char) c ) \|\| c == "<string>" \|\| c == "<string>"`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L285) **call_expression** `isspace( (unsigned char) c )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L285) **cast_expression** `(unsigned char) c`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L285) **return_statement** `return ( isspace( (unsigned char) c ) \|\| c == "<string>" \|\| c == "<string>" );`


### IsWhiteSpace — [L287–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L287-L292)

`inline static bool IsWhiteSpace( int c )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L289) **binary_expression** `c < 256`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L289) **if_statement** `if ( c < 256 )`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L290) **call_expression** `IsWhiteSpace( (char) c )`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L290) **cast_expression** `(char) c`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L290) **return_statement** `return IsWhiteSpace( (char) c );`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L291) **return_statement** `return false;`


### GetChar — [L320–354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L320-L354)

`inline static const char* GetChar( const char* p, char* _value, int* length, TiXmlEncoding encoding )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L322) **call_expression** `assert( p )`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L323) **binary_expression** `encoding == TIXML_ENCODING_UTF8`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L323) **if_statement** `if ( encoding == TIXML_ENCODING_UTF8 )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L325) **assignment_expression** `*length = utf8ByteTable[ *((const unsigned char*)p) ]`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L325) **cast_expression** `(const unsigned char*)p`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L326) **binary_expression** `*length < 5`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L326) **binary_expression** `*length >= 0`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L326) **binary_expression** `*length >= 0 && *length < 5`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L326) **call_expression** `assert( *length >= 0 && *length < 5 )`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L330) **assignment_expression** `*length = 1`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L333) **binary_expression** `*length == 1`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L333) **if_statement** `if ( *length == 1 )`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L335) **binary_expression** `*p == "<string>"`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L335) **if_statement** `if ( *p == "<string>" )`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L336) **call_expression** `GetEntity( p, _value, length, encoding )`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L336) **return_statement** `return GetEntity( p, _value, length, encoding );`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L337) **assignment_expression** `*_value = *p`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L338) **binary_expression** `p+1`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L338) **return_statement** `return p+1;`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L340) **if_statement** `if ( *length )`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L344) **binary_expression** `i<*length`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L344) **binary_expression** `p[i] && i<*length`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L344) **for_statement** `for( int i=0; p[i] && i<*length; ++i )`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L344) **init_declarator** `i=0`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L344) **update_expression** `++i`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L345) **assignment_expression** `_value[i] = p[i]`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L347) **binary_expression** `p + (*length)`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L347) **return_statement** `return p + (*length);`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L352) **return_statement** `return 0;`


### ToLower — [L379–390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L379-L390)

`inline static int ToLower( int v, TiXmlEncoding encoding )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L381) **binary_expression** `encoding == TIXML_ENCODING_UTF8`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L381) **if_statement** `if ( encoding == TIXML_ENCODING_UTF8 )`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L383) **binary_expression** `v < 128`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L383) **call_expression** `tolower( v )`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L383) **if_statement** `if ( v < 128 )`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L383) **return_statement** `return tolower( v );`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L384) **return_statement** `return v;`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L388) **call_expression** `tolower( v )`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L388) **return_statement** `return tolower( v );`


### Value — [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L484)

`const char *Value() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L484) **call_expression** `value.c_str ()`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L484) **return_statement** `return value.c_str ();`


### ValueStr — [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L491)

`const std::string& ValueStr() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L491) **return_statement** `return value;`


### SetValue — [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L503)

`void SetValue(const char * _value)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L503) **assignment_expression** `value = _value`


### SetValue — [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L507)

`void SetValue( const std::string& _value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L507) **assignment_expression** `value = _value`


### Parent — [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L514)

`TiXmlNode* Parent()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L514) **return_statement** `return parent;`


### Parent — [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L515)

`const TiXmlNode* Parent() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L515) **return_statement** `return parent;`


### FirstChild — [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L517)

`const TiXmlNode* FirstChild() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L517) **return_statement** `return firstChild;`


### FirstChild — [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L518)

`TiXmlNode* FirstChild()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L518) **return_statement** `return firstChild;`


### FirstChild — [L521–525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L521-L525)

`TiXmlNode* FirstChild( const char * _value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L524) **call_expression** `(const_cast< const TiXmlNode* >(this))->FirstChild( _value )`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L524) **call_expression** `const_cast< TiXmlNode* > ((const_cast< const TiXmlNode* >(this))->FirstChild( _value ))`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L524) **call_expression** `const_cast< const TiXmlNode* >(this)`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L524) **return_statement** `return const_cast< TiXmlNode* > ((const_cast< const TiXmlNode* >(this))->FirstChild( _value ));`


### LastChild — [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L526)

`const TiXmlNode* LastChild() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L526) **return_statement** `return lastChild;`


### LastChild — [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L527)

`TiXmlNode* LastChild()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L527) **return_statement** `return lastChild;`


### LastChild — [L530–532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L530-L532)

`TiXmlNode* LastChild( const char * _value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L531) **call_expression** `(const_cast< const TiXmlNode* >(this))->LastChild( _value )`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L531) **call_expression** `const_cast< TiXmlNode* > ((const_cast< const TiXmlNode* >(this))->LastChild( _value ))`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L531) **call_expression** `const_cast< const TiXmlNode* >(this)`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L531) **return_statement** `return const_cast< TiXmlNode* > ((const_cast< const TiXmlNode* >(this))->LastChild( _value ));`


### FirstChild — [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L535)

`const TiXmlNode* FirstChild( const std::string& _value ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L535) **call_expression** `FirstChild (_value.c_str ())`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L535) **call_expression** `_value.c_str ()`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L535) **return_statement** `return FirstChild (_value.c_str ());`


### FirstChild — [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L536)

`TiXmlNode* FirstChild( const std::string& _value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L536) **call_expression** `FirstChild (_value.c_str ())`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L536) **call_expression** `_value.c_str ()`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L536) **return_statement** `return FirstChild (_value.c_str ());`


### LastChild — [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L537)

`const TiXmlNode* LastChild( const std::string& _value ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L537) **call_expression** `LastChild (_value.c_str ())`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L537) **call_expression** `_value.c_str ()`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L537) **return_statement** `return LastChild (_value.c_str ());`


### LastChild — [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L538)

`TiXmlNode* LastChild( const std::string& _value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L538) **call_expression** `LastChild (_value.c_str ())`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L538) **call_expression** `_value.c_str ()`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L538) **return_statement** `return LastChild (_value.c_str ());`


### IterateChildren — [L558–560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L558-L560)

`TiXmlNode* IterateChildren( const TiXmlNode* previous )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L559) **call_expression** `(const_cast< const TiXmlNode* >(this))->IterateChildren( previous )`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L559) **call_expression** `const_cast< TiXmlNode* >( (const_cast< const TiXmlNode* >(this))->IterateChildren( previous ) )`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L559) **call_expression** `const_cast< const TiXmlNode* >(this)`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L559) **return_statement** `return const_cast< TiXmlNode* >( (const_cast< const TiXmlNode* >(this))->IterateChildren( previous ) );`


### IterateChildren — [L564–566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L564-L566)

`TiXmlNode* IterateChildren( const char * _value, const TiXmlNode* previous )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L565) **call_expression** `(const_cast< const TiXmlNode* >(this))->IterateChildren( _value, previous )`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L565) **call_expression** `const_cast< TiXmlNode* >( (const_cast< const TiXmlNode* >(this))->IterateChildren( _value, previous ) )`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L565) **call_expression** `const_cast< const TiXmlNode* >(this)`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L565) **return_statement** `return const_cast< TiXmlNode* >( (const_cast< const TiXmlNode* >(this))->IterateChildren( _value, previous ) );`


### IterateChildren — [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L569)

`const TiXmlNode* IterateChildren( const std::string& _value, const TiXmlNode* previous ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L569) **call_expression** `IterateChildren (_value.c_str (), previous)`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L569) **call_expression** `_value.c_str ()`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L569) **return_statement** `return IterateChildren (_value.c_str (), previous);`


### IterateChildren — [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L570)

`TiXmlNode* IterateChildren( const std::string& _value, const TiXmlNode* previous )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L570) **call_expression** `IterateChildren (_value.c_str (), previous)`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L570) **call_expression** `_value.c_str ()`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L570) **return_statement** `return IterateChildren (_value.c_str (), previous);`


### PreviousSibling — [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L609)

`const TiXmlNode* PreviousSibling() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L609) **return_statement** `return prev;`


### PreviousSibling — [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L610)

`TiXmlNode* PreviousSibling()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L610) **return_statement** `return prev;`


### PreviousSibling — [L614–616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L614-L616)

`TiXmlNode* PreviousSibling( const char *_prev )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L615) **call_expression** `(const_cast< const TiXmlNode* >(this))->PreviousSibling( _prev )`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L615) **call_expression** `const_cast< TiXmlNode* >( (const_cast< const TiXmlNode* >(this))->PreviousSibling( _prev ) )`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L615) **call_expression** `const_cast< const TiXmlNode* >(this)`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L615) **return_statement** `return const_cast< TiXmlNode* >( (const_cast< const TiXmlNode* >(this))->PreviousSibling( _prev ) );`


### PreviousSibling — [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L619)

`const TiXmlNode* PreviousSibling( const std::string& _value ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L619) **call_expression** `PreviousSibling (_value.c_str ())`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L619) **call_expression** `_value.c_str ()`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L619) **return_statement** `return PreviousSibling (_value.c_str ());`


### PreviousSibling — [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L620)

`TiXmlNode* PreviousSibling( const std::string& _value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L620) **call_expression** `PreviousSibling (_value.c_str ())`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L620) **call_expression** `_value.c_str ()`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L620) **return_statement** `return PreviousSibling (_value.c_str ());`


### NextSibling — [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L621)

`const TiXmlNode* NextSibling( const std::string& _value) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L621) **call_expression** `NextSibling (_value.c_str ())`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L621) **call_expression** `_value.c_str ()`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L621) **return_statement** `return NextSibling (_value.c_str ());`


### NextSibling — [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L622)

`TiXmlNode* NextSibling( const std::string& _value)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L622) **call_expression** `NextSibling (_value.c_str ())`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L622) **call_expression** `_value.c_str ()`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L622) **return_statement** `return NextSibling (_value.c_str ());`


### NextSibling — [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L626)

`const TiXmlNode* NextSibling() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L626) **return_statement** `return next;`


### NextSibling — [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L627)

`TiXmlNode* NextSibling()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L627) **return_statement** `return next;`


### NextSibling — [L631–633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L631-L633)

`TiXmlNode* NextSibling( const char* _next )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L632) **call_expression** `(const_cast< const TiXmlNode* >(this))->NextSibling( _next )`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L632) **call_expression** `const_cast< TiXmlNode* >( (const_cast< const TiXmlNode* >(this))->NextSibling( _next ) )`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L632) **call_expression** `const_cast< const TiXmlNode* >(this)`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L632) **return_statement** `return const_cast< TiXmlNode* >( (const_cast< const TiXmlNode* >(this))->NextSibling( _next ) );`


### NextSiblingElement — [L640–642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L640-L642)

`TiXmlElement* NextSiblingElement()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L641) **call_expression** `(const_cast< const TiXmlNode* >(this))->NextSiblingElement()`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L641) **call_expression** `const_cast< TiXmlElement* >( (const_cast< const TiXmlNode* >(this))->NextSiblingElement() )`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L641) **call_expression** `const_cast< const TiXmlNode* >(this)`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L641) **return_statement** `return const_cast< TiXmlElement* >( (const_cast< const TiXmlNode* >(this))->NextSiblingElement() );`


### NextSiblingElement — [L649–651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L649-L651)

`TiXmlElement* NextSiblingElement( const char *_next )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L650) **call_expression** `(const_cast< const TiXmlNode* >(this))->NextSiblingElement( _next )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L650) **call_expression** `const_cast< TiXmlElement* >( (const_cast< const TiXmlNode* >(this))->NextSiblingElement( _next ) )`
