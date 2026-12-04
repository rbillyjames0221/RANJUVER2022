# RanSource/Lib_Engine/GUInterface/tinyxml.cpp — part 1

[Back to file index](tinyxml.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L3) `ctype.h` — external/unresolved
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L6) `sstream` — external/unresolved
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L7) `iostream` — external/unresolved
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L9) `tinyxml.h` — relative-exact: [RanSource/Lib_Engine/GUInterface/tinyxml.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L11) `XMLEncrypt.h` — basename-candidate: [RanSource/Lib_Engine/Common/XMLEncrypt.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/XMLEncrypt.h)


## Types, fields, declarations, enumerators and macros
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L13) **declaration** `bool TiXmlBase::condenseWhiteSpace = true;`


## Conditional compilation and directives
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L5) `#ifdef TIXML_USE_STL`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L8) `#endif`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L67) `#if defined(TIXML_SNPRINTF)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L69) `#else`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L71) `#endif`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L372) `#ifdef TIXML_USE_STL`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L375) `#else`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L377) `#endif`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L466) `#ifdef TIXML_USE_STL`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L473) `#endif`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L518) `#ifdef TIXML_USE_STL`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L526) `#endif`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L545) `#ifdef TIXML_USE_STL`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L560) `#endif`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L579) `#ifdef TIXML_USE_STL`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L594) `#endif`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L606) `#ifdef TIXML_USE_STL`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L614) `#endif`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L626) `#ifdef TIXML_USE_STL`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L634) `#endif`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L640) `#if defined(TIXML_SNPRINTF)`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L642) `#else`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L644) `#endif`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L649) `#ifdef TIXML_USE_STL`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L656) `#endif`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L662) `#if defined(TIXML_SNPRINTF)`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L664) `#else`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L666) `#endif`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L673) `#ifdef TIXML_USE_STL`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L676) `#else`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L679) `#endif`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L701) `#ifdef TIXML_USE_STL`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L722) `#endif`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L910) `#ifdef TIXML_USE_STL`
- [L919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L919) `#endif`
- [L1401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1401) `#if defined(TIXML_SNPRINTF)`
- [L1403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1403) `#else`
- [L1405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1405) `#endif`
- [L1412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1412) `#if defined(TIXML_SNPRINTF)`
- [L1414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1414) `#else`
- [L1416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1416) `#endif`
- [L1569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1569) `#ifdef TIXML_USE_STL`
- [L1579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1579) `#endif`
- [L1718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1718) `#ifdef TIXML_USE_STL`
- [L1720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1720) `#else`
- [L1722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1722) `#endif`
- [L1750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1750) `#ifdef TIXML_USE_STL`
- [L1772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1772) `#endif`
- [L1797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1797) `#ifdef TIXML_USE_STL`
- [L1807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1807) `#endif`
- [L1810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1810) `#ifdef TIXML_USE_STL`
- [L1831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1831) `#endif`


## Function list
- [L15–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L15-L86) `void TiXmlBase::PutString( const TIXML_STRING& str, TIXML_STRING* outString )` → [`PutString`](../../../symbols/72.md#sym-72440435914f38ca6e471f35fc3921af9e841ebe)
- [L89–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L89-L97) `TiXmlNode::TiXmlNode( NodeType _type ) : TiXmlBase()` → [`TiXmlNode`](../../../symbols/cf.md#sym-cfc95b9283b97653bc1bcc379db8a16c1ddafefc)
- [L100–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L100-L111) `TiXmlNode::~TiXmlNode()` → [`~TiXmlNode`](../../../symbols/57.md#sym-572199e61f472bb070b0879c35bd784ae3d2b12b)
- [L114–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L114-L118) `void TiXmlNode::CopyTo( TiXmlNode* target ) const` → [`CopyTo`](../../../symbols/b2.md#sym-b2ea61909e81ead8319961c0fe5c2347b36c341f)
- [L121–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L121-L135) `void TiXmlNode::Clear()` → [`Clear`](../../../symbols/71.md#sym-719ea396ad92e01b4757ec2b93bb1e5f270f771d)
- [L138–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L138-L162) `TiXmlNode* TiXmlNode::LinkEndChild( TiXmlNode* node )` → [`LinkEndChild`](../../../symbols/62.md#sym-6265bd780e0e73f70cd62692ca8ac3256a086893)
- [L165–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L165-L177) `TiXmlNode* TiXmlNode::InsertEndChild( const TiXmlNode& addThis )` → [`InsertEndChild`](../../../symbols/5f.md#sym-5f6f8cd9174b352707cd8c58ab11615828ad316d)
- [L180–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L180-L209) `TiXmlNode* TiXmlNode::InsertBeforeChild( TiXmlNode* beforeThis, const TiXmlNode& addThis )` → [`InsertBeforeChild`](../../../symbols/2e.md#sym-2eee6dc405e3f4b455f0025e8d4d12a0de26b172)
- [L212–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L212-L241) `TiXmlNode* TiXmlNode::InsertAfterChild( TiXmlNode* afterThis, const TiXmlNode& addThis )` → [`InsertAfterChild`](../../../symbols/8e.md#sym-8ea2a0e4d5ea27fe2b5005a6ddc45f90674e38b8)
- [L244–269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L244-L269) `TiXmlNode* TiXmlNode::ReplaceChild( TiXmlNode* replaceThis, const TiXmlNode& withThis )` → [`ReplaceChild`](../../../symbols/b9.md#sym-b996c581f92f649fad68386a28435b7afa4e7e9b)
- [L272–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L272-L292) `bool TiXmlNode::RemoveChild( TiXmlNode* removeThis )` → [`RemoveChild`](../../../symbols/b2.md#sym-b258c7565d4afe74d7ab5725c7a3ca88829fbe84)
- [L294–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L294-L303) `const TiXmlNode* TiXmlNode::FirstChild( const char * _value ) const` → [`FirstChild`](../../../symbols/1d.md#sym-1dc1dc180f0ad2cbf9f37eb8610a9dcb6bf83313)
- [L306–315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L306-L315) `const TiXmlNode* TiXmlNode::LastChild( const char * _value ) const` → [`LastChild`](../../../symbols/4b.md#sym-4bfc32c7c0c032715151ab5f6bdd9f28dd4f8a0f)
- [L318–329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L318-L329) `const TiXmlNode* TiXmlNode::IterateChildren( const TiXmlNode* previous ) const` → [`IterateChildren`](../../../symbols/ff.md#sym-ff9c203fdb1ef76a979c4a0896d62745c596a165)
- [L332–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L332-L343) `const TiXmlNode* TiXmlNode::IterateChildren( const char * val, const TiXmlNode* previous ) const` → [`IterateChildren`](../../../symbols/ff.md#sym-ff9c203fdb1ef76a979c4a0896d62745c596a165)
- [L346–355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L346-L355) `const TiXmlNode* TiXmlNode::NextSibling( const char * _value ) const` → [`NextSibling`](../../../symbols/9d.md#sym-9d211e79ba8dc1d842d54c9cd9c4a38eb92d5c6a)
- [L358–367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L358-L367) `const TiXmlNode* TiXmlNode::PreviousSibling( const char * _value ) const` → [`PreviousSibling`](../../../symbols/85.md#sym-85cad316d122f8fac72ddb454b1cb046a871d983)
- [L370–383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L370-L383) `void TiXmlElement::RemoveAttribute( const char * name )` → [`RemoveAttribute`](../../../symbols/3b.md#sym-3bb0e81cbc16c30f8704c5ff1850e8127eb963a7)
- [L385–397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L385-L397) `const TiXmlElement* TiXmlNode::FirstChildElement() const` → [`FirstChildElement`](../../../symbols/4c.md#sym-4c914fec1c1bc551ccdaa8edccca3d30a945a4cb)
- [L400–412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L400-L412) `const TiXmlElement* TiXmlNode::FirstChildElement( const char * _value ) const` → [`FirstChildElement`](../../../symbols/4c.md#sym-4c914fec1c1bc551ccdaa8edccca3d30a945a4cb)
- [L415–427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L415-L427) `const TiXmlElement* TiXmlNode::NextSiblingElement() const` → [`NextSiblingElement`](../../../symbols/1e.md#sym-1ee0c274b885362986613566b780ee44a25aa0e0)
- [L430–442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L430-L442) `const TiXmlElement* TiXmlNode::NextSiblingElement( const char * _value ) const` → [`NextSiblingElement`](../../../symbols/1e.md#sym-1ee0c274b885362986613566b780ee44a25aa0e0)
- [L445–455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L445-L455) `const TiXmlDocument* TiXmlNode::GetDocument() const` → [`GetDocument`](../../../symbols/06.md#sym-06dbdbffd00fbf9e4a21d8a8c4f5261614b2313d)
- [L458–463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L458-L463) `TiXmlElement::TiXmlElement (const char * _value) : TiXmlNode( TiXmlNode::ELEMENT )` → [`TiXmlElement`](../../../symbols/d1.md#sym-d1b98524aead04998093454b6345ab931ed56f29)
- [L467–472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L467-L472) `TiXmlElement::TiXmlElement( const std::string& _value ) : TiXmlNode( TiXmlNode::ELEMENT )` → [`TiXmlElement`](../../../symbols/d1.md#sym-d1b98524aead04998093454b6345ab931ed56f29)
- [L476–481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L476-L481) `TiXmlElement::TiXmlElement( const TiXmlElement& copy) : TiXmlNode( TiXmlNode::ELEMENT )` → [`TiXmlElement`](../../../symbols/d1.md#sym-d1b98524aead04998093454b6345ab931ed56f29)
- [L484–488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L484-L488) `void TiXmlElement::operator=( const TiXmlElement& base )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L491–494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L491-L494) `TiXmlElement::~TiXmlElement()` → [`~TiXmlElement`](../../../symbols/e2.md#sym-e29b15a43b5194cc7d7fdb86ed51bff20b24ec85)
- [L497–506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L497-L506) `void TiXmlElement::ClearThis()` → [`ClearThis`](../../../symbols/9d.md#sym-9dea4d374d5ecb484ae724fd9e52f6313c80447c)
- [L509–515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L509-L515) `const char* TiXmlElement::Attribute( const char* name ) const` → [`Attribute`](../../../symbols/a0.md#sym-a086d942884a301b827479029ba19c2746237425)
- [L519–525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L519-L525) `const std::string* TiXmlElement::Attribute( const std::string& name ) const` → [`Attribute`](../../../symbols/a0.md#sym-a086d942884a301b827479029ba19c2746237425)
- [L529–542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L529-L542) `const char* TiXmlElement::Attribute( const char* name, int* i ) const` → [`Attribute`](../../../symbols/a0.md#sym-a086d942884a301b827479029ba19c2746237425)
- [L546–559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L546-L559) `const std::string* TiXmlElement::Attribute( const std::string& name, int* i ) const` → [`Attribute`](../../../symbols/a0.md#sym-a086d942884a301b827479029ba19c2746237425)
- [L563–576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L563-L576) `const char* TiXmlElement::Attribute( const char* name, double* d ) const` → [`Attribute`](../../../symbols/a0.md#sym-a086d942884a301b827479029ba19c2746237425)
- [L580–593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L580-L593) `const std::string* TiXmlElement::Attribute( const std::string& name, double* d ) const` → [`Attribute`](../../../symbols/a0.md#sym-a086d942884a301b827479029ba19c2746237425)
- [L597–603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L597-L603) `int TiXmlElement::QueryIntAttribute( const char* name, int* ival ) const` → [`QueryIntAttribute`](../../../symbols/5c.md#sym-5c6c65023fabfca22d0a50ee05f3bfab429889c1)
- [L607–613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L607-L613) `int TiXmlElement::QueryIntAttribute( const std::string& name, int* ival ) const` → [`QueryIntAttribute`](../../../symbols/5c.md#sym-5c6c65023fabfca22d0a50ee05f3bfab429889c1)
- [L617–623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L617-L623) `int TiXmlElement::QueryDoubleAttribute( const char* name, double* dval ) const` → [`QueryDoubleAttribute`](../../../symbols/a2.md#sym-a2c01befbc7261212fbe2a7f3a92bae9a2dcdca6)
- [L627–633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L627-L633) `int TiXmlElement::QueryDoubleAttribute( const std::string& name, double* dval ) const` → [`QueryDoubleAttribute`](../../../symbols/a2.md#sym-a2c01befbc7261212fbe2a7f3a92bae9a2dcdca6)
- [L637–646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L637-L646) `void TiXmlElement::SetAttribute( const char * name, int val )` → [`SetAttribute`](../../../symbols/ae.md#sym-ae861fc48c40e64f8ff009f04bb5090679eb68b0)
- [L650–655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L650-L655) `void TiXmlElement::SetAttribute( const std::string& name, int val )` → [`SetAttribute`](../../../symbols/ae.md#sym-ae861fc48c40e64f8ff009f04bb5090679eb68b0)
- [L659–668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L659-L668) `void TiXmlElement::SetDoubleAttribute( const char * name, double val )` → [`SetDoubleAttribute`](../../../symbols/e8.md#sym-e8ddcc7be87f2d6bade1f0ed4e1b716d7c99bf67)
- [L671–698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L671-L698) `void TiXmlElement::SetAttribute( const char * cname, const char * cvalue )` → [`SetAttribute`](../../../symbols/ae.md#sym-ae861fc48c40e64f8ff009f04bb5090679eb68b0)
- [L702–721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L702-L721) `void TiXmlElement::SetAttribute( const std::string& name, const std::string& _value )` → [`SetAttribute`](../../../symbols/ae.md#sym-ae861fc48c40e64f8ff009f04bb5090679eb68b0)
- [L725–775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L725-L775) `void TiXmlElement::Print( FILE* cfile, int depth ) const` → [`Print`](../../../symbols/5b.md#sym-5b221e9c2a451799d8f37e2b9874409d5e03ab05)
- [L777–829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L777-L829) `void TiXmlElement::PrintData( TIXML_STRING& data, int depth )` → [`PrintData`](../../../symbols/57.md#sym-576a02db8cfe330eb053e9ebdcb48c0bffe902ce)
- [L832–852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L832-L852) `void TiXmlElement::CopyTo( TiXmlElement* target ) const` → [`CopyTo`](../../../symbols/b2.md#sym-b2ea61909e81ead8319961c0fe5c2347b36c341f)
- [L854–865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L854-L865) `bool TiXmlElement::Accept( TiXmlVisitor* visitor ) const` → [`Accept`](../../../symbols/bb.md#sym-bb54db510a92908a5a4df79fc1ad1eae8df50ec3)
- [L868–876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L868-L876) `TiXmlNode* TiXmlElement::Clone() const` → [`Clone`](../../../symbols/d8.md#sym-d8cdb573350de78596e4852bc9cacfc94e8d17ed)
- [L879–889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L879-L889) `const char* TiXmlElement::GetText() const` → [`GetText`](../../../symbols/a3.md#sym-a36b718251e9668cc101169a59d445818fe9dd81)
- [L892–898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L892-L898) `TiXmlDocument::TiXmlDocument() : TiXmlNode( TiXmlNode::DOCUMENT )` → [`TiXmlDocument`](../../../symbols/38.md#sym-383dee44620d53788e773997ebdb529e3f64bcd4)
- [L900–907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L900-L907) `TiXmlDocument::TiXmlDocument( const char * documentName ) : TiXmlNode( TiXmlNode::DOCUMENT )` → [`TiXmlDocument`](../../../symbols/38.md#sym-383dee44620d53788e773997ebdb529e3f64bcd4)
- [L911–918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L911-L918) `TiXmlDocument::TiXmlDocument( const std::string& documentName ) : TiXmlNode( TiXmlNode::DOCUMENT )` → [`TiXmlDocument`](../../../symbols/38.md#sym-383dee44620d53788e773997ebdb529e3f64bcd4)
- [L922–925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L922-L925) `TiXmlDocument::TiXmlDocument( const TiXmlDocument& copy ) : TiXmlNode( TiXmlNode::DOCUMENT )` → [`TiXmlDocument`](../../../symbols/38.md#sym-383dee44620d53788e773997ebdb529e3f64bcd4)
- [L928–932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L928-L932) `void TiXmlDocument::operator=( const TiXmlDocument& copy )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L935–941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L935-L941) `bool TiXmlDocument::LoadFile( TiXmlEncoding encoding )` → [`LoadFile`](../../../symbols/59.md#sym-59ee7110b16f2ee9279e975045a71b3b2753da6e)
- [L944–954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L944-L954) `bool TiXmlDocument::SaveFile() const` → [`SaveFile`](../../../symbols/0e.md#sym-0e0d43cdc131307f5e55c025312a19deda084b31)
- [L956–982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L956-L982) `bool TiXmlDocument::LoadFile( const char* _filename, TiXmlEncoding encoding )` → [`LoadFile`](../../../symbols/59.md#sym-59ee7110b16f2ee9279e975045a71b3b2753da6e)
- [L984–1100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L984-L1100) `bool TiXmlDocument::LoadFile( FILE* file, TiXmlEncoding encoding )` → [`LoadFile`](../../../symbols/59.md#sym-59ee7110b16f2ee9279e975045a71b3b2753da6e)
- [L1102–1157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1102-L1157) `bool TiXmlDocument::LoadString ( const char* szXmlData, TiXmlEncoding encoding )` → [`LoadString`](../../../symbols/ee.md#sym-eebe82bd4a8e023fc8c2c235b6d9cb3a4d82ee4a)
- [L1160–1201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1160-L1201) `bool TiXmlDocument::SaveFile( const char * filename ) const` → [`SaveFile`](../../../symbols/0e.md#sym-0e0d43cdc131307f5e55c025312a19deda084b31)
- [L1204–1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1204-L1218) `bool TiXmlDocument::SaveFile( FILE* fp ) const` → [`SaveFile`](../../../symbols/0e.md#sym-0e0d43cdc131307f5e55c025312a19deda084b31)
- [L1220–1238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1220-L1238) `bool TiXmlDocument::SaveData()` → [`SaveData`](../../../symbols/df.md#sym-df62a21884bba1e81b3994516691e0ac206dac51)
- [L1241–1253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1241-L1253) `void TiXmlDocument::CopyTo( TiXmlDocument* target ) const` → [`CopyTo`](../../../symbols/b2.md#sym-b2ea61909e81ead8319961c0fe5c2347b36c341f)
- [L1256–1264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1256-L1264) `TiXmlNode* TiXmlDocument::Clone() const` → [`Clone`](../../../symbols/d8.md#sym-d8cdb573350de78596e4852bc9cacfc94e8d17ed)
- [L1267–1276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1267-L1276) `void TiXmlDocument::Print( FILE* cfile, int depth ) const` → [`Print`](../../../symbols/5b.md#sym-5b221e9c2a451799d8f37e2b9874409d5e03ab05)
- [L1278–1285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1278-L1285) `void TiXmlDocument::PrintData( TIXML_STRING& data, int depth )` → [`PrintData`](../../../symbols/57.md#sym-576a02db8cfe330eb053e9ebdcb48c0bffe902ce)
- [L1288–1299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1288-L1299) `bool TiXmlDocument::Accept( TiXmlVisitor* visitor ) const` → [`Accept`](../../../symbols/bb.md#sym-bb54db510a92908a5a4df79fc1ad1eae8df50ec3)
- [L1302–1309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1302-L1309) `const TiXmlAttribute* TiXmlAttribute::Next() const` → [`Next`](../../../symbols/bc.md#sym-bc981983e7f547dc62e19a1e383acfe00782a6d5)
- [L1322–1329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1322-L1329) `const TiXmlAttribute* TiXmlAttribute::Previous() const` → [`Previous`](../../../symbols/50.md#sym-50f94286ba30706a19070d3ec0a0c8d34d6cf6eb)
- [L1342–1365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1342-L1365) `void TiXmlAttribute::Print( FILE* cfile, int /*depth*/, TIXML_STRING* str ) const` → [`Print`](../../../symbols/5b.md#sym-5b221e9c2a451799d8f37e2b9874409d5e03ab05)
- [L1367–1381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1367-L1381) `void TiXmlAttribute::PrintData( TIXML_STRING& data, int depth )` → [`PrintData`](../../../symbols/57.md#sym-576a02db8cfe330eb053e9ebdcb48c0bffe902ce)
- [L1384–1389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1384-L1389) `int TiXmlAttribute::QueryIntValue( int* ival ) const` → [`QueryIntValue`](../../../symbols/55.md#sym-553db08994a26ba398928441d7db238b64bc30ff)
- [L1391–1396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1391-L1396) `int TiXmlAttribute::QueryDoubleValue( double* dval ) const` → [`QueryDoubleValue`](../../../symbols/ed.md#sym-ed46a96267339e7ba78be2be97d04f8d26ab4abf)
- [L1398–1407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1398-L1407) `void TiXmlAttribute::SetIntValue( int _value )` → [`SetIntValue`](../../../symbols/94.md#sym-941d6ef04d14d16d7211351157e8e2024c4b51b5)
- [L1409–1418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1409-L1418) `void TiXmlAttribute::SetDoubleValue( double _value )` → [`SetDoubleValue`](../../../symbols/fa.md#sym-fa39d04d69f45fa3f2952d3bca3823c9476e7339)
- [L1420–1423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1420-L1423) `int TiXmlAttribute::IntValue() const` → [`IntValue`](../../../symbols/f1.md#sym-f1c1267338cedbc4d66aa03345b59d2d9cf4dc26)
- [L1425–1428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1425-L1428) `double TiXmlAttribute::DoubleValue() const` → [`DoubleValue`](../../../symbols/2d.md#sym-2d412c52bf8f494e84639f1391d030776dd78d18)
- [L1431–1434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1431-L1434) `TiXmlComment::TiXmlComment( const TiXmlComment& copy ) : TiXmlNode( TiXmlNode::COMMENT )` → [`TiXmlComment`](../../../symbols/84.md#sym-84fad98345f4f18ecc36d3dd4812923e854c9ecd)
- [L1437–1441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1437-L1441) `void TiXmlComment::operator=( const TiXmlComment& base )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1444–1452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1444-L1452) `void TiXmlComment::Print( FILE* cfile, int depth ) const` → [`Print`](../../../symbols/5b.md#sym-5b221e9c2a451799d8f37e2b9874409d5e03ab05)
- [L1454–1462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1454-L1462) `void TiXmlComment::PrintData( TIXML_STRING& data, int depth )` → [`PrintData`](../../../symbols/57.md#sym-576a02db8cfe330eb053e9ebdcb48c0bffe902ce)
- [L1465–1468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1465-L1468) `void TiXmlComment::CopyTo( TiXmlComment* target ) const` → [`CopyTo`](../../../symbols/b2.md#sym-b2ea61909e81ead8319961c0fe5c2347b36c341f)
- [L1471–1474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1471-L1474) `bool TiXmlComment::Accept( TiXmlVisitor* visitor ) const` → [`Accept`](../../../symbols/bb.md#sym-bb54db510a92908a5a4df79fc1ad1eae8df50ec3)
- [L1477–1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1477-L1486) `TiXmlNode* TiXmlComment::Clone() const` → [`Clone`](../../../symbols/d8.md#sym-d8cdb573350de78596e4852bc9cacfc94e8d17ed)
- [L1489–1507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1489-L1507) `void TiXmlText::Print( FILE* cfile, int depth ) const` → [`Print`](../../../symbols/5b.md#sym-5b221e9c2a451799d8f37e2b9874409d5e03ab05)
- [L1509–1529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1509-L1529) `void TiXmlText::PrintData( TIXML_STRING& data, int depth )` → [`PrintData`](../../../symbols/57.md#sym-576a02db8cfe330eb053e9ebdcb48c0bffe902ce)
- [L1532–1536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1532-L1536) `void TiXmlText::CopyTo( TiXmlText* target ) const` → [`CopyTo`](../../../symbols/b2.md#sym-b2ea61909e81ead8319961c0fe5c2347b36c341f)
- [L1539–1542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1539-L1542) `bool TiXmlText::Accept( TiXmlVisitor* visitor ) const` → [`Accept`](../../../symbols/bb.md#sym-bb54db510a92908a5a4df79fc1ad1eae8df50ec3)
- [L1545–1555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1545-L1555) `TiXmlNode* TiXmlText::Clone() const` → [`Clone`](../../../symbols/d8.md#sym-d8cdb573350de78596e4852bc9cacfc94e8d17ed)
- [L1558–1566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1558-L1566) `TiXmlDeclaration::TiXmlDeclaration( const char * _version, const char * _encoding, const char * _standalone ) : TiXmlNode( TiXmlNode::DECLARATION )` → [`TiXmlDeclaration`](../../../symbols/96.md#sym-9619b0912aa98289464f8f246622fac16507540f)
- [L1570–1578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1570-L1578) `TiXmlDeclaration::TiXmlDeclaration( const std::string& _version, const std::string& _encoding, const std::string& _standalone ) : TiXmlNode( TiXmlNode::DECLARATION )` → [`TiXmlDeclaration`](../../../symbols/96.md#sym-9619b0912aa98289464f8f246622fac16507540f)
- [L1582–1586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1582-L1586) `TiXmlDeclaration::TiXmlDeclaration( const TiXmlDeclaration& copy ) : TiXmlNode( TiXmlNode::DECLARATION )` → [`TiXmlDeclaration`](../../../symbols/96.md#sym-9619b0912aa98289464f8f246622fac16507540f)
- [L1589–1593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1589-L1593) `void TiXmlDeclaration::operator=( const TiXmlDeclaration& copy )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1596–1615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1596-L1615) `void TiXmlDeclaration::Print( FILE* cfile, int /*depth*/, TIXML_STRING* str ) const` → [`Print`](../../../symbols/5b.md#sym-5b221e9c2a451799d8f37e2b9874409d5e03ab05)
- [L1617–1632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1617-L1632) `void TiXmlDeclaration::PrintData( TIXML_STRING& data, int depth )` → [`PrintData`](../../../symbols/57.md#sym-576a02db8cfe330eb053e9ebdcb48c0bffe902ce)
- [L1634–1641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1634-L1641) `void TiXmlDeclaration::CopyTo( TiXmlDeclaration* target ) const` → [`CopyTo`](../../../symbols/b2.md#sym-b2ea61909e81ead8319961c0fe5c2347b36c341f)
- [L1644–1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1644-L1647) `bool TiXmlDeclaration::Accept( TiXmlVisitor* visitor ) const` → [`Accept`](../../../symbols/bb.md#sym-bb54db510a92908a5a4df79fc1ad1eae8df50ec3)
- [L1650–1659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1650-L1659) `TiXmlNode* TiXmlDeclaration::Clone() const` → [`Clone`](../../../symbols/d8.md#sym-d8cdb573350de78596e4852bc9cacfc94e8d17ed)
- [L1662–1667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1662-L1667) `void TiXmlUnknown::Print( FILE* cfile, int depth ) const` → [`Print`](../../../symbols/5b.md#sym-5b221e9c2a451799d8f37e2b9874409d5e03ab05)
- [L1669–1675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1669-L1675) `void TiXmlUnknown::PrintData( TIXML_STRING& data, int depth )` → [`PrintData`](../../../symbols/57.md#sym-576a02db8cfe330eb053e9ebdcb48c0bffe902ce)
- [L1678–1681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1678-L1681) `void TiXmlUnknown::CopyTo( TiXmlUnknown* target ) const` → [`CopyTo`](../../../symbols/b2.md#sym-b2ea61909e81ead8319961c0fe5c2347b36c341f)
- [L1684–1687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1684-L1687) `bool TiXmlUnknown::Accept( TiXmlVisitor* visitor ) const` → [`Accept`](../../../symbols/bb.md#sym-bb54db510a92908a5a4df79fc1ad1eae8df50ec3)
- [L1690–1699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1690-L1699) `TiXmlNode* TiXmlUnknown::Clone() const` → [`Clone`](../../../symbols/d8.md#sym-d8cdb573350de78596e4852bc9cacfc94e8d17ed)
- [L1702–1706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1702-L1706) `TiXmlAttributeSet::TiXmlAttributeSet()` → [`TiXmlAttributeSet`](../../../symbols/59.md#sym-59945ee2eb28df64e92a9a985b1dd48341e6f4e4)
- [L1709–1713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1709-L1713) `TiXmlAttributeSet::~TiXmlAttributeSet()` → [`~TiXmlAttributeSet`](../../../symbols/8a.md#sym-8a77c0a2f6c561a6d230967165860cceb8bc517f)
- [L1716–1729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1716-L1729) `void TiXmlAttributeSet::Add( TiXmlAttribute* addMe )` → [`Add`](../../../symbols/61.md#sym-61cc55aa0453184734c3fa0b621eda6fa874bd83)
- [L1731–1747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1731-L1747) `void TiXmlAttributeSet::Remove( TiXmlAttribute* removeMe )` → [`Remove`](../../../symbols/e9.md#sym-e963907dac5cd5c017869b4c96c18021c9bd058b)
- [L1751–1759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1751-L1759) `const TiXmlAttribute* TiXmlAttributeSet::Find( const std::string& name ) const` → [`Find`](../../../symbols/df.md#sym-df251b06eefdaa932e97b54fbe9a74d3e606fa61)
- [L1775–1783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1775-L1783) `const TiXmlAttribute* TiXmlAttributeSet::Find( const char* name ) const` → [`Find`](../../../symbols/df.md#sym-df251b06eefdaa932e97b54fbe9a74d3e606fa61)
- [L1798–1806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1798-L1806) `std::istream& operator>> (std::istream & in, TiXmlNode & base)` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1811–1819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1811-L1819) `std::ostream& operator<< (std::ostream & out, const TiXmlNode & base)` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1822–1830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1822-L1830) `std::string& operator<< (std::string& out, const TiXmlNode& base )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1834–1843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1834-L1843) `TiXmlHandle TiXmlHandle::FirstChild() const` → [`FirstChild`](../../../symbols/1d.md#sym-1dc1dc180f0ad2cbf9f37eb8610a9dcb6bf83313)
- [L1846–1855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1846-L1855) `TiXmlHandle TiXmlHandle::FirstChild( const char * value ) const` → [`FirstChild`](../../../symbols/1d.md#sym-1dc1dc180f0ad2cbf9f37eb8610a9dcb6bf83313)
- [L1858–1867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1858-L1867) `TiXmlHandle TiXmlHandle::FirstChildElement() const` → [`FirstChildElement`](../../../symbols/4c.md#sym-4c914fec1c1bc551ccdaa8edccca3d30a945a4cb)
- [L1870–1879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1870-L1879) `TiXmlHandle TiXmlHandle::FirstChildElement( const char * value ) const` → [`FirstChildElement`](../../../symbols/4c.md#sym-4c914fec1c1bc551ccdaa8edccca3d30a945a4cb)
- [L1882–1898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1882-L1898) `TiXmlHandle TiXmlHandle::Child( int count ) const` → [`Child`](../../../symbols/68.md#sym-6842c74c4d5122bd28c5c4fc9d30c451e8a95d41)
- [L1901–1917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1901-L1917) `TiXmlHandle TiXmlHandle::Child( const char* value, int count ) const` → [`Child`](../../../symbols/68.md#sym-6842c74c4d5122bd28c5c4fc9d30c451e8a95d41)
- [L1920–1936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1920-L1936) `TiXmlHandle TiXmlHandle::ChildElement( int count ) const` → [`ChildElement`](../../../symbols/e5.md#sym-e532ad46cdb96a5f2e1106ef63db94d9493ce904)
- [L1939–1955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1939-L1955) `TiXmlHandle TiXmlHandle::ChildElement( const char* value, int count ) const` → [`ChildElement`](../../../symbols/e5.md#sym-e532ad46cdb96a5f2e1106ef63db94d9493ce904)
- [L1958–1961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1958-L1961) `bool TiXmlPrinter::VisitEnter( const TiXmlDocument& )` → [`VisitEnter`](../../../symbols/ed.md#sym-ed6987e8c7efb277a275663b0aa55baaa99a1be8)
- [L1963–1966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1963-L1966) `bool TiXmlPrinter::VisitExit( const TiXmlDocument& )` → [`VisitExit`](../../../symbols/ae.md#sym-aed5515474feacc1ed82788fd82053b5075fb428)
- [L1968–2002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L1968-L2002) `bool TiXmlPrinter::VisitEnter( const TiXmlElement& element, const TiXmlAttribute* firstAttribute )` → [`VisitEnter`](../../../symbols/ed.md#sym-ed6987e8c7efb277a275663b0aa55baaa99a1be8)
- [L2005–2028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L2005-L2028) `bool TiXmlPrinter::VisitExit( const TiXmlElement& element )` → [`VisitExit`](../../../symbols/ae.md#sym-aed5515474feacc1ed82788fd82053b5075fb428)
- [L2031–2052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L2031-L2052) `bool TiXmlPrinter::Visit( const TiXmlText& text )` → [`Visit`](../../../symbols/7c.md#sym-7c9a8664b15c7dee7f596b0f90d4f31cc93f1293)
- [L2055–2061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L2055-L2061) `bool TiXmlPrinter::Visit( const TiXmlDeclaration& declaration )` → [`Visit`](../../../symbols/7c.md#sym-7c9a8664b15c7dee7f596b0f90d4f31cc93f1293)
- [L2064–2072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L2064-L2072) `bool TiXmlPrinter::Visit( const TiXmlComment& comment )` → [`Visit`](../../../symbols/7c.md#sym-7c9a8664b15c7dee7f596b0f90d4f31cc93f1293)
- [L2075–2083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L2075-L2083) `bool TiXmlPrinter::Visit( const TiXmlUnknown& unknown )` → [`Visit`](../../../symbols/7c.md#sym-7c9a8664b15c7dee7f596b0f90d4f31cc93f1293)


### TiXmlBase::PutString — [L15–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L15-L86)

`void TiXmlBase::PutString( const TIXML_STRING& str, TIXML_STRING* outString )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L17) **init_declarator** `i=0`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L19) **binary_expression** `i<(int)str.length()`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L19) **call_expression** `str.length()`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L19) **cast_expression** `(int)str.length()`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L19) **while_statement** `while( i<(int)str.length() )`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L21) **cast_expression** `(unsigned char) str[i]`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L21) **init_declarator** `c = (unsigned char) str[i]`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L23) **binary_expression** `c == "<string>"`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L23) **if_statement** `if ( c == "<string>" && i < ( (int)str.length() - 2 ) && str[i+1] == "<string>" && str[i+2] == "<string>" )`
- [L23–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L23-L24) **binary_expression** `c == "<string>" && i < ( (int)str.length() - 2 )`
- [L23–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L23-L25) **binary_expression** `c == "<string>" && i < ( (int)str.length() - 2 ) && str[i+1] == "<string>"`
- [L23–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L23-L26) **binary_expression** `c == "<string>" && i < ( (int)str.length() - 2 ) && str[i+1] == "<string>" && str[i+2] == "<string>"`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L24) **binary_expression** `(int)str.length() - 2`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L24) **binary_expression** `i < ( (int)str.length() - 2 )`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L24) **call_expression** `str.length()`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L24) **cast_expression** `(int)str.length()`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L25) **binary_expression** `i+1`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L25) **binary_expression** `str[i+1] == "<string>"`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L26) **binary_expression** `i+2`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L26) **binary_expression** `str[i+2] == "<string>"`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L28) **binary_expression** `(int)str.length()-1`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L28) **binary_expression** `i<(int)str.length()-1`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L28) **call_expression** `str.length()`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L28) **cast_expression** `(int)str.length()`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L28) **while_statement** `while ( i<(int)str.length()-1 )`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L30) **binary_expression** `str.c_str() + i`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L30) **call_expression** `outString->append( str.c_str() + i, 1 )`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L30) **call_expression** `str.c_str()`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L31) **update_expression** `++i`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L32) **binary_expression** `str[i] == "<string>"`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L32) **if_statement** `if ( str[i] == "<string>" )`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L33) **break_statement** `break;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L36) **binary_expression** `c == "<string>"`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L36) **if_statement** `if ( c == "<string>" )`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L38) **call_expression** `outString->append( entity[0].str, entity[0].strLength )`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L39) **update_expression** `++i`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L41) **binary_expression** `c == "<string>"`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L41) **if_statement** `if ( c == "<string>" )`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L43) **call_expression** `outString->append( entity[1].str, entity[1].strLength )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L44) **update_expression** `++i`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L46) **binary_expression** `c == "<string>"`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L46) **if_statement** `if ( c == "<string>" )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L48) **call_expression** `outString->append( entity[2].str, entity[2].strLength )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L49) **update_expression** `++i`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L51) **binary_expression** `c == "<string>"`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L51) **if_statement** `if ( c == "<string>" )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L53) **call_expression** `outString->append( entity[3].str, entity[3].strLength )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L54) **update_expression** `++i`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L56) **binary_expression** `c == "<string>"`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L56) **if_statement** `if ( c == "<string>" )`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L58) **call_expression** `outString->append( entity[4].str, entity[4].strLength )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L59) **update_expression** `++i`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L61) **binary_expression** `c < 32`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L61) **if_statement** `if ( c < 32 )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L68) **binary_expression** `c & 0xff`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L68) **call_expression** `TIXML_SNPRINTF( buf, sizeof(buf), "<string>", (unsigned) ( c & 0xff ) )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L68) **cast_expression** `(unsigned) ( c & 0xff )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L68) **sizeof_expression** `sizeof(buf)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L70) **binary_expression** `c & 0xff`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L70) **call_expression** `sprintf( buf, "<string>", (unsigned) ( c & 0xff ) )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L70) **cast_expression** `(unsigned) ( c & 0xff )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L75) **call_expression** `outString->append( buf, (int)strlen( buf ) )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L75) **call_expression** `strlen( buf )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L75) **cast_expression** `(int)strlen( buf )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L76) **update_expression** `++i`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L82) **assignment_expression** `*outString += (char) c`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L82) **cast_expression** `(char) c`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L83) **update_expression** `++i`


### TiXmlNode::TiXmlNode — [L89–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L89-L97)

`TiXmlNode::TiXmlNode( NodeType _type ) : TiXmlBase()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L91) **assignment_expression** `parent = 0`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L92) **assignment_expression** `type = _type`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L93) **assignment_expression** `firstChild = 0`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L94) **assignment_expression** `lastChild = 0`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L95) **assignment_expression** `prev = 0`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L96) **assignment_expression** `next = 0`


### TiXmlNode::~TiXmlNode — [L100–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L100-L111)

`TiXmlNode::~TiXmlNode()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L102) **init_declarator** `* node = firstChild`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L103) **init_declarator** `* temp = 0`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L105) **while_statement** `while ( node )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L107) **assignment_expression** `temp = node`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L108) **assignment_expression** `node = node->next`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L109) **delete_expression** `delete temp`


### TiXmlNode::CopyTo — [L114–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L114-L118)

`void TiXmlNode::CopyTo( TiXmlNode* target ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L116) **call_expression** `target->SetValue (value.c_str() )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L116) **call_expression** `value.c_str()`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L117) **assignment_expression** `target->userData = userData`


### TiXmlNode::Clear — [L121–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L121-L135)

`void TiXmlNode::Clear()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L123) **init_declarator** `* node = firstChild`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L124) **init_declarator** `* temp = 0`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L126) **while_statement** `while ( node )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L128) **assignment_expression** `temp = node`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L129) **assignment_expression** `node = node->next`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L130) **delete_expression** `delete temp`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L133) **assignment_expression** `firstChild = 0`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L134) **assignment_expression** `lastChild = 0`


### TiXmlNode::LinkEndChild — [L138–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L138-L162)

`TiXmlNode* TiXmlNode::LinkEndChild( TiXmlNode* node )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L140) **binary_expression** `node->parent == 0`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L140) **binary_expression** `node->parent == 0 \|\| node->parent == this`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L140) **binary_expression** `node->parent == this`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L140) **call_expression** `assert( node->parent == 0 \|\| node->parent == this )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L141) **binary_expression** `node->GetDocument() == 0`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L141) **binary_expression** `node->GetDocument() == 0 \|\| node->GetDocument() == this->GetDocument()`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L141) **binary_expression** `node->GetDocument() == this->GetDocument()`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L141) **call_expression** `assert( node->GetDocument() == 0 \|\| node->GetDocument() == this->GetDocument() )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L141) **call_expression** `node->GetDocument()`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L141) **call_expression** `this->GetDocument()`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L143) **binary_expression** `node->Type() == TiXmlNode::DOCUMENT`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L143) **call_expression** `node->Type()`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L143) **if_statement** `if ( node->Type() == TiXmlNode::DOCUMENT )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L145) **delete_expression** `delete node`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L146) **call_expression** `GetDocument()`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L146) **call_expression** `GetDocument()->SetError( TIXML_ERROR_DOCUMENT_TOP_ONLY, 0, 0, TIXML_ENCODING_UNKNOWN )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L146) **if_statement** `if ( GetDocument() )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L147) **return_statement** `return 0;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L150) **assignment_expression** `node->parent = this`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L152) **assignment_expression** `node->prev = lastChild`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L153) **assignment_expression** `node->next = 0`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L155) **if_statement** `if ( lastChild )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L156) **assignment_expression** `lastChild->next = node`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L158) **assignment_expression** `firstChild = node`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L160) **assignment_expression** `lastChild = node`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L161) **return_statement** `return node;`


### TiXmlNode::InsertEndChild — [L165–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L165-L177)

`TiXmlNode* TiXmlNode::InsertEndChild( const TiXmlNode& addThis )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L167) **binary_expression** `addThis.Type() == TiXmlNode::DOCUMENT`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L167) **call_expression** `addThis.Type()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L167) **if_statement** `if ( addThis.Type() == TiXmlNode::DOCUMENT )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L169) **call_expression** `GetDocument()`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L169) **call_expression** `GetDocument()->SetError( TIXML_ERROR_DOCUMENT_TOP_ONLY, 0, 0, TIXML_ENCODING_UNKNOWN )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L169) **if_statement** `if ( GetDocument() )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L170) **return_statement** `return 0;`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L172) **call_expression** `addThis.Clone()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L172) **init_declarator** `* node = addThis.Clone()`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L173) **if_statement** `if ( !node )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L173) **unary_expression** `!node`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L174) **return_statement** `return 0;`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L176) **call_expression** `LinkEndChild( node )`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L176) **return_statement** `return LinkEndChild( node );`


### TiXmlNode::InsertBeforeChild — [L180–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L180-L209)

`TiXmlNode* TiXmlNode::InsertBeforeChild( TiXmlNode* beforeThis, const TiXmlNode& addThis )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L182) **binary_expression** `!beforeThis \|\| beforeThis->parent != this`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L182) **binary_expression** `beforeThis->parent != this`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L182) **if_statement** `if ( !beforeThis \|\| beforeThis->parent != this )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L182) **unary_expression** `!beforeThis`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L183) **return_statement** `return 0;`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L185) **binary_expression** `addThis.Type() == TiXmlNode::DOCUMENT`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L185) **call_expression** `addThis.Type()`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L185) **if_statement** `if ( addThis.Type() == TiXmlNode::DOCUMENT )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L187) **call_expression** `GetDocument()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L187) **call_expression** `GetDocument()->SetError( TIXML_ERROR_DOCUMENT_TOP_ONLY, 0, 0, TIXML_ENCODING_UNKNOWN )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L187) **if_statement** `if ( GetDocument() )`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L188) **return_statement** `return 0;`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L191) **call_expression** `addThis.Clone()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L191) **init_declarator** `* node = addThis.Clone()`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L192) **if_statement** `if ( !node )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L192) **unary_expression** `!node`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L193) **return_statement** `return 0;`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L194) **assignment_expression** `node->parent = this`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L196) **assignment_expression** `node->next = beforeThis`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L197) **assignment_expression** `node->prev = beforeThis->prev`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L198) **if_statement** `if ( beforeThis->prev )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L200) **assignment_expression** `beforeThis->prev->next = node`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L204) **binary_expression** `firstChild == beforeThis`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L204) **call_expression** `assert( firstChild == beforeThis )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L205) **assignment_expression** `firstChild = node`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L207) **assignment_expression** `beforeThis->prev = node`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L208) **return_statement** `return node;`


### TiXmlNode::InsertAfterChild — [L212–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L212-L241)

`TiXmlNode* TiXmlNode::InsertAfterChild( TiXmlNode* afterThis, const TiXmlNode& addThis )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L214) **binary_expression** `!afterThis \|\| afterThis->parent != this`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L214) **binary_expression** `afterThis->parent != this`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L214) **if_statement** `if ( !afterThis \|\| afterThis->parent != this )`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L214) **unary_expression** `!afterThis`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L215) **return_statement** `return 0;`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L217) **binary_expression** `addThis.Type() == TiXmlNode::DOCUMENT`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L217) **call_expression** `addThis.Type()`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L217) **if_statement** `if ( addThis.Type() == TiXmlNode::DOCUMENT )`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L219) **call_expression** `GetDocument()`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L219) **call_expression** `GetDocument()->SetError( TIXML_ERROR_DOCUMENT_TOP_ONLY, 0, 0, TIXML_ENCODING_UNKNOWN )`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L219) **if_statement** `if ( GetDocument() )`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L220) **return_statement** `return 0;`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L223) **call_expression** `addThis.Clone()`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L223) **init_declarator** `* node = addThis.Clone()`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L224) **if_statement** `if ( !node )`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L224) **unary_expression** `!node`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L225) **return_statement** `return 0;`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L226) **assignment_expression** `node->parent = this`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L228) **assignment_expression** `node->prev = afterThis`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L229) **assignment_expression** `node->next = afterThis->next`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L230) **if_statement** `if ( afterThis->next )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L232) **assignment_expression** `afterThis->next->prev = node`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L236) **binary_expression** `lastChild == afterThis`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L236) **call_expression** `assert( lastChild == afterThis )`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L237) **assignment_expression** `lastChild = node`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L239) **assignment_expression** `afterThis->next = node`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L240) **return_statement** `return node;`


### TiXmlNode::ReplaceChild — [L244–269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L244-L269)

`TiXmlNode* TiXmlNode::ReplaceChild( TiXmlNode* replaceThis, const TiXmlNode& withThis )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L246) **binary_expression** `replaceThis->parent != this`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L246) **if_statement** `if ( replaceThis->parent != this )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L247) **return_statement** `return 0;`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L249) **call_expression** `withThis.Clone()`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L249) **init_declarator** `* node = withThis.Clone()`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L250) **if_statement** `if ( !node )`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L250) **unary_expression** `!node`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L251) **return_statement** `return 0;`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L253) **assignment_expression** `node->next = replaceThis->next`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L254) **assignment_expression** `node->prev = replaceThis->prev`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L256) **if_statement** `if ( replaceThis->next )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L257) **assignment_expression** `replaceThis->next->prev = node`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L259) **assignment_expression** `lastChild = node`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L261) **if_statement** `if ( replaceThis->prev )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L262) **assignment_expression** `replaceThis->prev->next = node`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L264) **assignment_expression** `firstChild = node`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L266) **delete_expression** `delete replaceThis`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L267) **assignment_expression** `node->parent = this`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L268) **return_statement** `return node;`


### TiXmlNode::RemoveChild — [L272–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L272-L292)

`bool TiXmlNode::RemoveChild( TiXmlNode* removeThis )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L274) **binary_expression** `removeThis->parent != this`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L274) **if_statement** `if ( removeThis->parent != this )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L276) **call_expression** `assert( 0 )`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L277) **return_statement** `return false;`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L280) **if_statement** `if ( removeThis->next )`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L281) **assignment_expression** `removeThis->next->prev = removeThis->prev`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L283) **assignment_expression** `lastChild = removeThis->prev`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L285) **if_statement** `if ( removeThis->prev )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L286) **assignment_expression** `removeThis->prev->next = removeThis->next`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L288) **assignment_expression** `firstChild = removeThis->next`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L290) **delete_expression** `delete removeThis`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L291) **return_statement** `return true;`


### TiXmlNode::FirstChild — [L294–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L294-L303)

`const TiXmlNode* TiXmlNode::FirstChild( const char * _value ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L297) **assignment_expression** `node = firstChild`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L297) **assignment_expression** `node = node->next`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L297) **for_statement** `for ( node = firstChild; node; node = node->next )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L299) **binary_expression** `strcmp( node->Value(), _value ) == 0`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L299) **call_expression** `node->Value()`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L299) **call_expression** `strcmp( node->Value(), _value )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L299) **if_statement** `if ( strcmp( node->Value(), _value ) == 0 )`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L300) **return_statement** `return node;`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L302) **return_statement** `return 0;`


### TiXmlNode::LastChild — [L306–315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L306-L315)

`const TiXmlNode* TiXmlNode::LastChild( const char * _value ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L309) **assignment_expression** `node = lastChild`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L309) **assignment_expression** `node = node->prev`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L309) **for_statement** `for ( node = lastChild; node; node = node->prev )`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L311) **binary_expression** `strcmp( node->Value(), _value ) == 0`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L311) **call_expression** `node->Value()`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L311) **call_expression** `strcmp( node->Value(), _value )`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L311) **if_statement** `if ( strcmp( node->Value(), _value ) == 0 )`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L312) **return_statement** `return node;`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L314) **return_statement** `return 0;`


### TiXmlNode::IterateChildren — [L318–329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L318-L329)

`const TiXmlNode* TiXmlNode::IterateChildren( const TiXmlNode* previous ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L320) **if_statement** `if ( !previous )`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L320) **unary_expression** `!previous`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L322) **call_expression** `FirstChild()`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L322) **return_statement** `return FirstChild();`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L326) **binary_expression** `previous->parent == this`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L326) **call_expression** `assert( previous->parent == this )`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L327) **call_expression** `previous->NextSibling()`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L327) **return_statement** `return previous->NextSibling();`


### TiXmlNode::IterateChildren — [L332–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L332-L343)

`const TiXmlNode* TiXmlNode::IterateChildren( const char * val, const TiXmlNode* previous ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L334) **if_statement** `if ( !previous )`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L334) **unary_expression** `!previous`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L336) **call_expression** `FirstChild( val )`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L336) **return_statement** `return FirstChild( val );`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L340) **binary_expression** `previous->parent == this`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L340) **call_expression** `assert( previous->parent == this )`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L341) **call_expression** `previous->NextSibling( val )`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L341) **return_statement** `return previous->NextSibling( val );`


### TiXmlNode::NextSibling — [L346–355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L346-L355)

`const TiXmlNode* TiXmlNode::NextSibling( const char * _value ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L349) **assignment_expression** `node = next`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L349) **assignment_expression** `node = node->next`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L349) **for_statement** `for ( node = next; node; node = node->next )`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L351) **binary_expression** `strcmp( node->Value(), _value ) == 0`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L351) **call_expression** `node->Value()`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L351) **call_expression** `strcmp( node->Value(), _value )`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L351) **if_statement** `if ( strcmp( node->Value(), _value ) == 0 )`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L352) **return_statement** `return node;`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L354) **return_statement** `return 0;`


### TiXmlNode::PreviousSibling — [L358–367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L358-L367)

`const TiXmlNode* TiXmlNode::PreviousSibling( const char * _value ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L361) **assignment_expression** `node = node->prev`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L361) **assignment_expression** `node = prev`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L361) **for_statement** `for ( node = prev; node; node = node->prev )`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L363) **binary_expression** `strcmp( node->Value(), _value ) == 0`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L363) **call_expression** `node->Value()`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L363) **call_expression** `strcmp( node->Value(), _value )`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L363) **if_statement** `if ( strcmp( node->Value(), _value ) == 0 )`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L364) **return_statement** `return node;`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L366) **return_statement** `return 0;`


### TiXmlElement::RemoveAttribute — [L370–383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L370-L383)

`void TiXmlElement::RemoveAttribute( const char * name )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L374) **call_expression** `attributeSet.Find( str )`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L374) **init_declarator** `* node = attributeSet.Find( str )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L376) **call_expression** `attributeSet.Find( name )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L376) **init_declarator** `* node = attributeSet.Find( name )`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L378) **if_statement** `if ( node )`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L380) **call_expression** `attributeSet.Remove( node )`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L381) **delete_expression** `delete node`


### TiXmlNode::FirstChildElement — [L385–397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L385-L397)

`const TiXmlElement* TiXmlNode::FirstChildElement() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L389) **assignment_expression** `node = FirstChild()`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L389) **call_expression** `FirstChild()`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L389) **for_statement** `for ( node = FirstChild(); node; node = node->NextSibling() )`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L391) **assignment_expression** `node = node->NextSibling()`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L391) **call_expression** `node->NextSibling()`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L393) **call_expression** `node->ToElement()`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L393) **if_statement** `if ( node->ToElement() )`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L394) **call_expression** `node->ToElement()`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L394) **return_statement** `return node->ToElement();`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L396) **return_statement** `return 0;`


### TiXmlNode::FirstChildElement — [L400–412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L400-L412)

`const TiXmlElement* TiXmlNode::FirstChildElement( const char * _value ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L404) **assignment_expression** `node = FirstChild( _value )`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L404) **call_expression** `FirstChild( _value )`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L404) **for_statement** `for ( node = FirstChild( _value ); node; node = node->NextSibling( _value ) )`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L406) **assignment_expression** `node = node->NextSibling( _value )`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L406) **call_expression** `node->NextSibling( _value )`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L408) **call_expression** `node->ToElement()`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L408) **if_statement** `if ( node->ToElement() )`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L409) **call_expression** `node->ToElement()`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L409) **return_statement** `return node->ToElement();`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L411) **return_statement** `return 0;`


### TiXmlNode::NextSiblingElement — [L415–427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L415-L427)

`const TiXmlElement* TiXmlNode::NextSiblingElement() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L419) **assignment_expression** `node = NextSibling()`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L419) **call_expression** `NextSibling()`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L419) **for_statement** `for ( node = NextSibling(); node; node = node->NextSibling() )`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L421) **assignment_expression** `node = node->NextSibling()`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L421) **call_expression** `node->NextSibling()`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L423) **call_expression** `node->ToElement()`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L423) **if_statement** `if ( node->ToElement() )`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L424) **call_expression** `node->ToElement()`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L424) **return_statement** `return node->ToElement();`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L426) **return_statement** `return 0;`


### TiXmlNode::NextSiblingElement — [L430–442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L430-L442)

`const TiXmlElement* TiXmlNode::NextSiblingElement( const char * _value ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L434) **assignment_expression** `node = NextSibling( _value )`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L434) **call_expression** `NextSibling( _value )`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L434) **for_statement** `for ( node = NextSibling( _value ); node; node = node->NextSibling( _value ) )`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L436) **assignment_expression** `node = node->NextSibling( _value )`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L436) **call_expression** `node->NextSibling( _value )`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L438) **call_expression** `node->ToElement()`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L438) **if_statement** `if ( node->ToElement() )`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L439) **call_expression** `node->ToElement()`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L439) **return_statement** `return node->ToElement();`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L441) **return_statement** `return 0;`


### TiXmlNode::GetDocument — [L445–455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L445-L455)

`const TiXmlDocument* TiXmlNode::GetDocument() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L449) **assignment_expression** `node = node->parent`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L449) **assignment_expression** `node = this`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L449) **for_statement** `for( node = this; node; node = node->parent )`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L451) **call_expression** `node->ToDocument()`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L451) **if_statement** `if ( node->ToDocument() )`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L452) **call_expression** `node->ToDocument()`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L452) **return_statement** `return node->ToDocument();`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L454) **return_statement** `return 0;`


### TiXmlElement::TiXmlElement — [L458–463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L458-L463)

`TiXmlElement::TiXmlElement (const char * _value) : TiXmlNode( TiXmlNode::ELEMENT )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L461) **assignment_expression** `firstChild = lastChild = 0`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L461) **assignment_expression** `lastChild = 0`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L462) **assignment_expression** `value = _value`


### TiXmlElement::TiXmlElement — [L467–472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L467-L472)

`TiXmlElement::TiXmlElement( const std::string& _value ) : TiXmlNode( TiXmlNode::ELEMENT )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L470) **assignment_expression** `firstChild = lastChild = 0`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L470) **assignment_expression** `lastChild = 0`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L471) **assignment_expression** `value = _value`


### TiXmlElement::TiXmlElement — [L476–481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L476-L481)

`TiXmlElement::TiXmlElement( const TiXmlElement& copy) : TiXmlNode( TiXmlNode::ELEMENT )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L479) **assignment_expression** `firstChild = lastChild = 0`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L479) **assignment_expression** `lastChild = 0`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L480) **call_expression** `copy.CopyTo( this )`


### TiXmlElement::operator= — [L484–488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L484-L488)

`void TiXmlElement::operator=( const TiXmlElement& base )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L486) **call_expression** `ClearThis()`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L487) **call_expression** `base.CopyTo( this )`


### TiXmlElement::~TiXmlElement — [L491–494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L491-L494)

`TiXmlElement::~TiXmlElement()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L493) **call_expression** `ClearThis()`


### TiXmlElement::ClearThis — [L497–506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L497-L506)

`void TiXmlElement::ClearThis()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L499) **call_expression** `Clear()`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L500) **call_expression** `attributeSet.First()`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L500) **while_statement** `while( attributeSet.First() )`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L502) **call_expression** `attributeSet.First()`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L502) **init_declarator** `* node = attributeSet.First()`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L503) **call_expression** `attributeSet.Remove( node )`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L504) **delete_expression** `delete node`


### TiXmlElement::Attribute — [L509–515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L509-L515)

`const char* TiXmlElement::Attribute( const char* name ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L511) **call_expression** `attributeSet.Find( name )`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L511) **init_declarator** `* node = attributeSet.Find( name )`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L512) **if_statement** `if ( node )`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L513) **call_expression** `node->Value()`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L513) **return_statement** `return node->Value();`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L514) **return_statement** `return 0;`


### TiXmlElement::Attribute — [L519–525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L519-L525)

`const std::string* TiXmlElement::Attribute( const std::string& name ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L521) **call_expression** `attributeSet.Find( name )`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L521) **init_declarator** `* node = attributeSet.Find( name )`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L522) **if_statement** `if ( node )`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L523) **call_expression** `node->ValueStr()`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L523) **return_statement** `return &node->ValueStr();`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L524) **return_statement** `return 0;`


### TiXmlElement::Attribute — [L529–542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L529-L542)

`const char* TiXmlElement::Attribute( const char* name, int* i ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L531) **call_expression** `Attribute( name )`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L531) **init_declarator** `* s = Attribute( name )`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L532) **if_statement** `if ( i )`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L534) **if_statement** `if ( s )`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L535) **assignment_expression** `*i = atoi( s )`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L535) **call_expression** `atoi( s )`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L538) **assignment_expression** `*i = 0`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L541) **return_statement** `return s;`


### TiXmlElement::Attribute — [L546–559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L546-L559)

`const std::string* TiXmlElement::Attribute( const std::string& name, int* i ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L548) **call_expression** `Attribute( name )`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L548) **init_declarator** `* s = Attribute( name )`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L549) **if_statement** `if ( i )`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L551) **if_statement** `if ( s )`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L552) **assignment_expression** `*i = atoi( s->c_str() )`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L552) **call_expression** `atoi( s->c_str() )`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L552) **call_expression** `s->c_str()`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L555) **assignment_expression** `*i = 0`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L558) **return_statement** `return s;`


### TiXmlElement::Attribute — [L563–576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L563-L576)

`const char* TiXmlElement::Attribute( const char* name, double* d ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L565) **call_expression** `Attribute( name )`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L565) **init_declarator** `* s = Attribute( name )`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L566) **if_statement** `if ( d )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L568) **if_statement** `if ( s )`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L569) **assignment_expression** `*d = atof( s )`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L569) **call_expression** `atof( s )`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L572) **assignment_expression** `*d = 0`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L575) **return_statement** `return s;`


### TiXmlElement::Attribute — [L580–593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L580-L593)

`const std::string* TiXmlElement::Attribute( const std::string& name, double* d ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L582) **call_expression** `Attribute( name )`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L582) **init_declarator** `* s = Attribute( name )`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L583) **if_statement** `if ( d )`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L585) **if_statement** `if ( s )`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L586) **assignment_expression** `*d = atof( s->c_str() )`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L586) **call_expression** `atof( s->c_str() )`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L586) **call_expression** `s->c_str()`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L589) **assignment_expression** `*d = 0`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L592) **return_statement** `return s;`


### TiXmlElement::QueryIntAttribute — [L597–603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L597-L603)

`int TiXmlElement::QueryIntAttribute( const char* name, int* ival ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L599) **call_expression** `attributeSet.Find( name )`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L599) **init_declarator** `* node = attributeSet.Find( name )`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L600) **if_statement** `if ( !node )`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L600) **unary_expression** `!node`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L601) **return_statement** `return TIXML_NO_ATTRIBUTE;`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L602) **call_expression** `node->QueryIntValue( ival )`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L602) **return_statement** `return node->QueryIntValue( ival );`


### TiXmlElement::QueryIntAttribute — [L607–613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L607-L613)

`int TiXmlElement::QueryIntAttribute( const std::string& name, int* ival ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L609) **call_expression** `attributeSet.Find( name )`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L609) **init_declarator** `* node = attributeSet.Find( name )`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L610) **if_statement** `if ( !node )`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L610) **unary_expression** `!node`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L611) **return_statement** `return TIXML_NO_ATTRIBUTE;`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L612) **call_expression** `node->QueryIntValue( ival )`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L612) **return_statement** `return node->QueryIntValue( ival );`


### TiXmlElement::QueryDoubleAttribute — [L617–623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L617-L623)

`int TiXmlElement::QueryDoubleAttribute( const char* name, double* dval ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L619) **call_expression** `attributeSet.Find( name )`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L619) **init_declarator** `* node = attributeSet.Find( name )`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L620) **if_statement** `if ( !node )`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L620) **unary_expression** `!node`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L621) **return_statement** `return TIXML_NO_ATTRIBUTE;`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L622) **call_expression** `node->QueryDoubleValue( dval )`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L622) **return_statement** `return node->QueryDoubleValue( dval );`


### TiXmlElement::QueryDoubleAttribute — [L627–633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L627-L633)

`int TiXmlElement::QueryDoubleAttribute( const std::string& name, double* dval ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L629) **call_expression** `attributeSet.Find( name )`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L629) **init_declarator** `* node = attributeSet.Find( name )`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L630) **if_statement** `if ( !node )`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L630) **unary_expression** `!node`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L631) **return_statement** `return TIXML_NO_ATTRIBUTE;`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L632) **call_expression** `node->QueryDoubleValue( dval )`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L632) **return_statement** `return node->QueryDoubleValue( dval );`


### TiXmlElement::SetAttribute — [L637–646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L637-L646)

`void TiXmlElement::SetAttribute( const char * name, int val )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L641) **call_expression** `TIXML_SNPRINTF( buf, sizeof(buf), "<string>", val )`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L641) **sizeof_expression** `sizeof(buf)`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L643) **call_expression** `sprintf( buf, "<string>", val )`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L645) **call_expression** `SetAttribute( name, buf )`


### TiXmlElement::SetAttribute — [L650–655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L650-L655)

`void TiXmlElement::SetAttribute( const std::string& name, int val )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L653) **binary_expression** `oss << val`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L654) **call_expression** `SetAttribute( name, oss.str() )`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L654) **call_expression** `oss.str()`


### TiXmlElement::SetDoubleAttribute — [L659–668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L659-L668)

`void TiXmlElement::SetDoubleAttribute( const char * name, double val )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L663) **call_expression** `TIXML_SNPRINTF( buf, sizeof(buf), "<string>", val )`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L663) **sizeof_expression** `sizeof(buf)`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L665) **call_expression** `sprintf( buf, "<string>", val )`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L667) **call_expression** `SetAttribute( name, buf )`


### TiXmlElement::SetAttribute — [L671–698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L671-L698)

`void TiXmlElement::SetAttribute( const char * cname, const char * cvalue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L677) **init_declarator** `* _name = cname`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L678) **init_declarator** `* _value = cvalue`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L681) **call_expression** `attributeSet.Find( _name )`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L681) **init_declarator** `* node = attributeSet.Find( _name )`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L682) **if_statement** `if ( node )`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L684) **call_expression** `node->SetValue( _value )`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L685) **return_statement** `return;`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L688) **init_declarator** `* attrib = new TiXmlAttribute( cname, cvalue )`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L688) **new_expression** `new TiXmlAttribute( cname, cvalue )`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L689) **if_statement** `if ( attrib )`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L691) **call_expression** `attributeSet.Add( attrib )`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L695) **call_expression** `GetDocument()`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L695) **init_declarator** `* document = GetDocument()`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L696) **call_expression** `document->SetError( TIXML_ERROR_OUT_OF_MEMORY, 0, 0, TIXML_ENCODING_UNKNOWN )`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L696) **if_statement** `if ( document )`


### TiXmlElement::SetAttribute — [L702–721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L702-L721)

`void TiXmlElement::SetAttribute( const std::string& name, const std::string& _value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L704) **call_expression** `attributeSet.Find( name )`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L704) **init_declarator** `* node = attributeSet.Find( name )`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L705) **if_statement** `if ( node )`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L707) **call_expression** `node->SetValue( _value )`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L708) **return_statement** `return;`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L711) **init_declarator** `* attrib = new TiXmlAttribute( name, _value )`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L711) **new_expression** `new TiXmlAttribute( name, _value )`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L712) **if_statement** `if ( attrib )`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L714) **call_expression** `attributeSet.Add( attrib )`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L718) **call_expression** `GetDocument()`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L718) **init_declarator** `* document = GetDocument()`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L719) **call_expression** `document->SetError( TIXML_ERROR_OUT_OF_MEMORY, 0, 0, TIXML_ENCODING_UNKNOWN )`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L719) **if_statement** `if ( document )`


### TiXmlElement::Print — [L725–775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L725-L775)

`void TiXmlElement::Print( FILE* cfile, int depth ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L728) **call_expression** `assert( cfile )`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L729) **assignment_expression** `i=0`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L729) **binary_expression** `i<depth`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L729) **for_statement** `for ( i=0; i<depth; i++ )`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L729) **update_expression** `i++`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L730) **call_expression** `fprintf( cfile, "<string>" )`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L733) **call_expression** `fprintf( cfile, "<string>", value.c_str() )`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L733) **call_expression** `value.c_str()`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L736) **assignment_expression** `attrib = attrib->Next()`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L736) **assignment_expression** `attrib = attributeSet.First()`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L736) **call_expression** `attrib->Next()`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L736) **call_expression** `attributeSet.First()`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L736) **for_statement** `for ( attrib = attributeSet.First(); attrib; attrib = attrib->Next() )`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L738) **call_expression** `fprintf( cfile, "<string>" )`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L739) **call_expression** `attrib->Print( cfile, depth )`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L747) **if_statement** `if ( !firstChild )`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L747) **unary_expression** `!firstChild`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L749) **call_expression** `fprintf( cfile, "<string>" )`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L751) **binary_expression** `firstChild == lastChild`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L751) **binary_expression** `firstChild == lastChild && firstChild->ToText()`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L751) **call_expression** `firstChild->ToText()`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L751) **if_statement** `if ( firstChild == lastChild && firstChild->ToText() )`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L753) **call_expression** `fprintf( cfile, "<string>" )`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L754) **binary_expression** `depth + 1`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L754) **call_expression** `firstChild->Print( cfile, depth + 1 )`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L755) **call_expression** `fprintf( cfile, "<string>", value.c_str() )`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L755) **call_expression** `value.c_str()`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L759) **call_expression** `fprintf( cfile, "<string>" )`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L761) **assignment_expression** `node = firstChild`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L761) **assignment_expression** `node=node->NextSibling()`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L761) **call_expression** `node->NextSibling()`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L761) **for_statement** `for ( node = firstChild; node; node=node->NextSibling() )`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L763) **call_expression** `node->ToText()`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L763) **if_statement** `if ( !node->ToText() )`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L763) **unary_expression** `!node->ToText()`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L765) **call_expression** `fprintf( cfile, "<string>" )`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L767) **binary_expression** `depth+1`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L767) **call_expression** `node->Print( cfile, depth+1 )`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L769) **call_expression** `fprintf( cfile, "<string>" )`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L770) **assignment_expression** `i=0`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L770) **binary_expression** `i<depth`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L770) **for_statement** `for( i=0; i<depth; ++i )`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L770) **update_expression** `++i`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L771) **call_expression** `fprintf( cfile, "<string>" )`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L773) **call_expression** `fprintf( cfile, "<string>", value.c_str() )`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L773) **call_expression** `value.c_str()`


### TiXmlElement::PrintData — [L777–829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L777-L829)

`void TiXmlElement::PrintData( TIXML_STRING& data, int depth )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L781) **assignment_expression** `i=0`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L781) **binary_expression** `i<depth`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L781) **for_statement** `for ( i=0; i<depth; i++ )`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L781) **update_expression** `i++`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L782) **assignment_expression** `data += "<string>"`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L785) **assignment_expression** `data += "<string>"`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L785) **assignment_expression** `data += value`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L788) **assignment_expression** `attrib = attrib->Next()`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L788) **assignment_expression** `attrib = attributeSet.First()`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L788) **call_expression** `attrib->Next()`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L788) **call_expression** `attributeSet.First()`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L788) **for_statement** `for ( attrib = attributeSet.First(); attrib; attrib = attrib->Next() )`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L790) **assignment_expression** `data += "<string>"`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L791) **call_expression** `attrib->PrintData( data, depth )`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L799) **if_statement** `if ( !firstChild )`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L799) **unary_expression** `!firstChild`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L801) **assignment_expression** `data += "<string>"`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L803) **binary_expression** `firstChild == lastChild`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L803) **binary_expression** `firstChild == lastChild && firstChild->ToText()`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L803) **call_expression** `firstChild->ToText()`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L803) **if_statement** `if ( firstChild == lastChild && firstChild->ToText() )`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L805) **assignment_expression** `data += "<string>"`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L806) **binary_expression** `depth + 1`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L806) **call_expression** `firstChild->PrintData( data, depth + 1 )`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L808) **assignment_expression** `data += "<string>"`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L808) **assignment_expression** `data += value`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L812) **assignment_expression** `data += "<string>"`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L814) **assignment_expression** `node = firstChild`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L814) **assignment_expression** `node=node->NextSibling()`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp#L814) **call_expression** `node->NextSibling()`
