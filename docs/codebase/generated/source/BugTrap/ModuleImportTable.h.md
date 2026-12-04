# RanSource/BugTrap/ModuleImportTable.h

Source: [RanSource/BugTrap/ModuleImportTable.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h)

- Encoding: `utf-8-sig`; lines: 113
- Parsed function definitions: 8; syntax errors: 3
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L16) `Hash.h` — relative-exact: [RanSource/BugTrap/Hash.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Hash.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L18) `Globals.h` — relative-exact: [RanSource/BugTrap/Globals.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Globals.h)

## Types, fields, declarations, enumerators and macros
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L21) **type_definition** `typedef PTOP_LEVEL_EXCEPTION_FILTER (WINAPI *PFSetUnhandledExceptionFilter)(PTOP_LEVEL_EXCEPTION_FILTER pTopLevelExceptionFilter);`
- [L24–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L24-L56) **class_specifier** `CModuleImportTable`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L28) **declaration** `CModuleImportTable(void);`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L30) **declaration** `~CModuleImportTable(void);`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L32) **field_declaration** `void Override(HMODULE hModule);`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L34) **field_declaration** `void Restore(HMODULE hModule);`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L36) **field_declaration** `void Intercept(HMODULE hModule, BOOL bOverride);`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L38) **field_declaration** `void Clear(void);`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L40) **field_declaration** `PFSetUnhandledExceptionFilter GetOriginalProcAddress(void) const;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L44) **declaration** `CModuleImportTable(const CModuleImportTable& rModuleImportTable);`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L46) **field_declaration** `CModuleImportTable& operator=(const CModuleImportTable& rModuleImportTable);`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L49) **field_declaration** `static PTOP_LEVEL_EXCEPTION_FILTER WINAPI DummySetUnhandledExceptionFilter(PTOP_LEVEL_EXCEPTION_FILTER pTopLevelExceptionFilter);`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L52) **field_declaration** `void TraverseImportTables(HMODULE hModule, BOOL bOverride, size_t nNestedLevel);`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L55) **field_declaration** `CHash<HMODULE, PFSetUnhandledExceptionFilter> m_mapModuleEntries;`

## Function list
- [L58–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L58-L60) `inline CModuleImportTable::CModuleImportTable(void)` → [`CModuleImportTable`](../../symbols/22.md#sym-223af8c0ff103540f1c3cd4fd0f7424d76e4a81d)
- [L62–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L62-L65) `inline CModuleImportTable::~CModuleImportTable(void)` → [`~CModuleImportTable`](../../symbols/e3.md#sym-e3f0394d7c05d01f10efaf36930d5a112bd2ca9a)
- [L67–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L67-L70) `inline void CModuleImportTable::Clear(void)` → [`Clear`](../../symbols/71.md#sym-719ea396ad92e01b4757ec2b93bb1e5f270f771d)
- [L75–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L75-L78) `inline void CModuleImportTable::Override(HMODULE hModule)` → [`Override`](../../symbols/84.md#sym-84219262228fd04cf972a0330569bfde39825c30)
- [L83–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L83-L86) `inline void CModuleImportTable::Restore(HMODULE hModule)` → [`Restore`](../../symbols/3c.md#sym-3cbe6d6b9a8d1596bb5bca12e14d81c9e108a1a3)
- [L92–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L92-L95) `inline void CModuleImportTable::Intercept(HMODULE hModule, BOOL bOverride)` → [`Intercept`](../../symbols/bb.md#sym-bb14019570430bf6aedd1b6c89b80d0442cdce2f)
- [L101–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L101-L104) `inline PTOP_LEVEL_EXCEPTION_FILTER WINAPI CModuleImportTable::DummySetUnhandledExceptionFilter(PTOP_LEVEL_EXCEPTION_FILTER /*pTopLevelExceptionFilter*/)` → [`DummySetUnhandledExceptionFilter`](../../symbols/f3.md#sym-f37b1450e42da94546f3193da4b8b6390f8bf435)
- [L109–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L109-L113) `inline PFSetUnhandledExceptionFilter CModuleImportTable::GetOriginalProcAddress(void) const` → [`GetOriginalProcAddress`](../../symbols/27.md#sym-270168b16a769e08c022cfb2f15be8f473c4665f)

### CModuleImportTable::CModuleImportTable — [L58–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L58-L60)

`inline CModuleImportTable::CModuleImportTable(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CModuleImportTable::~CModuleImportTable — [L62–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L62-L65)

`inline CModuleImportTable::~CModuleImportTable(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L64) **call_expression** `Restore(NULL)`

### CModuleImportTable::Clear — [L67–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L67-L70)

`inline void CModuleImportTable::Clear(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L69) **call_expression** `m_mapModuleEntries.DeleteAll(true)`

### CModuleImportTable::Override — [L75–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L75-L78)

`inline void CModuleImportTable::Override(HMODULE hModule)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L77) **call_expression** `TraverseImportTables(hModule, TRUE, 0)`

### CModuleImportTable::Restore — [L83–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L83-L86)

`inline void CModuleImportTable::Restore(HMODULE hModule)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L85) **call_expression** `TraverseImportTables(hModule, FALSE, 0)`

### CModuleImportTable::Intercept — [L92–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L92-L95)

`inline void CModuleImportTable::Intercept(HMODULE hModule, BOOL bOverride)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L94) **call_expression** `TraverseImportTables(hModule, bOverride, 0)`

### CModuleImportTable::DummySetUnhandledExceptionFilter — [L101–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L101-L104)

`inline PTOP_LEVEL_EXCEPTION_FILTER WINAPI CModuleImportTable::DummySetUnhandledExceptionFilter(PTOP_LEVEL_EXCEPTION_FILTER /*pTopLevelExceptionFilter*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L103) **return_statement** `return NULL;`

### CModuleImportTable::GetOriginalProcAddress — [L109–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L109-L113)

`inline PFSetUnhandledExceptionFilter CModuleImportTable::GetOriginalProcAddress(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L111) **call_expression** `m_mapModuleEntries.Lookup(g_hInstance)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L111) **init_declarator** `* ppfnSetUnhandledExceptionFilter = m_mapModuleEntries.Lookup(g_hInstance)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L112) **binary_expression** `ppfnSetUnhandledExceptionFilter != NULL`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L112) **conditional_expression** `ppfnSetUnhandledExceptionFilter != NULL ? *ppfnSetUnhandledExceptionFilter : &SetUnhandledExceptionFilter`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L112) **return_statement** `return (ppfnSetUnhandledExceptionFilter != NULL ? *ppfnSetUnhandledExceptionFilter : &SetUnhandledExceptionFilter);`

## Call-name cross-reference candidates
- [`DeleteAll`](../../symbols/d0.md#sym-d0f7660eebfeaf540723ada3e5df0dfe8036ed06): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L69)
- [`Lookup`](../../symbols/70.md#sym-7015ab4fc4ea24735dbe884238cc1b54bf915eca): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L111)
- [`Restore`](../../symbols/3c.md#sym-3cbe6d6b9a8d1596bb5bca12e14d81c9e108a1a3): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L64)
- [`TraverseImportTables`](../../symbols/1a.md#sym-1a38260850c7f63d825ec0057a991a23f21fc31d): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L77), [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L85), [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L94)

## Lexical fallback (review macro or parser coverage)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L21) `typedef PTOP_LEVEL_EXCEPTION_FILTER (WINAPI *PFSetUnhandledExceptionFilter)(PTOP_LEVEL_EXCEPTION_FILTER pTopLevelExceptionFilter);`

## Parser issue locations
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L21) ERROR
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L49) ERROR
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h#L101) ERROR
