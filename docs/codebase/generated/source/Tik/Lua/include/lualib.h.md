# RanSource/Tik/Lua/include/lualib.h

Source: [RanSource/Tik/Lua/include/lualib.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h)

- Encoding: `utf-8-sig`; lines: 56
- Parsed function definitions: 0; syntax errors: 7
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L10) `lua.h` — relative-exact: [RanSource/Tik/Lua/include/lua.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lua.h)

## Types, fields, declarations, enumerators and macros
- [L9–10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L9-L10) **preproc_def** `#define lualib_h`
- [L15–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L15-L16) **preproc_def** `#define LUALIB_API LUA_API`
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L19-L20) **preproc_def** `#define LUA_COLIBNAME "<string>"`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L20) **declaration** `LUALIB_API int luaopen_base (lua_State *L);`
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L22-L23) **preproc_def** `#define LUA_TABLIBNAME "<string>"`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L23) **declaration** `LUALIB_API int luaopen_table (lua_State *L);`
- [L25–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L25-L26) **preproc_def** `#define LUA_IOLIBNAME "<string>"`
- [L26–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L26-L27) **preproc_def** `#define LUA_OSLIBNAME "<string>"`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L27) **declaration** `LUALIB_API int luaopen_io (lua_State *L);`
- [L29–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L29-L30) **preproc_def** `#define LUA_STRLIBNAME "<string>"`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L30) **declaration** `LUALIB_API int luaopen_string (lua_State *L);`
- [L32–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L32-L33) **preproc_def** `#define LUA_MATHLIBNAME "<string>"`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L33) **declaration** `LUALIB_API int luaopen_math (lua_State *L);`
- [L35–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L35-L36) **preproc_def** `#define LUA_DBLIBNAME "<string>"`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L36) **declaration** `LUALIB_API int luaopen_debug (lua_State *L);`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L39) **declaration** `LUALIB_API int luaopen_loadlib (lua_State *L);`
- [L44–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L44-L45) **preproc_function_def** `#define lua_assert(c) /* empty */`
- [L49–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L49-L50) **preproc_def** `#define lua_baselibopen luaopen_base`
- [L50–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L50-L51) **preproc_def** `#define lua_tablibopen luaopen_table`
- [L51–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L51-L52) **preproc_def** `#define lua_iolibopen luaopen_io`
- [L52–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L52-L53) **preproc_def** `#define lua_strlibopen luaopen_string`
- [L53–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L53-L54) **preproc_def** `#define lua_mathlibopen luaopen_math`
- [L54–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L54-L55) **preproc_def** `#define lua_dblibopen luaopen_debug`

## Conditional compilation and directives
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L8) `#ifndef lualib_h`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L9) `#define lualib_h`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L14) `#ifndef LUALIB_API`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L15) `#define LUALIB_API LUA_API`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L16) `#endif`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L19) `#define LUA_COLIBNAME "<string>"`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L22) `#define LUA_TABLIBNAME "<string>"`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L25) `#define LUA_IOLIBNAME "<string>"`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L26) `#define LUA_OSLIBNAME "<string>"`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L29) `#define LUA_STRLIBNAME "<string>"`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L32) `#define LUA_MATHLIBNAME "<string>"`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L35) `#define LUA_DBLIBNAME "<string>"`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L43) `#ifndef lua_assert`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L44) `#define lua_assert(c)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L45) `#endif`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L49) `#define lua_baselibopen luaopen_base`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L50) `#define lua_tablibopen luaopen_table`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L51) `#define lua_iolibopen luaopen_io`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L52) `#define lua_strlibopen luaopen_string`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L53) `#define lua_mathlibopen luaopen_math`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L54) `#define lua_dblibopen luaopen_debug`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L56) `#endif`

## Lexical fallback (review macro or parser coverage)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L20) `LUALIB_API int luaopen_base (lua_State *L);`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L23) `LUALIB_API int luaopen_table (lua_State *L);`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L27) `LUALIB_API int luaopen_io (lua_State *L);`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L30) `LUALIB_API int luaopen_string (lua_State *L);`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L33) `LUALIB_API int luaopen_math (lua_State *L);`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L36) `LUALIB_API int luaopen_debug (lua_State *L);`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L39) `LUALIB_API int luaopen_loadlib (lua_State *L);`

## Parser issue locations
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L20) ERROR
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L23) ERROR
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L27) ERROR
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L30) ERROR
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L33) ERROR
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L36) ERROR
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h#L39) ERROR
