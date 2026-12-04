# RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h

Source: [RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h)

- Encoding: `cp949`; lines: 66
- Parsed function definitions: 5; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L2) `./DxEffectSingleType.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/Single/DxEffectSingleType.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectSingleType.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L4) `../../DxOctree/DxLandMan.h` — relative-exact: [RanSource/Lib_Engine/DxOctree/DxLandMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxLandMan.h)

## Types, fields, declarations, enumerators and macros
- [L7–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L7-L25) **struct_specifier** `DxEffSingleType`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L9) **field_declaration** `DWORD TYPEID;`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L10) **field_declaration** `char NAME[MAX_PATH];`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L12) **field_declaration** `DxEffSingleType *pNext;`
- [L32–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L32-L64) **class_specifier** `DxEffSingleMan`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L35) **field_declaration** `void RegistType ( const DWORD TypeID, const char *Name );`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L38) **field_declaration** `DxEffSingleType *pEffectTypeList;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L44) **field_declaration** `DxLandMan* m_pLandMan;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L51) **field_declaration** `HRESULT OneTimeSceneInit();`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L52) **field_declaration** `HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L53) **field_declaration** `HRESULT InvalidateDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L54) **field_declaration** `HRESULT FinalCleanup();`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L57) **declaration** `DxEffSingleMan(void);`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L60) **declaration** `~DxEffSingleMan(void);`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L63) **field_declaration** `static DxEffSingleMan& GetInstance();`

## Function list
- [L14–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L14-L19) `DxEffSingleType() : TYPEID(0xffffffff), pNext(NULL)` → [`DxEffSingleType`](../../../../symbols/88.md#sym-88811e2b58fc49fb6cfd805e17e10f29b78676e8)
- [L21–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L21-L24) `~DxEffSingleType ()` → [`~DxEffSingleType`](../../../../symbols/46.md#sym-46fe80bfb4d95a64633c607dfc6be395beb03e45)
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L41) `DxEffSingleType* GetEffectList ()` → [`GetEffectList`](../../../../symbols/ca.md#sym-ca56b849520e6b534bbab2e5b49b326c95e45545)
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L47) `void SetLandMan ( DxLandMan* pLandMan )` → [`SetLandMan`](../../../../symbols/47.md#sym-47c4ab5ed0cfc7cf6eeee01d6890c21894423c8c)
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L48) `DxLandMan* GetLandMan ()` → [`GetLandMan`](../../../../symbols/25.md#sym-254250d40385eee2407b6f59faa28de1d748b0cf)

### DxEffSingleType — [L14–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L14-L19)

`DxEffSingleType() : TYPEID(0xffffffff), pNext(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L18) **binary_expression** `sizeof(char)*MAX_PATH`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L18) **call_expression** `memset( NAME, 0, sizeof(char)*MAX_PATH )`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L18) **sizeof_expression** `sizeof(char)`

### ~DxEffSingleType — [L21–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L21-L24)

`~DxEffSingleType ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L23) **call_expression** `SAFE_DELETE(pNext)`

### GetEffectList — [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L41)

`DxEffSingleType* GetEffectList ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L41) **return_statement** `return pEffectTypeList;`

### SetLandMan — [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L47)

`void SetLandMan ( DxLandMan* pLandMan )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L47) **assignment_expression** `m_pLandMan = pLandMan`

### GetLandMan — [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L48)

`DxLandMan* GetLandMan ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L48) **return_statement** `return m_pLandMan;`

## Call-name cross-reference candidates
- [`SAFE_DELETE`](../../../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L23)
- [`memset`](../../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L18)

## Lexical fallback (review macro or parser coverage)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L12) `DxEffSingleType *pNext;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L35) `void RegistType ( const DWORD TypeID, const char *Name );`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L38) `DxEffSingleType *pEffectTypeList;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h#L44) `DxLandMan* m_pLandMan;`
