# RanSource/Lib_Helper/StopWatch.cpp

Source: [RanSource/Lib_Helper/StopWatch.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp)

- Encoding: `cp949`; lines: 133
- Parsed function definitions: 7; syntax errors: 0
- Project membership: [RanSource/Lib_Helper/Lib_Helper.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Lib_Helper.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L1) `StdAfx.h` — relative-casefold: [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L2) `stopwatch.h` — relative-casefold: [RanSource/Lib_Helper/StopWatch.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L3) `iostream` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L6-L7) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L5) `#ifdef _DEBUG`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L6) `#define new DEBUG_NEW`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L7) `#endif`

## Function list
- [L9–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L9-L13) `CStopWatch& CStopWatch::GetInstance()` → [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9)
- [L15–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L15-L29) `CStopWatch::CStopWatch(void)` → [`CStopWatch`](../../symbols/5c.md#sym-5c69388143dc33e8c9afb71d308196cce8914144)
- [L31–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L31-L35) `CStopWatch::~CStopWatch(void)` → [`~CStopWatch`](../../symbols/30.md#sym-30959792d5fcda93726117e22f796db625cb86d7)
- [L37–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L37-L61) `void CStopWatch::start_clock(std::string name)` → [`start_clock`](../../symbols/9c.md#sym-9c751afd80f56725705a58fe83d973246e51cc9f)
- [L63–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L63-L83) `void CStopWatch::stop_clock(std::string name)` → [`stop_clock`](../../symbols/ab.md#sym-ab64b9f61ac382062cd3534b4a8669df1ecd8948)
- [L85–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L85-L110) `void CStopWatch::clock_moment_report(std::string name)` → [`clock_moment_report`](../../symbols/1c.md#sym-1cfa8ffc50dd616fba2eebae3787483ea2fb3459)
- [L112–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L112-L133) `void CStopWatch::clock_report(void)` → [`clock_report`](../../symbols/20.md#sym-20a83f67bc12a41201047f240e0fea29f7e9d11e)

### CStopWatch::GetInstance — [L9–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L9-L13)

`CStopWatch& CStopWatch::GetInstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L12) **return_statement** `return Instance;`

### CStopWatch::CStopWatch — [L15–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L15-L29)

`CStopWatch::CStopWatch(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L17) **call_expression** `oFile.open("<string>")`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L19) **if_statement** `if ( !oFile )`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L19) **unary_expression** `!oFile`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L21) **binary_expression** `std::cerr << "<string>"`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L21) **binary_expression** `std::cerr << "<string>" << std::endl`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L22) **call_expression** `exit ( EXIT_FAILURE )`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L25) **binary_expression** `oFile << "<string>"`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L25) **binary_expression** `oFile << "<string>" << std::endl`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L26) **binary_expression** `oFile << "<string>"`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L26) **binary_expression** `oFile << "<string>" << std::endl`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L27) **binary_expression** `oFile << "<string>"`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L27) **binary_expression** `oFile << "<string>" << std::endl`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L28) **binary_expression** `oFile << "<string>"`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L28) **binary_expression** `oFile << "<string>" << std::endl`

### CStopWatch::~CStopWatch — [L31–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L31-L35)

`CStopWatch::~CStopWatch(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L33) **call_expression** `clock_report()`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L34) **call_expression** `oFile.close()`

### CStopWatch::start_clock — [L37–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L37-L61)

`void CStopWatch::start_clock(std::string name)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L39) **call_expression** `m_ClockMap.find( name )`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L39) **init_declarator** `iter = m_ClockMap.find( name )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L40) **binary_expression** `iter == m_ClockMap.end()`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L40) **call_expression** `m_ClockMap.end()`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L40) **if_statement** `if ( iter == m_ClockMap.end() )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L42) **init_declarator** `clocktype = new Clock_Node`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L42) **new_expression** `new Clock_Node`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L43) **assignment_expression** `clocktype->count = 0`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L44) **assignment_expression** `clocktype->moment = 0`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L45) **assignment_expression** `clocktype->ticks = 0`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L46) **assignment_expression** `clocktype->clock_on = true`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L47) **assignment_expression** `clocktype->last_time = clock()`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L47) **call_expression** `clock()`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L49) **call_expression** `m_ClockMap.insert( std::make_pair(name, clocktype) )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L49) **call_expression** `std::make_pair(name, clocktype)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L51) **return_statement** `return ;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L53) **if_statement** `if ( iter->second->clock_on )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L55) **binary_expression** `std::cerr << "<string>"`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L55) **binary_expression** `std::cerr << "<string>" << name`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L55) **binary_expression** `std::cerr << "<string>" << name << "<string>"`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L55) **binary_expression** `std::cerr << "<string>" << name << "<string>" << std::endl`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L56) **return_statement** `return ;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L59) **assignment_expression** `iter->second->clock_on = true`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L60) **assignment_expression** `iter->second->last_time = clock()`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L60) **call_expression** `clock()`

### CStopWatch::stop_clock — [L63–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L63-L83)

`void CStopWatch::stop_clock(std::string name)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L65) **call_expression** `clock()`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L65) **init_declarator** `ticks = clock()`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L67) **call_expression** `m_ClockMap.find( name )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L67) **init_declarator** `iter = m_ClockMap.find( name )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L68) **binary_expression** `iter == m_ClockMap.end()`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L68) **call_expression** `m_ClockMap.end()`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L68) **if_statement** `if ( iter == m_ClockMap.end() )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L70) **binary_expression** `std::cerr << "<string>"`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L70) **binary_expression** `std::cerr << "<string>" << name`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L70) **binary_expression** `std::cerr << "<string>" << name << "<string>"`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L70) **binary_expression** `std::cerr << "<string>" << name << "<string>" << std::endl`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L71) **return_statement** `return ;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L73) **if_statement** `if ( !iter->second->clock_on )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L73) **unary_expression** `!iter->second->clock_on`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L75) **binary_expression** `std::cerr << "<string>"`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L75) **binary_expression** `std::cerr << "<string>" << name`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L75) **binary_expression** `std::cerr << "<string>" << name << "<string>"`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L75) **binary_expression** `std::cerr << "<string>" << name << "<string>" << std::endl`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L76) **return_statement** `return ;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L79) **assignment_expression** `iter->second->clock_on = false`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L80) **assignment_expression** `iter->second->moment = ticks - iter->second->last_time`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L80) **binary_expression** `ticks - iter->second->last_time`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L81) **assignment_expression** `iter->second->ticks += iter->second->moment`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L82) **binary_expression** `iter->second->moment != 0.0`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L82) **if_statement** `if( iter->second->moment != 0.0 )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L82) **update_expression** `++(iter->second->count)`

### CStopWatch::clock_moment_report — [L85–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L85-L110)

`void CStopWatch::clock_moment_report(std::string name)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L87) **call_expression** `clock()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L87) **init_declarator** `total = clock()`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L89) **call_expression** `m_ClockMap.find( name )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L89) **init_declarator** `iter = m_ClockMap.find( name )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L90) **binary_expression** `iter == m_ClockMap.end()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L90) **call_expression** `m_ClockMap.end()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L90) **if_statement** `if ( iter == m_ClockMap.end() )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L92) **binary_expression** `std::cerr << "<string>"`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L92) **binary_expression** `std::cerr << "<string>" << name`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L92) **binary_expression** `std::cerr << "<string>" << name << "<string>"`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L92) **binary_expression** `std::cerr << "<string>" << name << "<string>" << std::endl`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L93) **return_statement** `return ;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L95) **if_statement** `if ( iter->second->clock_on )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L97) **binary_expression** `std::cerr << "<string>"`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L97) **binary_expression** `std::cerr << "<string>" << iter->first`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L97) **binary_expression** `std::cerr << "<string>" << iter->first << "<string>"`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L97) **binary_expression** `std::cerr << "<string>" << iter->first << "<string>" << std::endl`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L98) **return_statement** `return ;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L101) **binary_expression** `iter->second->moment / static_cast<double>(CLOCKS_PER_SEC)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L101) **call_expression** `static_cast<double>(CLOCKS_PER_SEC)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L101) **init_declarator** `moment = iter->second->moment / static_cast<double>(CLOCKS_PER_SEC)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L103) **binary_expression** `moment >= 2.0`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L103) **binary_expression** `oFile << "<string>"`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L103) **if_statement** `if ( moment >= 2.0 )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L104) **binary_expression** `moment >= 0.5`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L104) **binary_expression** `oFile << "<string>"`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L104) **if_statement** `if ( moment >= 0.5 )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L105) **binary_expression** `moment >= 0.1`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L105) **binary_expression** `oFile << "<string>"`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L105) **if_statement** `if ( moment >= 0.1 )`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L106) **binary_expression** `moment == 0.0`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L106) **if_statement** `if ( moment == 0.0 )`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L106) **return_statement** `return ;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L108) **binary_expression** `oFile << "<string>"`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L108) **binary_expression** `oFile << "<string>" << iter->first`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L108) **binary_expression** `oFile << "<string>" << iter->first << "<string>"`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L108) **binary_expression** `oFile << "<string>" << iter->first << "<string>" << moment`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L108) **binary_expression** `oFile << "<string>" << iter->first << "<string>" << moment << "<string>"`
- [L108–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L108-L109) **binary_expression** `oFile << "<string>" << iter->first << "<string>" << moment << "<string>" << iter->second->moment / static_cast<double>(total) * 100.0`
- [L108–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L108-L109) **binary_expression** `oFile << "<string>" << iter->first << "<string>" << moment << "<string>" << iter->second->moment / static_cast<double>(total) * 100.0 << "<string>"`
- [L108–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L108-L109) **binary_expression** `oFile << "<string>" << iter->first << "<string>" << moment << "<string>" << iter->second->moment / static_cast<double>(total) * 100.0 << "<string>" << std::endl`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L109) **binary_expression** `iter->second->moment / static_cast<double>(total)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L109) **binary_expression** `iter->second->moment / static_cast<double>(total) * 100.0`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L109) **call_expression** `static_cast<double>(total)`

### CStopWatch::clock_report — [L112–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L112-L133)

`void CStopWatch::clock_report(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L114) **call_expression** `clock()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L114) **init_declarator** `total = clock()`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L116) **binary_expression** `oFile << "<string>"`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L116) **binary_expression** `oFile << "<string>" << std::endl`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L118) **call_expression** `m_ClockMap.begin()`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L118) **init_declarator** `iter = m_ClockMap.begin()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L119) **call_expression** `m_ClockMap.end()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L119) **init_declarator** `end = m_ClockMap.end()`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L121) **binary_expression** `iter != end`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L121) **for_statement** `for( ; iter != end ; ++iter )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L121) **update_expression** `++iter`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L123) **if_statement** `if ( iter->second->clock_on )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L124) **binary_expression** `std::cerr << "<string>"`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L124) **binary_expression** `std::cerr << "<string>" << iter->first`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L124) **binary_expression** `std::cerr << "<string>" << iter->first << "<string>"`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L124) **binary_expression** `std::cerr << "<string>" << iter->first << "<string>" << std::endl`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L126) **binary_expression** `oFile << "<string>"`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L126) **binary_expression** `oFile << "<string>" << iter->first`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L126) **binary_expression** `oFile << "<string>" << iter->first << "<string>"`
- [L126–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L126-L127) **binary_expression** `oFile << "<string>" << iter->first << "<string>" << iter->second->ticks / static_cast<double>(CLOCKS_PER_SEC) / iter->second->count`
- [L126–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L126-L127) **binary_expression** `oFile << "<string>" << iter->first << "<string>" << iter->second->ticks / static_cast<double>(CLOCKS_PER_SEC) / iter->second->count<< "<string>"`
- [L126–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L126-L128) **binary_expression** `oFile << "<string>" << iter->first << "<string>" << iter->second->ticks / static_cast<double>(CLOCKS_PER_SEC) / iter->second->count<< "<string>" << iter->second->ticks / static_cast<double>(CLOCKS_PER_SEC)`
- [L126–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L126-L128) **binary_expression** `oFile << "<string>" << iter->first << "<string>" << iter->second->ticks / static_cast<double>(CLOCKS_PER_SEC) / iter->second->count<< "<string>" << iter->second->ticks / static_cast<double>(CLOCKS_PER_SEC) << "<string>"`
- [L126–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L126-L129) **binary_expression** `oFile << "<string>" << iter->first << "<string>" << iter->second->ticks / static_cast<double>(CLOCKS_PER_SEC) / iter->second->count<< "<string>" << iter->second->ticks / static_cast<double>(CLOCKS_PER_SEC) << "<string>" << iter->second->ticks / static_cast<double>(total) * 100.0`
- [L126–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L126-L129) **binary_expression** `oFile << "<string>" << iter->first << "<string>" << iter->second->ticks / static_cast<double>(CLOCKS_PER_SEC) / iter->second->count<< "<string>" << iter->second->ticks / static_cast<double>(CLOCKS_PER_SEC) << "<string>" << iter->second->ticks / static_cast<double>(total) * 100.0 << "<string>"`
- [L126–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L126-L129) **binary_expression** `oFile << "<string>" << iter->first << "<string>" << iter->second->ticks / static_cast<double>(CLOCKS_PER_SEC) / iter->second->count<< "<string>" << iter->second->ticks / static_cast<double>(CLOCKS_PER_SEC) << "<string>" << iter->second->ticks / static_cast<double>(total) * 100.0 << "<string>" << std::endl`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L127) **binary_expression** `iter->second->ticks / static_cast<double>(CLOCKS_PER_SEC)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L127) **binary_expression** `iter->second->ticks / static_cast<double>(CLOCKS_PER_SEC) / iter->second->count`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L127) **call_expression** `static_cast<double>(CLOCKS_PER_SEC)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L128) **binary_expression** `iter->second->ticks / static_cast<double>(CLOCKS_PER_SEC)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L128) **call_expression** `static_cast<double>(CLOCKS_PER_SEC)`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L129) **binary_expression** `iter->second->ticks / static_cast<double>(total)`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L129) **binary_expression** `iter->second->ticks / static_cast<double>(total) * 100.0`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L129) **call_expression** `static_cast<double>(total)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L131) **delete_expression** `delete iter->second`

## Call-name cross-reference candidates
- [`begin`](../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6): [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L118)
- [`clock`](../../symbols/83.md#sym-83655a5560ef1c438170f28acfecbe5013e8f34f): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L47), [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L60), [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L65), [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L87), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L114)
- [`clock_report`](../../symbols/20.md#sym-20a83f67bc12a41201047f240e0fea29f7e9d11e): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L33)
- [`close`](../../symbols/da.md#sym-da38860cb875cb64092e402d80d9fe29c4865b18): [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L34)
- [`end`](../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L40), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L68), [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L90), [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L119)
- [`exit`](../../symbols/de.md#sym-de3ac21778e51de199438300e1a9f816c618d33a): [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L22)
- [`find`](../../symbols/de.md#sym-ded8dae5786fb0e9e6ffb657401fd861ba2efe11): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L39), [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L67), [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L89)
- [`insert`](../../symbols/a2.md#sym-a26aafc1f521420b84a65c0884ceaff6c083f05b): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L49)
- [`make_pair`](../../symbols/c0.md#sym-c087b8a383720ea953fd432f3aea9b33ff23014c): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L49)
- [`open`](../../symbols/5f.md#sym-5fc7e38bffe00ca46add89145464a2eaf759d5c2): [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L17)
- [`static_cast`](../../symbols/b0.md#sym-b07a87de0d75e1f3a716ff5035e105216d98e310): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L101), [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L109), [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L127), [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L128), [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/StopWatch.cpp#L129)
