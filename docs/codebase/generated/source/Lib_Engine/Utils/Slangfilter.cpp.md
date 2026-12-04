# RanSource/Lib_Engine/Utils/Slangfilter.cpp

Source: [RanSource/Lib_Engine/Utils/Slangfilter.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp)

- Encoding: `cp949`; lines: 292
- Parsed function definitions: 17; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L9) `SlangFilter.h` — relative-casefold: [RanSource/Lib_Engine/Utils/Slangfilter.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L10) `map` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L16–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L16-L17) **preproc_def** `#define VN_ALPHA 7 // vietnam alphavet num`
- [L17–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L17-L18) **preproc_def** `#define VN_CODEPAGE 1258 // vitenam code page`
- [L27–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L27-L78) **class_specifier** `SlangNode`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L31) **field_declaration** `bool m_bLeafNode;`
- [L85–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L85-L93) **struct_specifier** `SlangFilter::IMPL`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L87) **field_declaration** `SlangNode* pRoot;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L89) **field_declaration** `static const wstring s_Punctuations;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L96) **declaration** `const wstring SlangFilter::IMPL::s_Punctuations = L"<string>";`

## Conditional compilation and directives
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L16) `#define VN_ALPHA 7`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L17) `#define VN_CODEPAGE 1258`

## Function list
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L36) `SlangNode() : m_bLeafNode(false)` → [`SlangNode`](../../../symbols/07.md#sym-07341844a136eca7442e41f447c0acd5bf15bf50)
- [L39–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L39-L47) `~SlangNode()` → [`~SlangNode`](../../../symbols/5e.md#sym-5e5dc6f900465c93973278ac0fac915663a1e788)
- [L55–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L55-L59) `SlangNode* findChild(size_t idx) const` → [`findChild`](../../../symbols/83.md#sym-8369a2c6a5b9a6e22aef8b015ae8d2593634fb85)
- [L64–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L64-L71) `SlangNode* addChild(size_t idx)` → [`addChild`](../../../symbols/f1.md#sym-f178708ceb48db8e31d918f9be6c7ced2d669e50)
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L75) `bool isLeafNode() const` → [`isLeafNode`](../../../symbols/97.md#sym-97e3be00d492bb0f2cab27bdb1460e6107a10c67)
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L76) `void setLeafNode(bool value)` → [`setLeafNode`](../../../symbols/99.md#sym-99256ce1afaf7f4716c609b7e6f28eeb0a46f405)
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L91) `IMPL() : pRoot(new SlangNode)` → [`IMPL`](../../../symbols/25.md#sym-2573b720a7d021bbd2b247005bc37dbc068df990)
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L92) `~IMPL()` → [`~IMPL`](../../../symbols/a8.md#sym-a871106b2187042dd8b3defe7232a6cd6a91548c)
- [L102–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L102-L106) `SlangFilter::SlangFilter() : m_pImpl(new IMPL) , m_nCodePage ( CP_ACP )` → [`SlangFilter`](../../../symbols/f0.md#sym-f05b7e96d0d3dd4e1364cfc9ac9e997f67390f8f)
- [L111–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L111-L114) `SlangFilter::~SlangFilter()` → [`~SlangFilter`](../../../symbols/ee.md#sym-eec854dbfe9585eb058eb73ed5e71cdcb6edd6a7)
- [L117–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L117-L122) `void SlangFilter::Init()` → [`Init`](../../../symbols/19.md#sym-19682bdb9185a5fa9d763d414d0443d3a0bc2456)
- [L130–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L130-L156) `std::wstring SlangFilter::filter(const std::wstring& original) const` → [`filter`](../../../symbols/4b.md#sym-4bb4ca75941b7bbc5bc6a12be44b22fc9c8d234e)
- [L164–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L164-L173) `bool SlangFilter::hasSlang(const std::wstring& original) const` → [`hasSlang`](../../../symbols/d8.md#sym-d86e515af9653e60adc03d9b5053798c57913868)
- [L179–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L179-L206) `void SlangFilter::addSlang(const std::wstring& slang)` → [`addSlang`](../../../symbols/e2.md#sym-e2a299bfd3f1c1142407b56762d9ddfc577550de)
- [L214–253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L214-L253) `size_t SlangFilter::match(const std::wstring& text) const` → [`match`](../../../symbols/ef.md#sym-ef5c844eab88bcaca779bd2f3ad67b573bbbbfca)
- [L260–263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L260-L263) `bool SlangFilter::isPunctutation(wchar_t c) const` → [`isPunctutation`](../../../symbols/78.md#sym-78f984992dde463da77e06bb74f9282bb75d1a5a)
- [L265–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L265-L292) `int ToUpperVN( int ch ) // 베트남어도 대문자로 변경해준다.` → [`ToUpperVN`](../../../symbols/ea.md#sym-eaa6a4a3eab4b30909924835381fe81de0ae4556)

### SlangNode — [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L36)

`SlangNode() : m_bLeafNode(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~SlangNode — [L39–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L39-L47)

`~SlangNode()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L42) **assignment_expression** `pos = begin()`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L42) **binary_expression** `pos != end()`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L42) **call_expression** `begin()`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L42) **call_expression** `end()`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L42) **for_statement** `for ( pos = begin(); pos != end(); ++pos)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L42) **update_expression** `++pos`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L44) **call_expression** `SAFE_DELETE(pos->second)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L46) **call_expression** `clear()`

### findChild — [L55–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L55-L59)

`SlangNode* findChild(size_t idx) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L58) **binary_expression** `itr != end()`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L58) **call_expression** `end()`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L58) **conditional_expression** `itr != end() ? itr->second : NULL`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L58) **return_statement** `return itr != end() ? itr->second : NULL;`

### addChild — [L64–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L64-L71)

`SlangNode* addChild(size_t idx)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L68) **assignment_expression** `itr = insert(value_type(idx, new SlangNode)).first`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L68) **binary_expression** `itr == end()`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L68) **call_expression** `end()`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L68) **call_expression** `insert(value_type(idx, new SlangNode))`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L68) **call_expression** `value_type(idx, new SlangNode)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L68) **if_statement** `if (itr == end())`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L68) **new_expression** `new SlangNode`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L70) **return_statement** `return itr->second;`

### isLeafNode — [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L75)

`bool isLeafNode() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L75) **return_statement** `return m_bLeafNode;`

### setLeafNode — [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L76)

`void setLeafNode(bool value)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L76) **assignment_expression** `m_bLeafNode = value`

### IMPL — [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L91)

`IMPL() : pRoot(new SlangNode)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L91) **new_expression** `new SlangNode`

### ~IMPL — [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L92)

`~IMPL()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L92) **call_expression** `SAFE_DELETE(pRoot)`

### SlangFilter::SlangFilter — [L102–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L102-L106)

`SlangFilter::SlangFilter() : m_pImpl(new IMPL) , m_nCodePage ( CP_ACP )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L103) **new_expression** `new IMPL`

### SlangFilter::~SlangFilter — [L111–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L111-L114)

`SlangFilter::~SlangFilter()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L113) **call_expression** `SAFE_DELETE(m_pImpl)`

### SlangFilter::Init — [L117–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L117-L122)

`void SlangFilter::Init()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L119) **call_expression** `SAFE_DELETE(m_pImpl)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L121) **assignment_expression** `m_pImpl = new IMPL`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L121) **new_expression** `new IMPL`

### SlangFilter::filter — [L130–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L130-L156)

`std::wstring SlangFilter::filter(const std::wstring& original) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L135) **binary_expression** `m_nCodePage != VN_CODEPAGE`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L135) **if_statement** `if ( m_nCodePage != VN_CODEPAGE )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L136) **call_expression** `text_upper.begin()`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L136) **call_expression** `text_upper.end()`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L136) **call_expression** `transform(text_upper.begin(), text_upper.end(), text_upper.begin(), toupper)`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L138) **call_expression** `text_upper.begin()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L138) **call_expression** `text_upper.end()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L138) **call_expression** `transform(text_upper.begin(), text_upper.end(), text_upper.begin(), ToUpperVN)`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L141) **binary_expression** `i<text_upper.size()`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L141) **call_expression** `text_upper.size()`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L141) **for_statement** `for (size_t i=0; i<text_upper.size();)`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L141) **init_declarator** `i=0`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L143) **binary_expression** `text_upper.size() - i`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L143) **call_expression** `match(text_upper.substr(i, text_upper.size() - i))`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L143) **call_expression** `text_upper.size()`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L143) **call_expression** `text_upper.substr(i, text_upper.size() - i)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L143) **init_declarator** `size = match(text_upper.substr(i, text_upper.size() - i))`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L144) **binary_expression** `size > 0`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L144) **if_statement** `if (size > 0)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L146) **call_expression** `std::wstring(size, "<string>")`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L146) **call_expression** `text.replace(i, size, std::wstring(size, "<string>"))`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L147) **assignment_expression** `i += size`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L151) **update_expression** `++i`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L155) **return_statement** `return text;`

### SlangFilter::hasSlang — [L164–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L164-L173)

`bool SlangFilter::hasSlang(const std::wstring& original) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L166) **binary_expression** `i<original.size()`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L166) **call_expression** `original.size()`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L166) **for_statement** `for (size_t i=0; i<original.size(); i++)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L166) **init_declarator** `i=0`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L166) **update_expression** `i++`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L168) **binary_expression** `match(original.substr(i, original.size() - i)) > 0`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L168) **binary_expression** `original.size() - i`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L168) **call_expression** `match(original.substr(i, original.size() - i))`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L168) **call_expression** `original.size()`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L168) **call_expression** `original.substr(i, original.size() - i)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L168) **if_statement** `if (match(original.substr(i, original.size() - i)) > 0)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L169) **return_statement** `return true;`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L172) **return_statement** `return false;`

### SlangFilter::addSlang — [L179–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L179-L206)

`void SlangFilter::addSlang(const std::wstring& slang)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L186) **binary_expression** `slang.size() > 256`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L186) **call_expression** `slang.size()`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L186) **if_statement** `if (slang.size() > 256 \|\| slang.find_first_of(IMPL::s_Punctuations) != std::wstring::npos)`
- [L186–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L186-L187) **binary_expression** `slang.size() > 256 \|\| slang.find_first_of(IMPL::s_Punctuations) != std::wstring::npos`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L187) **binary_expression** `slang.find_first_of(IMPL::s_Punctuations) != std::wstring::npos`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L187) **call_expression** `slang.find_first_of(IMPL::s_Punctuations)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L188) **return_statement** `return;`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L192) **binary_expression** `256+1`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L192) **init_declarator** `buf[256+1] = {0, }`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L193) **binary_expression** `sizeof(buf)-1`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L193) **call_expression** `_snwprintf((wchar_t*)buf, sizeof(buf)-1, L"<string>", slang.c_str())`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L193) **call_expression** `slang.c_str()`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L193) **cast_expression** `(wchar_t*)buf`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L193) **sizeof_expression** `sizeof(buf)`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L194) **assignment_expression** `buf[sizeof(buf)-1] = 0`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L194) **binary_expression** `sizeof(buf)-1`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L194) **sizeof_expression** `sizeof(buf)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L197) **init_declarator** `* pCurrent = m_pImpl->pRoot`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L198) **binary_expression** `i<slang.size()`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L198) **call_expression** `slang.size()`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L198) **for_statement** `for (size_t i=0; i<slang.size(); i++)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L198) **init_declarator** `i=0`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L198) **update_expression** `i++`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L201) **assignment_expression** `pCurrent = pCurrent->addChild((size_t)buf[i])`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L201) **call_expression** `pCurrent->addChild((size_t)buf[i])`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L201) **cast_expression** `(size_t)buf[i]`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L205) **call_expression** `pCurrent->setLeafNode(true)`

### SlangFilter::match — [L214–253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L214-L253)

`size_t SlangFilter::match(const std::wstring& text) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L216) **call_expression** `text.empty()`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L216) **if_statement** `if (text.empty())`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L216) **return_statement** `return 0;`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L217) **call_expression** `isPunctutation(text[0])`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L217) **if_statement** `if (isPunctutation(text[0]))`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L217) **return_statement** `return 0;`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L219) **init_declarator** `* pCurrent = m_pImpl->pRoot`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L220) **init_declarator** `i = 0`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L221) **init_declarator** `collect = -1`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L223) **binary_expression** `i < text.size()`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L223) **call_expression** `text.size()`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L223) **while_statement** `while (i < text.size())`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L227) **call_expression** `isPunctutation(text[i])`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L227) **if_statement** `if (isPunctutation(text[i]))`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L229) **update_expression** `i++`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L230) **continue_statement** `continue;`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L234) **cast_expression** `(size_t)((wchar_t)text[i])`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L234) **cast_expression** `(wchar_t)text[i]`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L234) **init_declarator** `idx = (size_t)((wchar_t)text[i])`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L235) **assignment_expression** `pCurrent = pCurrent->findChild(idx)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L235) **call_expression** `pCurrent->findChild(idx)`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L239) **binary_expression** `collect+1`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L239) **binary_expression** `pCurrent == NULL`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L239) **if_statement** `if (pCurrent == NULL)`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L239) **return_statement** `return collect+1;`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L242) **call_expression** `pCurrent->isLeafNode()`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L242) **if_statement** `if (pCurrent->isLeafNode())`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L244) **binary_expression** `i + 1`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L244) **binary_expression** `i == text.size()-1`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L244) **binary_expression** `text.size()-1`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L244) **call_expression** `text.size()`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L244) **if_statement** `if( i == text.size()-1 )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L244) **return_statement** `return i + 1;`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L245) **assignment_expression** `collect = static_cast<int>(i)`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L245) **call_expression** `static_cast<int>(i)`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L248) **update_expression** `i++`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L251) **binary_expression** `collect + 1`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L251) **return_statement** `return collect + 1;`

### SlangFilter::isPunctutation — [L260–263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L260-L263)

`bool SlangFilter::isPunctutation(wchar_t c) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L262) **binary_expression** `IMPL::s_Punctuations.find(c) != std::string::npos`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L262) **call_expression** `IMPL::s_Punctuations.find(c)`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L262) **return_statement** `return IMPL::s_Punctuations.find(c) != std::string::npos;`

### ToUpperVN — [L265–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L265-L292)

`int ToUpperVN( int ch ) // 베트남어도 대문자로 변경해준다.`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L267–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L267-L268) **init_declarator** `LowVN[VN_ALPHA] = { 0x0103, 0x00E2, 0x0111, 0x00EA, 0x00F4, 0x01A1, 0x01B0 }`
- [L270–271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L270-L271) **init_declarator** `UpperVN[VN_ALPHA] = { 0x0102, 0x00C2, 0x0110, 0x00CA, 0x00D4, 0x01A0, 0x01AF }`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L273) **binary_expression** `ch <= "<string>"`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L273) **binary_expression** `ch >= "<string>"`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L273) **binary_expression** `ch >= "<string>" && ch <= "<string>"`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L273) **if_statement** `if( ch >= "<string>" && ch <= "<string>" )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L275) **assignment_expression** `ch += ( "<string>" - "<string>" )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L275) **binary_expression** `"<string>" - "<string>"`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L277) **return_statement** `return ch;`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L281) **binary_expression** `i < VN_ALPHA`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L281) **for_statement** `for ( int i = 0; i < VN_ALPHA; ++i )`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L281) **init_declarator** `i = 0`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L281) **update_expression** `++i`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L283) **binary_expression** `ch == LowVN[i]`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L283) **if_statement** `if ( ch == LowVN[i] )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L285) **assignment_expression** `ch = UpperVN[i]`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L286) **return_statement** `return ch;`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L291) **return_statement** `return ch;`

## Global, member initializer and inline expression evidence
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L96) **init_declarator** `SlangFilter::IMPL::s_Punctuations = L"<string>"`

## Call-name cross-reference candidates
- [`SAFE_DELETE`](../../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L44), [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L92), [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L113), [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L119)
- [`_snwprintf`](../../../symbols/d6.md#sym-d61097f766321833faca27fc3765abccd55b16b2): [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L193)
- [`addChild`](../../../symbols/f1.md#sym-f178708ceb48db8e31d918f9be6c7ced2d669e50): [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L201)
- [`begin`](../../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L42), [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L136), [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L138)
- [`c_str`](../../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L193)
- [`clear`](../../../symbols/16.md#sym-168cbb2ea52b9e34d271accecfa7d7951e948a99): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L46)
- [`empty`](../../../symbols/ad.md#sym-ad87109bfff0765f4dd8cf4943b04d16a4070fea): [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L216)
- [`end`](../../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L42), [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L58), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L68), [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L136), [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L138)
- [`find`](../../../symbols/de.md#sym-ded8dae5786fb0e9e6ffb657401fd861ba2efe11): [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L262)
- [`findChild`](../../../symbols/83.md#sym-8369a2c6a5b9a6e22aef8b015ae8d2593634fb85): [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L235)
- [`find_first_of`](../../../symbols/f1.md#sym-f1676ea5c417c772dd1119afaf3acf98ac1e94d2): [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L187)
- [`insert`](../../../symbols/a2.md#sym-a26aafc1f521420b84a65c0884ceaff6c083f05b): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L68)
- [`isLeafNode`](../../../symbols/97.md#sym-97e3be00d492bb0f2cab27bdb1460e6107a10c67): [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L242)
- [`isPunctutation`](../../../symbols/78.md#sym-78f984992dde463da77e06bb74f9282bb75d1a5a): [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L217), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L227)
- [`match`](../../../symbols/ef.md#sym-ef5c844eab88bcaca779bd2f3ad67b573bbbbfca): [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L143), [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L168)
- [`replace`](../../../symbols/3c.md#sym-3cacc7bfac0a382c669a884c953d0401a689785d): [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L146)
- [`setLeafNode`](../../../symbols/99.md#sym-99256ce1afaf7f4716c609b7e6f28eeb0a46f405): [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L205)
- [`size`](../../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L141), [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L143), [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L166), [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L168), [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L186), [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L198), [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L223), [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L244)
- [`static_cast`](../../../symbols/b0.md#sym-b07a87de0d75e1f3a716ff5035e105216d98e310): [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L245)
- [`substr`](../../../symbols/72.md#sym-72face471a629a5739e9760b45e749a5dab417a1): [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L143), [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L168)
- [`transform`](../../../symbols/dd.md#sym-dd8ce13ad1ba5d660b1c242d9f2cb063a8429155): [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L136), [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L138)
- [`value_type`](../../../symbols/0e.md#sym-0ebf8f1d28d9c3c9a0b80679ff5380488bb341c2): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L68)
- [`wstring`](../../../symbols/7a.md#sym-7acc3544731ff7edf77bff5e45a6fd8dd128ab7c): [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L146)

## Lexical fallback (review macro or parser coverage)
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L27) `class SlangNode : public map<size_t, SlangNode*>`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L55) `SlangNode* findChild(size_t idx) const`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L64) `SlangNode* addChild(size_t idx)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L87) `SlangNode* pRoot;`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L137) `else`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L149) `else`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp#L279) `else`
