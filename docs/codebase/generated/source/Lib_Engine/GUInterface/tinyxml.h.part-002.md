# RanSource/Lib_Engine/GUInterface/tinyxml.h — part 2

[Back to file index](tinyxml.h.md)

- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L650) **call_expression** `const_cast< const TiXmlNode* >(this)`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L650) **return_statement** `return const_cast< TiXmlElement* >( (const_cast< const TiXmlNode* >(this))->NextSiblingElement( _next ) );`


### NextSiblingElement — [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L654)

`const TiXmlElement* NextSiblingElement( const std::string& _value) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L654) **call_expression** `NextSiblingElement (_value.c_str ())`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L654) **call_expression** `_value.c_str ()`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L654) **return_statement** `return NextSiblingElement (_value.c_str ());`


### NextSiblingElement — [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L655)

`TiXmlElement* NextSiblingElement( const std::string& _value)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L655) **call_expression** `NextSiblingElement (_value.c_str ())`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L655) **call_expression** `_value.c_str ()`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L655) **return_statement** `return NextSiblingElement (_value.c_str ());`


### FirstChildElement — [L660–662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L660-L662)

`TiXmlElement* FirstChildElement()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L661) **call_expression** `(const_cast< const TiXmlNode* >(this))->FirstChildElement()`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L661) **call_expression** `const_cast< TiXmlElement* >( (const_cast< const TiXmlNode* >(this))->FirstChildElement() )`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L661) **call_expression** `const_cast< const TiXmlNode* >(this)`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L661) **return_statement** `return const_cast< TiXmlElement* >( (const_cast< const TiXmlNode* >(this))->FirstChildElement() );`


### FirstChildElement — [L666–668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L666-L668)

`TiXmlElement* FirstChildElement( const char * _value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L667) **call_expression** `(const_cast< const TiXmlNode* >(this))->FirstChildElement( _value )`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L667) **call_expression** `const_cast< TiXmlElement* >( (const_cast< const TiXmlNode* >(this))->FirstChildElement( _value ) )`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L667) **call_expression** `const_cast< const TiXmlNode* >(this)`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L667) **return_statement** `return const_cast< TiXmlElement* >( (const_cast< const TiXmlNode* >(this))->FirstChildElement( _value ) );`


### FirstChildElement — [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L671)

`const TiXmlElement* FirstChildElement( const std::string& _value ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L671) **call_expression** `FirstChildElement (_value.c_str ())`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L671) **call_expression** `_value.c_str ()`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L671) **return_statement** `return FirstChildElement (_value.c_str ());`


### FirstChildElement — [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L672)

`TiXmlElement* FirstChildElement( const std::string& _value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L672) **call_expression** `FirstChildElement (_value.c_str ())`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L672) **call_expression** `_value.c_str ()`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L672) **return_statement** `return FirstChildElement (_value.c_str ());`


### Type — [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L679)

`int Type() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L679) **return_statement** `return type;`


### GetDocument — [L685–687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L685-L687)

`TiXmlDocument* GetDocument()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L686) **call_expression** `(const_cast< const TiXmlNode* >(this))->GetDocument()`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L686) **call_expression** `const_cast< TiXmlDocument* >( (const_cast< const TiXmlNode* >(this))->GetDocument() )`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L686) **call_expression** `const_cast< const TiXmlNode* >(this)`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L686) **return_statement** `return const_cast< TiXmlDocument* >( (const_cast< const TiXmlNode* >(this))->GetDocument() );`


### NoChildren — [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L690)

`bool NoChildren() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L690) **return_statement** `return !firstChild;`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L690) **unary_expression** `!firstChild`


### ToDocument — [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L692)

`virtual const TiXmlDocument* ToDocument() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L692) **return_statement** `return 0;`


### ToElement — [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L693)

`virtual const TiXmlElement* ToElement() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L693) **return_statement** `return 0;`


### ToComment — [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L694)

`virtual const TiXmlComment* ToComment() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L694) **return_statement** `return 0;`


### ToUnknown — [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L695)

`virtual const TiXmlUnknown* ToUnknown() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L695) **return_statement** `return 0;`


### ToText — [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L696)

`virtual const TiXmlText* ToText() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L696) **return_statement** `return 0;`


### ToDeclaration — [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L697)

`virtual const TiXmlDeclaration* ToDeclaration() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L697) **return_statement** `return 0;`


### ToDocument — [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L699)

`virtual TiXmlDocument* ToDocument()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L699) **return_statement** `return 0;`


### ToElement — [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L700)

`virtual TiXmlElement* ToElement()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L700) **return_statement** `return 0;`


### ToComment — [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L701)

`virtual TiXmlComment* ToComment()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L701) **return_statement** `return 0;`


### ToUnknown — [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L702)

`virtual TiXmlUnknown* ToUnknown()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L702) **return_statement** `return 0;`


### ToText — [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L703)

`virtual TiXmlText* ToText()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L703) **return_statement** `return 0;`


### ToDeclaration — [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L704)

`virtual TiXmlDeclaration* ToDeclaration()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L704) **return_statement** `return 0;`


### TiXmlAttribute — [L780–784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L780-L784)

`TiXmlAttribute() : TiXmlBase()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L782) **assignment_expression** `document = 0`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L783) **assignment_expression** `next = 0`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L783) **assignment_expression** `prev = next = 0`


### TiXmlAttribute — [L788–794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L788-L794)

`TiXmlAttribute( const std::string& _name, const std::string& _value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L790) **assignment_expression** `name = _name`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L791) **assignment_expression** `value = _value`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L792) **assignment_expression** `document = 0`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L793) **assignment_expression** `next = 0`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L793) **assignment_expression** `prev = next = 0`


### TiXmlAttribute — [L798–804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L798-L804)

`TiXmlAttribute( const char * _name, const char * _value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L800) **assignment_expression** `name = _name`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L801) **assignment_expression** `value = _value`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L802) **assignment_expression** `document = 0`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L803) **assignment_expression** `next = 0`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L803) **assignment_expression** `prev = next = 0`


### Name — [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L806)

`const char* Name() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L806) **call_expression** `name.c_str()`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L806) **return_statement** `return name.c_str();`


### Value — [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L807)

`const char* Value() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L807) **call_expression** `value.c_str()`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L807) **return_statement** `return value.c_str();`


### ValueStr — [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L809)

`const std::string& ValueStr() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L809) **return_statement** `return value;`


### NameTStr — [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L815)

`const TIXML_STRING& NameTStr() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L815) **return_statement** `return name;`


### SetName — [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L830)

`void SetName( const char* _name )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L830) **assignment_expression** `name = _name`


### SetValue — [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L831)

`void SetValue( const char* _value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L831) **assignment_expression** `value = _value`


### SetName — [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L838)

`void SetName( const std::string& _name )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L838) **assignment_expression** `name = _name`


### SetValue — [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L840)

`void SetValue( const std::string& _value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L840) **assignment_expression** `value = _value`


### Next — [L845–847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L845-L847)

`TiXmlAttribute* Next()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L846) **call_expression** `(const_cast< const TiXmlAttribute* >(this))->Next()`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L846) **call_expression** `const_cast< TiXmlAttribute* >( (const_cast< const TiXmlAttribute* >(this))->Next() )`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L846) **call_expression** `const_cast< const TiXmlAttribute* >(this)`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L846) **return_statement** `return const_cast< TiXmlAttribute* >( (const_cast< const TiXmlAttribute* >(this))->Next() );`


### Previous — [L851–853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L851-L853)

`TiXmlAttribute* Previous()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L852) **call_expression** `(const_cast< const TiXmlAttribute* >(this))->Previous()`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L852) **call_expression** `const_cast< TiXmlAttribute* >( (const_cast< const TiXmlAttribute* >(this))->Previous() )`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L852) **call_expression** `const_cast< const TiXmlAttribute* >(this)`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L852) **return_statement** `return const_cast< TiXmlAttribute* >( (const_cast< const TiXmlAttribute* >(this))->Previous() );`


### operator== — [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L855)

`bool operator==( const TiXmlAttribute& rhs ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L855) **binary_expression** `rhs.name == name`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L855) **return_statement** `return rhs.name == name;`


### operator< — [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L856)

`bool operator<( const TiXmlAttribute& rhs ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L856) **binary_expression** `name < rhs.name`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L856) **return_statement** `return name < rhs.name;`


### operator> — [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L857)

`bool operator>( const TiXmlAttribute& rhs ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L857) **binary_expression** `name > rhs.name`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L857) **return_statement** `return name > rhs.name;`


### Print — [L865–867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L865-L867)

`virtual void Print( FILE* cfile, int depth ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L866) **call_expression** `Print( cfile, depth, 0 )`


### SetDocument — [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L874)

`void SetDocument( TiXmlDocument* doc )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L874) **assignment_expression** `document = doc`


### First — [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L909)

`const TiXmlAttribute* First() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L909) **binary_expression** `sentinel.next == &sentinel`
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L909) **conditional_expression** `( sentinel.next == &sentinel ) ? 0 : sentinel.next`
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L909) **return_statement** `return ( sentinel.next == &sentinel ) ? 0 : sentinel.next;`


### First — [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L910)

`TiXmlAttribute* First()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L910) **binary_expression** `sentinel.next == &sentinel`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L910) **conditional_expression** `( sentinel.next == &sentinel ) ? 0 : sentinel.next`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L910) **return_statement** `return ( sentinel.next == &sentinel ) ? 0 : sentinel.next;`


### Last — [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L911)

`const TiXmlAttribute* Last() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L911) **binary_expression** `sentinel.prev == &sentinel`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L911) **conditional_expression** `( sentinel.prev == &sentinel ) ? 0 : sentinel.prev`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L911) **return_statement** `return ( sentinel.prev == &sentinel ) ? 0 : sentinel.prev;`


### Last — [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L912)

`TiXmlAttribute* Last()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L912) **binary_expression** `sentinel.prev == &sentinel`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L912) **conditional_expression** `( sentinel.prev == &sentinel ) ? 0 : sentinel.prev`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L912) **return_statement** `return ( sentinel.prev == &sentinel ) ? 0 : sentinel.prev;`


### Find — [L915–917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L915-L917)

`TiXmlAttribute* Find( const char* _name )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L916) **call_expression** `(const_cast< const TiXmlAttributeSet* >(this))->Find( _name )`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L916) **call_expression** `const_cast< TiXmlAttribute* >( (const_cast< const TiXmlAttributeSet* >(this))->Find( _name ) )`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L916) **call_expression** `const_cast< const TiXmlAttributeSet* >(this)`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L916) **return_statement** `return const_cast< TiXmlAttribute* >( (const_cast< const TiXmlAttributeSet* >(this))->Find( _name ) );`


### Find — [L920–922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L920-L922)

`TiXmlAttribute* Find( const std::string& _name )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L921) **call_expression** `(const_cast< const TiXmlAttributeSet* >(this))->Find( _name )`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L921) **call_expression** `const_cast< TiXmlAttribute* >( (const_cast< const TiXmlAttributeSet* >(this))->Find( _name ) )`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L921) **call_expression** `const_cast< const TiXmlAttributeSet* >(this)`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L921) **return_statement** `return const_cast< TiXmlAttribute* >( (const_cast< const TiXmlAttributeSet* >(this))->Find( _name ) );`


### QueryFloatAttribute — [L989–996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L989-L996)

`int QueryFloatAttribute( const char* name, float* _value ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L991) **call_expression** `QueryDoubleAttribute( name, &d )`
- [L991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L991) **init_declarator** `result = QueryDoubleAttribute( name, &d )`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L992) **binary_expression** `result == TIXML_SUCCESS`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L992) **if_statement** `if ( result == TIXML_SUCCESS )`
- [L993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L993) **assignment_expression** `*_value = (float)d`
- [L993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L993) **cast_expression** `(float)d`
- [L995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L995) **return_statement** `return result;`


### QueryValueAttribute — [L1004–1015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1004-L1015)

`int QueryValueAttribute( const std::string& name, T* outValue ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1006) **call_expression** `attributeSet.Find( name )`
- [L1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1006) **init_declarator** `* node = attributeSet.Find( name )`
- [L1007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1007) **if_statement** `if ( !node )`
- [L1007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1007) **unary_expression** `!node`
- [L1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1008) **return_statement** `return TIXML_NO_ATTRIBUTE;`
- [L1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1010) **call_expression** `node->ValueStr()`
- [L1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1010) **init_declarator** `sstream( node->ValueStr() )`
- [L1011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1011) **binary_expression** `sstream >> *outValue`
- [L1012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1012) **call_expression** `sstream.fail()`
- [L1012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1012) **if_statement** `if ( !sstream.fail() )`
- [L1012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1012) **unary_expression** `!sstream.fail()`
- [L1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1013) **return_statement** `return TIXML_SUCCESS;`
- [L1014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1014) **return_statement** `return TIXML_WRONG_TYPE;`


### RemoveAttribute — [L1050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1050)

`void RemoveAttribute( const std::string& name )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1050) **call_expression** `RemoveAttribute (name.c_str ())`
- [L1050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1050) **call_expression** `name.c_str ()`


### FirstAttribute — [L1053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1053)

`const TiXmlAttribute* FirstAttribute() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1053) **call_expression** `attributeSet.First()`
- [L1053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1053) **return_statement** `return attributeSet.First();`


### FirstAttribute — [L1054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1054)

`TiXmlAttribute* FirstAttribute()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1054) **call_expression** `attributeSet.First()`
- [L1054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1054) **return_statement** `return attributeSet.First();`


### LastAttribute — [L1055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1055)

`const TiXmlAttribute* LastAttribute() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1055) **call_expression** `attributeSet.Last()`
- [L1055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1055) **return_statement** `return attributeSet.Last();`


### LastAttribute — [L1056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1056)

`TiXmlAttribute* LastAttribute()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1056) **call_expression** `attributeSet.Last()`
- [L1056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1056) **return_statement** `return attributeSet.Last();`


### ToElement — [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1103)

`virtual const TiXmlElement* ToElement() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1103) **return_statement** `return this;`


### ToElement — [L1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1104)

`virtual TiXmlElement* ToElement()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1104) **return_statement** `return this;`


### TiXmlComment — [L1137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1137)

`TiXmlComment() : TiXmlNode( TiXmlNode::COMMENT )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### TiXmlComment — [L1139–1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1139-L1141)

`TiXmlComment( const char* _value ) : TiXmlNode( TiXmlNode::COMMENT )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1140) **call_expression** `SetValue( _value )`


### ~TiXmlComment — [L1145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1145)

`virtual ~TiXmlComment()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### ToComment — [L1158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1158)

`virtual const TiXmlComment* ToComment() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1158) **return_statement** `return this;`


### ToComment — [L1159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1159)

`virtual TiXmlComment* ToComment()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1159) **return_statement** `return this;`


### TiXmlText — [L1192–1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1192-L1196)

`TiXmlText (const char * initValue ) : TiXmlNode (TiXmlNode::TEXT)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1194) **call_expression** `SetValue( initValue )`
- [L1195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1195) **assignment_expression** `cdata = false`


### ~TiXmlText — [L1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1197)

`virtual ~TiXmlText()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### TiXmlText — [L1201–1205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1201-L1205)

`TiXmlText( const std::string& initValue ) : TiXmlNode (TiXmlNode::TEXT)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1203) **call_expression** `SetValue( initValue )`
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1204) **assignment_expression** `cdata = false`


### TiXmlText — [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1208)

`TiXmlText( const TiXmlText& copy ) : TiXmlNode( TiXmlNode::TEXT )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1208) **call_expression** `copy.CopyTo( this )`


### operator= — [L1209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1209)

`void operator=( const TiXmlText& base )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1209) **call_expression** `base.CopyTo( this )`


### CDATA — [L1216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1216)

`bool CDATA() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1216) **return_statement** `return cdata;`


### SetCDATA — [L1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1218)

`void SetCDATA( bool _cdata )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1218) **assignment_expression** `cdata = _cdata`


### ToText — [L1222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1222)

`virtual const TiXmlText* ToText() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1222) **return_statement** `return this;`


### ToText — [L1223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1223)

`virtual TiXmlText* ToText()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1223) **return_statement** `return this;`


### TiXmlDeclaration — [L1262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1262)

`TiXmlDeclaration() : TiXmlNode( TiXmlNode::DECLARATION )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### ~TiXmlDeclaration — [L1279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1279)

`virtual ~TiXmlDeclaration()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### Version — [L1282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1282)

`const char *Version() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1282) **call_expression** `version.c_str ()`
- [L1282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1282) **return_statement** `return version.c_str ();`


### Encoding — [L1284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1284)

`const char *Encoding() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1284) **call_expression** `encoding.c_str ()`
- [L1284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1284) **return_statement** `return encoding.c_str ();`


### Standalone — [L1286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1286)

`const char *Standalone() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1286) **call_expression** `standalone.c_str ()`
- [L1286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1286) **return_statement** `return standalone.c_str ();`


### Print — [L1292–1294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1292-L1294)

`virtual void Print( FILE* cfile, int depth ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1293) **call_expression** `Print( cfile, depth, 0 )`


### ToDeclaration — [L1300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1300)

`virtual const TiXmlDeclaration* ToDeclaration() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1300) **return_statement** `return this;`


### ToDeclaration — [L1301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1301)

`virtual TiXmlDeclaration* ToDeclaration()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1301) **return_statement** `return this;`


### TiXmlUnknown — [L1332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1332)

`TiXmlUnknown() : TiXmlNode( TiXmlNode::UNKNOWN )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### ~TiXmlUnknown — [L1333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1333)

`virtual ~TiXmlUnknown()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### TiXmlUnknown — [L1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1335)

`TiXmlUnknown( const TiXmlUnknown& copy ) : TiXmlNode( TiXmlNode::UNKNOWN )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1335) **call_expression** `copy.CopyTo( this )`


### operator= — [L1336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1336)

`void operator=( const TiXmlUnknown& copy )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1336) **call_expression** `copy.CopyTo( this )`


### ToUnknown — [L1346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1346)

`virtual const TiXmlUnknown* ToUnknown() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1346) **return_statement** `return this;`


### ToUnknown — [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1347)

`virtual TiXmlUnknown* ToUnknown()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1347) **return_statement** `return this;`


### ~TiXmlDocument — [L1385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1385)

`virtual ~TiXmlDocument()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### LoadFile — [L1412–1417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1412-L1417)

`bool LoadFile( const std::string& filename, TiXmlEncoding encoding = TIXML_DEFAULT_ENCODING ) ///< STL std::string version.`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1416) **call_expression** `LoadFile( filename.c_str(), encoding )`
- [L1416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1416) **call_expression** `filename.c_str()`
- [L1416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1416) **return_statement** `return LoadFile( filename.c_str(), encoding );`


### SaveFile — [L1418–1423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1418-L1423)

`bool SaveFile( const std::string& filename ) const ///< STL std::string version.`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1422) **call_expression** `SaveFile( filename.c_str() )`
- [L1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1422) **call_expression** `filename.c_str()`
- [L1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1422) **return_statement** `return SaveFile( filename.c_str() );`


### RootElement — [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1436)

`const TiXmlElement* RootElement() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1436) **call_expression** `FirstChildElement()`
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1436) **return_statement** `return FirstChildElement();`


### RootElement — [L1437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1437)

`TiXmlElement* RootElement()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1437) **call_expression** `FirstChildElement()`
- [L1437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1437) **return_statement** `return FirstChildElement();`


### Error — [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1444)

`bool Error() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1444) **return_statement** `return error;`


### ErrorDesc — [L1447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1447)

`const char * ErrorDesc() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1447) **call_expression** `errorDesc.c_str ()`
- [L1447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1447) **return_statement** `return errorDesc.c_str ();`


### ErrorId — [L1452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1452)

`int ErrorId() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1452) **return_statement** `return errorId;`


### ErrorRow — [L1461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1461)

`int ErrorRow() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1461) **binary_expression** `errorLocation.row+1`
- [L1461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1461) **return_statement** `return errorLocation.row+1;`


### ErrorCol — [L1462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1462)

`int ErrorCol() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1462) **binary_expression** `errorLocation.col+1`
- [L1462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1462) **return_statement** `return errorLocation.col+1;`


### SetTabSize — [L1488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1488)

`void SetTabSize( int _tabsize )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1488) **assignment_expression** `tabsize = _tabsize`


### TabSize — [L1490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1490)

`int TabSize() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1490) **return_statement** `return tabsize;`


### ClearError — [L1495–1500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1495-L1500)

`void ClearError()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1495) **assignment_expression** `error = false`
- [L1496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1496) **assignment_expression** `errorId = 0`
- [L1497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1497) **assignment_expression** `errorDesc = "<string>"`
- [L1498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1498) **assignment_expression** `errorLocation.col = 0`
- [L1498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1498) **assignment_expression** `errorLocation.row = errorLocation.col = 0`


### Print — [L1503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1503)

`void Print() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1503) **call_expression** `Print( stdout, 0 )`


### ToDocument — [L1518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1518)

`virtual const TiXmlDocument* ToDocument() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1518) **return_statement** `return this;`


### ToDocument — [L1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1519)

`virtual TiXmlDocument* ToDocument()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1519) **return_statement** `return this;`


### GetFileData — [L1525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1525)

`std::string& GetFileData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1525) **return_statement** `return m_data;`


### SetXMLCrypt — [L1549–1551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1549-L1551)

`void SetXMLCrypt( bool bUseCrypt )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1550) **assignment_expression** `bUseXmlCrypt = bUseCrypt`


### TiXmlHandle — [L1639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1639)

`TiXmlHandle( TiXmlNode* _node )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1639) **assignment_expression** `this->node = _node`


### TiXmlHandle — [L1641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1641)

`TiXmlHandle( const TiXmlHandle& ref )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1641) **assignment_expression** `this->node = ref.node`


### operator= — [L1642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1642)

`TiXmlHandle operator=( const TiXmlHandle& ref )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1642) **assignment_expression** `this->node = ref.node`
- [L1642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1642) **return_statement** `return *this;`


### FirstChild — [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1673)

`TiXmlHandle FirstChild( const std::string& _value ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1673) **call_expression** `FirstChild( _value.c_str() )`
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1673) **call_expression** `_value.c_str()`
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1673) **return_statement** `return FirstChild( _value.c_str() );`


### FirstChildElement — [L1674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1674)

`TiXmlHandle FirstChildElement( const std::string& _value ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1674) **call_expression** `FirstChildElement( _value.c_str() )`
- [L1674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1674) **call_expression** `_value.c_str()`
- [L1674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1674) **return_statement** `return FirstChildElement( _value.c_str() );`


### Child — [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1676)

`TiXmlHandle Child( const std::string& _value, int index ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1676) **call_expression** `Child( _value.c_str(), index )`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1676) **call_expression** `_value.c_str()`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1676) **return_statement** `return Child( _value.c_str(), index );`


### ChildElement — [L1677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1677)

`TiXmlHandle ChildElement( const std::string& _value, int index ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1677) **call_expression** `ChildElement( _value.c_str(), index )`
- [L1677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1677) **call_expression** `_value.c_str()`
- [L1677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1677) **return_statement** `return ChildElement( _value.c_str(), index );`


### ToNode — [L1682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1682)

`TiXmlNode* ToNode() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1682) **return_statement** `return node;`


### ToElement — [L1685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1685)

`TiXmlElement* ToElement() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1685) **binary_expression** `node && node->ToElement()`
- [L1685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1685) **call_expression** `node->ToElement()`
- [L1685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1685) **conditional_expression** `( node && node->ToElement() ) ? node->ToElement() : 0`
- [L1685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1685) **return_statement** `return ( ( node && node->ToElement() ) ? node->ToElement() : 0 );`


### ToText — [L1688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1688)

`TiXmlText* ToText() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1688) **binary_expression** `node && node->ToText()`
- [L1688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1688) **call_expression** `node->ToText()`
- [L1688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1688) **conditional_expression** `( node && node->ToText() ) ? node->ToText() : 0`
- [L1688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1688) **return_statement** `return ( ( node && node->ToText() ) ? node->ToText() : 0 );`


### ToUnknown — [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1691)

`TiXmlUnknown* ToUnknown() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1691) **binary_expression** `node && node->ToUnknown()`
- [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1691) **call_expression** `node->ToUnknown()`
- [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1691) **conditional_expression** `( node && node->ToUnknown() ) ? node->ToUnknown() : 0`
- [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1691) **return_statement** `return ( ( node && node->ToUnknown() ) ? node->ToUnknown() : 0 );`


### Node — [L1696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1696)

`TiXmlNode* Node() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1696) **call_expression** `ToNode()`
- [L1696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1696) **return_statement** `return ToNode();`


### Element — [L1700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1700)

`TiXmlElement* Element() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1700) **call_expression** `ToElement()`
- [L1700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1700) **return_statement** `return ToElement();`


### Text — [L1704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1704)

`TiXmlText* Text() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1704) **call_expression** `ToText()`
- [L1704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1704) **return_statement** `return ToText();`


### Unknown — [L1708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1708)

`TiXmlUnknown* Unknown() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1708) **call_expression** `ToUnknown()`
- [L1708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1708) **return_statement** `return ToUnknown();`


### TiXmlPrinter — [L1737–1738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1737-L1738)

`TiXmlPrinter() : depth( 0 ), simpleTextPrint( false ), buffer(), indent( "<string>" ), lineBreak( "<string>" )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### SetIndent — [L1754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1754)

`void SetIndent( const char* _indent )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1754) **assignment_expression** `indent = _indent ? _indent : "<string>"`
- [L1754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1754) **conditional_expression** `_indent ? _indent : "<string>"`


### Indent — [L1756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1756)

`const char* Indent()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1756) **call_expression** `indent.c_str()`
- [L1756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1756) **return_statement** `return indent.c_str();`


### SetLineBreak — [L1761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1761)

`void SetLineBreak( const char* _lineBreak )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1761) **assignment_expression** `lineBreak = _lineBreak ? _lineBreak : "<string>"`
- [L1761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1761) **conditional_expression** `_lineBreak ? _lineBreak : "<string>"`


### LineBreak — [L1763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1763)

`const char* LineBreak()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1763) **call_expression** `lineBreak.c_str()`
- [L1763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1763) **return_statement** `return lineBreak.c_str();`


### SetStreamPrinting — [L1768–1770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1768-L1770)

`void SetStreamPrinting()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1768) **assignment_expression** `indent = "<string>"`
- [L1769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1769) **assignment_expression** `lineBreak = "<string>"`


### CStr — [L1772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1772)

`const char* CStr()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1772) **call_expression** `buffer.c_str()`
- [L1772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1772) **return_statement** `return buffer.c_str();`


### Size — [L1774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1774)

`size_t Size()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1774) **call_expression** `buffer.size()`
- [L1774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1774) **return_statement** `return buffer.size();`


### Str — [L1778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1778)

`const std::string& Str()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1778) **return_statement** `return buffer;`


### DoIndent — [L1782–1785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1782-L1785)

`void DoIndent()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1783) **binary_expression** `i<depth`
- [L1783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1783) **for_statement** `for( int i=0; i<depth; ++i )`
- [L1783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1783) **init_declarator** `i=0`
- [L1783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1783) **update_expression** `++i`
- [L1784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1784) **assignment_expression** `buffer += indent`


### DoLineBreak — [L1786–1788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1786-L1788)

`void DoLineBreak()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1787) **assignment_expression** `buffer += lineBreak`


## Global, member initializer and inline expression evidence
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L42) **binary_expression** `defined( _DEBUG ) && !defined( DEBUG )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L42) **unary_expression** `!defined( DEBUG )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L64) **binary_expression** `_MSC_VER >= 1400`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L64) **binary_expression** `defined(_MSC_VER) && (_MSC_VER >= 1400 )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L68) **binary_expression** `_MSC_VER >= 1200`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L68) **binary_expression** `defined(_MSC_VER) && (_MSC_VER >= 1200 )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L73) **binary_expression** `__GNUC__ >= 3`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L73) **binary_expression** `defined(__GNUC__) && (__GNUC__ >= 3 )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L90) **init_declarator** `TIXML_MAJOR_VERSION = 2`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L91) **init_declarator** `TIXML_MINOR_VERSION = 5`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L92) **init_declarator** `TIXML_PATCH_VERSION = 2`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L167) **init_declarator** `TIXML_DEFAULT_ENCODING = TIXML_ENCODING_UNKNOWN`


## Call-name cross-reference candidates
- [`Child`](../../../symbols/68.md#sym-6842c74c4d5122bd28c5c4fc9d30c451e8a95d41): [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1676)
- [`ChildElement`](../../../symbols/e5.md#sym-e532ad46cdb96a5f2e1106ef63db94d9493ce904): [L1677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1677)
- [`Clear`](../../../symbols/71.md#sym-719ea396ad92e01b4757ec2b93bb1e5f270f771d): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L99)
- [`CopyTo`](../../../symbols/b2.md#sym-b2ea61909e81ead8319961c0fe5c2347b36c341f): [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1208), [L1209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1209), [L1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1335), [L1336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1336)
- [`Find`](../../../symbols/df.md#sym-df251b06eefdaa932e97b54fbe9a74d3e606fa61): [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L916), [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L921), [L1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1006)
- [`First`](../../../symbols/91.md#sym-916a78d701ded328cd66da58a97ef8cd28a99e84): [L1053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1053), [L1054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1054)
- [`FirstChild`](../../../symbols/1d.md#sym-1dc1dc180f0ad2cbf9f37eb8610a9dcb6bf83313): [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L524), [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L535), [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L536), [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1673)
- [`FirstChildElement`](../../../symbols/4c.md#sym-4c914fec1c1bc551ccdaa8edccca3d30a945a4cb): [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L661), [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L667), [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L671), [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L672), [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1436), [L1437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1437), [L1674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1674)
- [`GetDocument`](../../../symbols/06.md#sym-06dbdbffd00fbf9e4a21d8a8c4f5261614b2313d): [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L686)
- [`GetEntity`](../../../symbols/0c.md#sym-0c190663437279d28df67d66d1a6a7921817b009): [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L336)
- [`IsWhiteSpace`](../../../symbols/0b.md#sym-0b5c645c1cdb862cb42f77629b8b06eccc1a6ffe): [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L290)
- [`IterateChildren`](../../../symbols/ff.md#sym-ff9c203fdb1ef76a979c4a0896d62745c596a165): [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L559), [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L565), [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L569), [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L570)
- [`Last`](../../../symbols/d1.md#sym-d1c69a859a9638b242f2dabf8acf1c0b1450ce6b): [L1055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1055), [L1056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1056)
- [`LastChild`](../../../symbols/4b.md#sym-4bfc32c7c0c032715151ab5f6bdd9f28dd4f8a0f): [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L531), [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L537), [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L538)
- [`LoadFile`](../../../symbols/59.md#sym-59ee7110b16f2ee9279e975045a71b3b2753da6e): [L1416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1416)
- [`Next`](../../../symbols/bc.md#sym-bc981983e7f547dc62e19a1e383acfe00782a6d5): [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L846)
- [`NextSibling`](../../../symbols/9d.md#sym-9d211e79ba8dc1d842d54c9cd9c4a38eb92d5c6a): [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L621), [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L622), [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L632)
- [`NextSiblingElement`](../../../symbols/1e.md#sym-1ee0c274b885362986613566b780ee44a25aa0e0): [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L641), [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L650), [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L654), [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L655)
- [`Previous`](../../../symbols/50.md#sym-50f94286ba30706a19070d3ec0a0c8d34d6cf6eb): [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L852)
- [`PreviousSibling`](../../../symbols/85.md#sym-85cad316d122f8fac72ddb454b1cb046a871d983): [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L615), [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L619), [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L620)
- [`Print`](../../../symbols/5b.md#sym-5b221e9c2a451799d8f37e2b9874409d5e03ab05): [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L866), [L1293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1293), [L1503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1503)
- [`QueryDoubleAttribute`](../../../symbols/a2.md#sym-a2c01befbc7261212fbe2a7f3a92bae9a2dcdca6): [L991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L991)
- [`RemoveAttribute`](../../../symbols/3b.md#sym-3bb0e81cbc16c30f8704c5ff1850e8127eb963a7): [L1050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1050)
- [`SaveFile`](../../../symbols/0e.md#sym-0e0d43cdc131307f5e55c025312a19deda084b31): [L1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1422)
- [`SetValue`](../../../symbols/fc.md#sym-fc71e83ff796b32382ffabce6100248f19fc7e79): [L1140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1140), [L1194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1194), [L1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1203)
- [`ToElement`](../../../symbols/ce.md#sym-cefd6c62378f1833fbfd261b48932f2efa2bc483): [L1685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1685), [L1700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1700)
- [`ToNode`](../../../symbols/af.md#sym-af9d0b661778db9bfbc73c1de2654632ad3ee66b): [L1696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1696)
- [`ToText`](../../../symbols/10.md#sym-10503d7350970175c906d8e68f405f2dcc18dbb2): [L1688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1688), [L1704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1704)
- [`ToUnknown`](../../../symbols/9c.md#sym-9ca55f298f445e837a56f86d8108d552e95d99fa): [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1691), [L1708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1708)
- [`ValueStr`](../../../symbols/da.md#sym-da7bc997ec27122ae21b5142b35c67bcecb1774a): [L1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1010)
- [`assert`](../../../symbols/64.md#sym-64b5daad5073849378993ba34e058d7008293097): [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L322), [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L326)
- [`c_str`](../../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L484), [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L535), [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L536), [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L537), [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L538), [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L569), [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L570), [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L619), [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L620), [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L621), [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L622), [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L654), [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L655), [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L671), [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L672), [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L806), [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L807), [L1050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1050), [L1282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1282), [L1284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1284), [L1286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1286), [L1416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1416), [L1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1422), [L1447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1447), [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1673), [L1674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1674), [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1676), [L1677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1677), [L1756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1756), [L1763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1763), [L1772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1772)
- [`const_cast`](../../../symbols/c9.md#sym-c992a27fcc00c9d6c47c7afbc1911afa2690b9f1): [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L524), [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L531), [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L559), [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L565), [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L615), [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L632), [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L641), [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L650), [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L661), [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L667), [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L686), [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L846), [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L852), [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L916), [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L921)
- [`fail`](../../../symbols/a6.md#sym-a602e216eb44a3ac5e096036eeaaef6bb9159677): [L1012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1012)
- [`isspace`](../../../symbols/dc.md#sym-dcb83ac7d6a6b5f11ee201d1f2de0695c01d47a8): [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L285)
- [`size`](../../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L1774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1774)
- [`tolower`](../../../symbols/f6.md#sym-f6bbc53e34ffd4310894969a0936aa6bdac2d994): [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L383), [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L388)


## Lexical fallback (review macro or parser coverage)
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L210) `virtual void Print( FILE* cfile, int depth ) const = 0;`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L211) `virtual void PrintData ( TIXML_STRING& data, int depth ) = 0;`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L253) `virtual const char* Parse( const char* p,`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L254) `TiXmlParsingData* data,`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L255) `TiXmlEncoding encoding ) = 0;`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L259) `TIXML_NO_ERROR = 0,`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L282) `static const char* SkipWhiteSpace( const char*, TiXmlEncoding encoding );`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L295) `static bool StreamWhiteSpace( std::istream * in, TIXML_STRING * tag );`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L296) `static bool StreamTo( std::istream * in, int character, TIXML_STRING * tag );`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L303) `static const char* ReadName( const char* p, TIXML_STRING* name, TiXmlEncoding encoding );`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L308) `static const char* ReadText( const char* in,`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L309) `TIXML_STRING* text,`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L311) `const char* endTag,`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L316) `static const char* GetEntity( const char* in, char* value, int* length, TiXmlEncoding encoding );`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L320) `inline static const char* GetChar( const char* p, char* _value, int* length, TiXmlEncoding encoding )`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L328) `else`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L349) `else`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L358) `static void PutString( const TIXML_STRING& str, TIXML_STRING* out );`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L363) `static bool StringEqual( const char* p,`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L364) `const char* endTag,`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L368) `static const char* errorString[ TIXML_ERROR_STRING_COUNT ];`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L373) `void* userData;`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L386) `else`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L391) `static void ConvertUTF32ToUTF8( unsigned long input, char* output, int* length );`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L399) `const char* str;`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L405) `NUM_ENTITY = 5,`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L406) `MAX_ENTITY_LENGTH = 6`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L431) `friend std::istream& operator >> (std::istream& in, TiXmlNode& base);`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L449) `friend std::ostream& operator<< (std::ostream& out, const TiXmlNode& base);`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L452) `friend std::string& operator<< (std::string& out, const TiXmlNode& base );`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L519) `const TiXmlNode* FirstChild( const char * value ) const;`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L521) `TiXmlNode* FirstChild( const char * _value ) {`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L529) `const TiXmlNode* LastChild( const char * value ) const;`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L530) `TiXmlNode* LastChild( const char * _value ) {`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L557) `const TiXmlNode* IterateChildren( const TiXmlNode* previous ) const;`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L558) `TiXmlNode* IterateChildren( const TiXmlNode* previous ) {`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L563) `const TiXmlNode* IterateChildren( const char * value, const TiXmlNode* previous ) const;`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L564) `TiXmlNode* IterateChildren( const char * _value, const TiXmlNode* previous ) {`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L576) `TiXmlNode* InsertEndChild( const TiXmlNode& addThis );`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L588) `TiXmlNode* LinkEndChild( TiXmlNode* addThis );`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L593) `TiXmlNode* InsertBeforeChild( TiXmlNode* beforeThis, const TiXmlNode& addThis );`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L598) `TiXmlNode* InsertAfterChild( TiXmlNode* afterThis, const TiXmlNode& addThis );`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L603) `TiXmlNode* ReplaceChild( TiXmlNode* replaceThis, const TiXmlNode& withThis );`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L606) `bool RemoveChild( TiXmlNode* removeThis );`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L613) `const TiXmlNode* PreviousSibling( const char * ) const;`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L614) `TiXmlNode* PreviousSibling( const char *_prev ) {`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L630) `const TiXmlNode* NextSibling( const char * ) const;`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L631) `TiXmlNode* NextSibling( const char* _next ) {`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L639) `const TiXmlElement* NextSiblingElement() const;`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L640) `TiXmlElement* NextSiblingElement() {`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L648) `const TiXmlElement* NextSiblingElement( const char * ) const;`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L649) `TiXmlElement* NextSiblingElement( const char *_next ) {`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L659) `const TiXmlElement* FirstChildElement() const;`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L660) `TiXmlElement* FirstChildElement() {`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L665) `const TiXmlElement* FirstChildElement( const char * _value ) const;`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L666) `TiXmlElement* FirstChildElement( const char * _value ) {`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L684) `const TiXmlDocument* GetDocument() const;`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L685) `TiXmlDocument* GetDocument() {`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L709) `virtual TiXmlNode* Clone() const = 0;`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L733) `virtual bool Accept( TiXmlVisitor* visitor ) const = 0;`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L740) `void CopyTo( TiXmlNode* target ) const;`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L744) `virtual void StreamIn( std::istream* in, TIXML_STRING* tag ) = 0;`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L748) `TiXmlNode* Identify( const char* start, TiXmlEncoding encoding );`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L750) `TiXmlNode* parent;`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L753) `TiXmlNode* firstChild;`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L754) `TiXmlNode* lastChild;`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L758) `TiXmlNode* prev;`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L759) `TiXmlNode* next;`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L798) `TiXmlAttribute( const char * _name, const char * _value )`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L826) `int QueryIntValue( int* _value ) const;`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L828) `int QueryDoubleValue( double* _value ) const;`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L844) `const TiXmlAttribute* Next() const;`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L845) `TiXmlAttribute* Next() {`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L850) `const TiXmlAttribute* Previous() const;`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L851) `TiXmlAttribute* Previous() {`
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L862) `virtual const char* Parse( const char* p, TiXmlParsingData* data, TiXmlEncoding encoding );`
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L865) `virtual void Print( FILE* cfile, int depth ) const {`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L868) `void Print( FILE* cfile, int depth, TIXML_STRING* str ) const;`
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L880) `TiXmlDocument* document;`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L883) `TiXmlAttribute* prev;`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L884) `TiXmlAttribute* next;`
- [L906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L906) `void Add( TiXmlAttribute* attribute );`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L907) `void Remove( TiXmlAttribute* attribute );`
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L914) `const TiXmlAttribute* Find( const char* _name ) const;`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L915) `TiXmlAttribute* Find( const char* _name ) {`
- [L919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L919) `const TiXmlAttribute* Find( const std::string& _name ) const;`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L920) `TiXmlAttribute* Find( const std::string& _name ) {`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L944) `TiXmlElement (const char * in_value);`
- [L960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L960) `const char* Attribute( const char* name ) const;`
- [L968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L968) `const char* Attribute( const char* name, int* i ) const;`
- [L976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L976) `const char* Attribute( const char* name, double* d ) const;`
- [L985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L985) `int QueryIntAttribute( const char* name, int* _value ) const;`
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L987) `int QueryDoubleAttribute( const char* name, double* _value ) const;`
- [L989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L989) `int QueryFloatAttribute( const char* name, float* _value ) const {`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1004) `template< typename T > int QueryValueAttribute( const std::string& name, T* outValue ) const`
- [L1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1021) `void SetAttribute( const char* name, const char * _value );`
- [L1024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1024) `const std::string* Attribute( const std::string& name ) const;`
- [L1025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1025) `const std::string* Attribute( const std::string& name, int* i ) const;`
- [L1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1026) `const std::string* Attribute( const std::string& name, double* d ) const;`
- [L1027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1027) `int QueryIntAttribute( const std::string& name, int* _value ) const;`
- [L1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1028) `int QueryDoubleAttribute( const std::string& name, double* _value ) const;`
- [L1039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1039) `void SetAttribute( const char * name, int value );`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1044) `void SetDoubleAttribute( const char * name, double value );`
- [L1048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1048) `void RemoveAttribute( const char * name );`
- [L1090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1090) `const char* GetText() const;`
- [L1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1093) `virtual TiXmlNode* Clone() const;`
- [L1095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1095) `virtual void Print( FILE* cfile, int depth ) const;`
- [L1101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1101) `virtual const char* Parse( const char* p, TiXmlParsingData* data, TiXmlEncoding encoding );`
- [L1108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1108) `virtual bool Accept( TiXmlVisitor* visitor ) const;`
- [L1112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1112) `void CopyTo( TiXmlElement* target ) const;`
- [L1117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1117) `virtual void StreamIn( std::istream * in, TIXML_STRING * tag );`
- [L1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1123) `const char* ReadValue( const char* in, TiXmlParsingData* prevData, TiXmlEncoding encoding );`
- [L1139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1139) `TiXmlComment( const char* _value ) : TiXmlNode( TiXmlNode::COMMENT ) {`
- [L1148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1148) `virtual TiXmlNode* Clone() const;`
- [L1150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1150) `virtual void Print( FILE* cfile, int depth ) const;`
- [L1156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1156) `virtual const char* Parse( const char* p, TiXmlParsingData* data, TiXmlEncoding encoding );`
- [L1163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1163) `virtual bool Accept( TiXmlVisitor* visitor ) const;`
- [L1166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1166) `void CopyTo( TiXmlComment* target ) const;`
- [L1170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1170) `virtual void StreamIn( std::istream * in, TIXML_STRING * tag );`
- [L1192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1192) `TiXmlText (const char * initValue ) : TiXmlNode (TiXmlNode::TEXT)`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1212) `virtual void Print( FILE* cfile, int depth ) const;`
- [L1220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1220) `virtual const char* Parse( const char* p, TiXmlParsingData* data, TiXmlEncoding encoding );`
- [L1227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1227) `virtual bool Accept( TiXmlVisitor* content ) const;`
- [L1231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1231) `virtual TiXmlNode* Clone() const;`
- [L1232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1232) `void CopyTo( TiXmlText* target ) const;`
- [L1237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1237) `virtual void StreamIn( std::istream * in, TIXML_STRING * tag );`
- [L1272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1272) `TiXmlDeclaration( const char* _version,`
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1273) `const char* _encoding,`
- [L1274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1274) `const char* _standalone );`
- [L1289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1289) `virtual TiXmlNode* Clone() const;`
- [L1291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1291) `virtual void Print( FILE* cfile, int depth, TIXML_STRING* str ) const;`
- [L1292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1292) `virtual void Print( FILE* cfile, int depth ) const {`
- [L1298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1298) `virtual const char* Parse( const char* p, TiXmlParsingData* data, TiXmlEncoding encoding );`
- [L1305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1305) `virtual bool Accept( TiXmlVisitor* visitor ) const;`
- [L1308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1308) `void CopyTo( TiXmlDeclaration* target ) const;`
- [L1311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1311) `virtual void StreamIn( std::istream * in, TIXML_STRING * tag );`
- [L1339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1339) `virtual TiXmlNode* Clone() const;`
- [L1341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1341) `virtual void Print( FILE* cfile, int depth ) const;`
- [L1344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1344) `virtual const char* Parse( const char* p, TiXmlParsingData* data, TiXmlEncoding encoding );`
- [L1351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1351) `virtual bool Accept( TiXmlVisitor* content ) const;`
- [L1354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1354) `void CopyTo( TiXmlUnknown* target ) const;`
- [L1357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1357) `virtual void StreamIn( std::istream * in, TIXML_STRING * tag );`
- [L1375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1375) `TiXmlDocument( const char * documentName );`
- [L1391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1391) `bool LoadFile( TiXmlEncoding encoding = TIXML_DEFAULT_ENCODING );`
- [L1395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1395) `bool LoadFile( const char * filename, TiXmlEncoding encoding = TIXML_DEFAULT_ENCODING );`
- [L1397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1397) `bool SaveFile( const char * filename ) const;`
- [L1403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1403) `bool LoadFile( FILE*, TiXmlEncoding encoding = TIXML_DEFAULT_ENCODING );`
- [L1405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1405) `bool SaveFile( FILE* ) const;`
- [L1407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1407) `bool LoadString ( const char* szXmlData, TiXmlEncoding encoding = TIXML_DEFAULT_ENCODING );`
- [L1412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1412) `bool LoadFile( const std::string& filename, TiXmlEncoding encoding = TIXML_DEFAULT_ENCODING )`
- [L1430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1430) `virtual const char* Parse( const char* p, TiXmlParsingData* data = 0, TiXmlEncoding encoding = TIXML_DEFAULT_ENCODING );`
- [L1512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1512) `virtual void Print( FILE* cfile, int depth = 0 ) const;`
- [L1513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1513) `virtual void PrintData ( TIXML_STRING& data, int depth = 0 );`
- [L1516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1516) `void SetError( int err, const char* errorLocation, TiXmlParsingData* prevData, TiXmlEncoding encoding );`
- [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1523) `virtual bool Accept( TiXmlVisitor* content ) const;`
- [L1529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1529) `virtual TiXmlNode* Clone() const;`
- [L1531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1531) `virtual void StreamIn( std::istream * in, TIXML_STRING * tag );`
- [L1535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1535) `void CopyTo( TiXmlDocument* target ) const;`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1647) `TiXmlHandle FirstChild( const char * value ) const;`
- [L1651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1651) `TiXmlHandle FirstChildElement( const char * value ) const;`
- [L1656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1656) `TiXmlHandle Child( const char* value, int index ) const;`
- [L1665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1665) `TiXmlHandle ChildElement( const char* value, int index ) const;`
- [L1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1711) `TiXmlNode* node;`
- [L1743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h#L1743) `virtual bool VisitEnter( const TiXmlElement& element, const TiXmlAttribute* firstAttribute );`
