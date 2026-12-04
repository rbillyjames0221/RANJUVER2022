# RanSource/Lib_Engine/DxEffect/ShaderConstant.h

Source: [RanSource/Lib_Engine/DxEffect/ShaderConstant.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h)

- Encoding: `cp949`; lines: 32
- Parsed function definitions: 0; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L2-L3) **preproc_def** `#define _SHADERCONSTANT_H__INCLUDED_`
- [L4–5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L4-L5) **preproc_def** `#define VSC_MATWVP_01 (0)`
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L5-L6) **preproc_def** `#define VSC_MATWVP_02 (4)`
- [L7–8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L7-L8) **preproc_def** `#define VSC_CAMERAPOSITION (8)`
- [L8–9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L8-L9) **preproc_def** `#define VSC_MATRIAL (9) // 물체에 디퓨즈 값`
- [L10–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L10-L11) **preproc_def** `#define VSC_LIGHTDIRECT_VIEW (10)`
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L11-L12) **preproc_def** `#define VSC_LIGHTDIRECT (11)`
- [L12–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L12-L13) **preproc_def** `#define VSC_LIGHTDIFFUSE (12)`
- [L13–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L13-L14) **preproc_def** `#define VSC_LIGHTAMBIENT (13)`
- [L15–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L15-L16) **preproc_def** `#define VSC_PLIGHTPOS01 (14)`
- [L16–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L16-L17) **preproc_def** `#define VSC_PLIGHTDIFF01 (15)`
- [L18–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L18-L19) **preproc_def** `#define VSC_PLIGHTPOS02 (16)`
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L19-L20) **preproc_def** `#define VSC_PLIGHTDIFF02 (17)`
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L21-L22) **preproc_def** `#define VSC_PLIGHTPOS03 (18)`
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L22-L23) **preproc_def** `#define VSC_PLIGHTDIFF03 (19)`
- [L24–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L24-L25) **preproc_def** `#define VSC_FOG (20)`
- [L26–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L26-L27) **preproc_def** `#define VSC_CUSTOM_0 (21)`
- [L27–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L27-L28) **preproc_def** `#define VSC_CUSTOM_1 (22)`
- [L29–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L29-L30) **preproc_def** `#define VSC_SKIN_DEFAULT (23) // {1, 0, 0.5, 765.01}; // 매트릭스로 움직일때 쓰인다.`
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L30-L31) **preproc_def** `#define VSC_SKIN_PALETTE (24) // 이후 값은 건들지 마시오. 써야 함. 매일 바뀔수 있음.`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L1) `#if !defined(_SHADERCONSTANT_H__INCLUDED_)`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L2) `#define _SHADERCONSTANT_H__INCLUDED_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L4) `#define VSC_MATWVP_01 (0)`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L5) `#define VSC_MATWVP_02 (4)`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L7) `#define VSC_CAMERAPOSITION (8)`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L8) `#define VSC_MATRIAL (9)`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L10) `#define VSC_LIGHTDIRECT_VIEW (10)`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L11) `#define VSC_LIGHTDIRECT (11)`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L12) `#define VSC_LIGHTDIFFUSE (12)`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L13) `#define VSC_LIGHTAMBIENT (13)`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L15) `#define VSC_PLIGHTPOS01 (14)`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L16) `#define VSC_PLIGHTDIFF01 (15)`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L18) `#define VSC_PLIGHTPOS02 (16)`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L19) `#define VSC_PLIGHTDIFF02 (17)`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L21) `#define VSC_PLIGHTPOS03 (18)`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L22) `#define VSC_PLIGHTDIFF03 (19)`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L24) `#define VSC_FOG (20)`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L26) `#define VSC_CUSTOM_0 (21)`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L27) `#define VSC_CUSTOM_1 (22)`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L29) `#define VSC_SKIN_DEFAULT (23)`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L30) `#define VSC_SKIN_PALETTE (24)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L32) `#endif`

## Global, member initializer and inline expression evidence
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h#L1) **unary_expression** `!defined(_SHADERCONSTANT_H__INCLUDED_)`
