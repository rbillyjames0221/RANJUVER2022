# RanSource/BugTrap/VersionInfoString.h

Source: [RanSource/BugTrap/VersionInfoString.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/VersionInfoString.h)

- Encoding: `utf-16`; lines: 14
- Parsed function definitions: 0; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/VersionInfoString.h#L2) `VersionInfo.h` — relative-exact: [RanSource/BugTrap/VersionInfo.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/VersionInfo.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/VersionInfoString.h#L6) `tchar.h` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L4–5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/VersionInfoString.h#L4-L5) **preproc_function_def** `#define STRINGIZE2(s) #s`
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/VersionInfoString.h#L5-L6) **preproc_function_def** `#define STRINGIZE(s) STRINGIZE2(s)`
- [L7–8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/VersionInfoString.h#L7-L8) **preproc_def** `#define VER_FILE_VERSION VERSION_MAJOR, VERSION_MINOR, REVISION_NUMBER, BUILD_NUMBER`
- [L8–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/VersionInfoString.h#L8-L12) **preproc_def** `#define VER_FILE_VERSION_STR _T(STRINGIZE(VERSION_MAJOR)) \ _T("<string>") _T(STRINGIZE(VERSION_MINOR)) \ _T("<string>") _T(STRINGIZE(REVISION_NUMBER)) \ _T("<string>") _T(STRINGIZE(BUILD_NUMBER))`
- [L13–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/VersionInfoString.h#L13-L14) **preproc_def** `#define VER_PRODUCT_VERSION VER_FILE_VERSION`
- [L14–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/VersionInfoString.h#L14-L15) **preproc_def** `#define VER_PRODUCT_VERSION_STR VER_FILE_VERSION_STR`

## Conditional compilation and directives
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/VersionInfoString.h#L4) `#define STRINGIZE2(s) #s`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/VersionInfoString.h#L5) `#define STRINGIZE(s) STRINGIZE2(s)`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/VersionInfoString.h#L7) `#define VER_FILE_VERSION VERSION_MAJOR, VERSION_MINOR, REVISION_NUMBER, BUILD_NUMBER`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/VersionInfoString.h#L8) `#define VER_FILE_VERSION_STR _T(STRINGIZE(VERSION_MAJOR)) \`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/VersionInfoString.h#L13) `#define VER_PRODUCT_VERSION VER_FILE_VERSION`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/VersionInfoString.h#L14) `#define VER_PRODUCT_VERSION_STR VER_FILE_VERSION_STR`
