# RanSource/Lib_Engine/Meshs/DxMaterial.h

Source: [RanSource/Lib_Engine/Meshs/DxMaterial.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h)

- Encoding: `cp949`; lines: 122
- Parsed function definitions: 4; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L7) `string` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L9–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L9-L29) **struct_specifier** `DXMATERIAL`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L13) **enumerator** `FLAG_ALPHA_HARD = 0x0001`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L14) **enumerator** `FLAG_ALPHA_SOFT = 0x0002`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L17) **field_declaration** `DWORD dwFlags;`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L18) **field_declaration** `LPDIRECT3DTEXTUREQ pTexture;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L19) **field_declaration** `std::string strTexture;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L28) **field_declaration** `void RELEASE ();`
- [L31–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L31-L47) **struct_specifier** `DXMATERIAL_SPECULAR`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L33) **field_declaration** `BOOL bSpecUse;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L34) **field_declaration** `LPDIRECT3DTEXTUREQ pSpecTex;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L35) **field_declaration** `char szTexture[MAX_PATH];`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L36) **field_declaration** `char szSpecTex[MAX_PATH];`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L46) **declaration** `~DXMATERIAL_SPECULAR();`
- [L49–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L49-L63) **struct_specifier** `DXMATERIAL_CHAR_EFF_100`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L51) **field_declaration** `BOOL bEffUse;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L52) **field_declaration** `float fMaterial_Power;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L53) **field_declaration** `LPDIRECT3DTEXTUREQ pEffTex;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L54) **field_declaration** `char szTexture[MAX_PATH];`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L55) **field_declaration** `char szEffTex[MAX_PATH];`
- [L65–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L65-L91) **struct_specifier** `DXMATERIAL_CHAR_EFF`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L67) **field_declaration** `BOOL bEffUse;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L68) **field_declaration** `D3DMATERIALQ d3dMaterial;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L69) **field_declaration** `LPDIRECT3DTEXTUREQ pEffTex;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L70) **field_declaration** `char szTexture[MAX_PATH];`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L71) **field_declaration** `char szEffTex[MAX_PATH];`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L90) **declaration** `~DXMATERIAL_CHAR_EFF();`

## Function list
- [L21–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L21-L26) `DXMATERIAL () : dwFlags(NULL), pTexture(NULL)` → [`DXMATERIAL`](../../../symbols/3f.md#sym-3fbe48692090aa14e2911a3c4544d9877f15f87d)
- [L38–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L38-L44) `DXMATERIAL_SPECULAR () : bSpecUse(FALSE), pSpecTex(NULL)` → [`DXMATERIAL_SPECULAR`](../../../symbols/dd.md#sym-dd44333c53808b4fbed52024f5790f0bbf32c696)
- [L57–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L57-L62) `DXMATERIAL_CHAR_EFF_100() : pEffTex(NULL)` → [`DXMATERIAL_CHAR_EFF_100`](../../../symbols/b4.md#sym-b482ba0336dd04a89d42f7936be596ec1a417d43)
- [L73–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L73-L88) `DXMATERIAL_CHAR_EFF() : bEffUse(FALSE), pEffTex(NULL)` → [`DXMATERIAL_CHAR_EFF`](../../../symbols/5a.md#sym-5a9fba9601b3bc47bae0081d9068f59079bfeebf)

### DXMATERIAL — [L21–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L21-L26)

`DXMATERIAL () : dwFlags(NULL), pTexture(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L25) **assignment_expression** `strTexture = "<string>"`

### DXMATERIAL_SPECULAR — [L38–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L38-L44)

`DXMATERIAL_SPECULAR () : bSpecUse(FALSE), pSpecTex(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L42) **binary_expression** `sizeof(char) * (MAX_PATH)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L42) **call_expression** `memset(szTexture, 0, sizeof(char) * (MAX_PATH))`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L42) **sizeof_expression** `sizeof(char)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L43) **binary_expression** `sizeof(char) * (MAX_PATH)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L43) **call_expression** `memset(szSpecTex, 0, sizeof(char) * (MAX_PATH))`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L43) **sizeof_expression** `sizeof(char)`

### DXMATERIAL_CHAR_EFF_100 — [L57–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L57-L62)

`DXMATERIAL_CHAR_EFF_100() : pEffTex(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L60) **binary_expression** `sizeof(char) * (MAX_PATH)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L60) **call_expression** `memset(szTexture, 0, sizeof(char) * (MAX_PATH))`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L60) **sizeof_expression** `sizeof(char)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L61) **binary_expression** `sizeof(char) * (MAX_PATH)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L61) **call_expression** `memset(szEffTex, 0, sizeof(char) * (MAX_PATH))`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L61) **sizeof_expression** `sizeof(char)`

### DXMATERIAL_CHAR_EFF — [L73–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L73-L88)

`DXMATERIAL_CHAR_EFF() : bEffUse(FALSE), pEffTex(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L77) **assignment_expression** `d3dMaterial.Diffuse.r = 1.f`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L78) **assignment_expression** `d3dMaterial.Diffuse.g = 1.f`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L79) **assignment_expression** `d3dMaterial.Diffuse.b = 1.f`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L80) **assignment_expression** `d3dMaterial.Diffuse.a = 1.f`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L81) **assignment_expression** `d3dMaterial.Ambient = d3dMaterial.Diffuse`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L82) **assignment_expression** `d3dMaterial.Specular = d3dMaterial.Diffuse`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L83) **assignment_expression** `d3dMaterial.Emissive = d3dMaterial.Diffuse`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L84) **assignment_expression** `d3dMaterial.Power = 14.f`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L86) **binary_expression** `sizeof(char) * (MAX_PATH)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L86) **call_expression** `memset(szTexture, 0, sizeof(char) * (MAX_PATH))`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L86) **sizeof_expression** `sizeof(char)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L87) **binary_expression** `sizeof(char) * (MAX_PATH)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L87) **call_expression** `memset(szEffTex, 0, sizeof(char) * (MAX_PATH))`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L87) **sizeof_expression** `sizeof(char)`

## Call-name cross-reference candidates
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L42), [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L43), [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L60), [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L61), [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L86), [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L87)

## Lexical fallback (review macro or parser coverage)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L13) `FLAG_ALPHA_HARD = 0x0001,`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h#L14) `FLAG_ALPHA_SOFT = 0x0002,`
