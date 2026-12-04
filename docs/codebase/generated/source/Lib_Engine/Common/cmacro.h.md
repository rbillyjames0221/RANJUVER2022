# RanSource/Lib_Engine/Common/cmacro.h

Source: [RanSource/Lib_Engine/Common/cmacro.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/cmacro.h)

- Encoding: `utf-8-sig`; lines: 15
- Parsed function definitions: 1; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L9–10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/cmacro.h#L9-L10) **preproc_function_def** `#define UNIQUE_VAR(x) safety_limit##x`
- [L10–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/cmacro.h#L10-L14) **preproc_function_def** `#define _while_limit(a,b,c) \ GASSERT(b>0"<string>");\ int UNIQUE_VAR(c)=b;\ while(a&&while_assert(--UNIQUE_VAR(c)>=0))`
- [L15–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/cmacro.h#L15-L16) **preproc_function_def** `#define while_limit(a,b) _while_limit(a,b,__COUNTER__)`

## Conditional compilation and directives
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/cmacro.h#L9) `#define UNIQUE_VAR(x) safety_limit##x`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/cmacro.h#L10) `#define _while_limit(a,b,c) \`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/cmacro.h#L15) `#define while_limit(a,b) _while_limit(a,b,__COUNTER__)`

## Function list
- [L3–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/cmacro.h#L3-L7) `static bool while_assert ( bool a )` → [`while_assert`](../../../symbols/f5.md#sym-f58a69ba6079803c3bcdc51fe97afbd1871f6658)

### while_assert — [L3–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/cmacro.h#L3-L7)

`static bool while_assert ( bool a )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/cmacro.h#L5) **binary_expression** `a && "<string>"`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/cmacro.h#L5) **call_expression** `GASSERT ( a && "<string>" )`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/cmacro.h#L6) **return_statement** `return (a);`

## Call-name cross-reference candidates
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/cmacro.h#L5)

## Lexical fallback (review macro or parser coverage)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/cmacro.h#L12) `int UNIQUE_VAR(c)=b;\`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/cmacro.h#L13) `while(a&&while_assert(--UNIQUE_VAR(c)>=0))`
