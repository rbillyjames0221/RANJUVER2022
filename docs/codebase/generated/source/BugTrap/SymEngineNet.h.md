# RanSource/BugTrap/SymEngineNet.h

Source: [RanSource/BugTrap/SymEngineNet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h)

- Encoding: `utf-8-sig`; lines: 110
- Parsed function definitions: 10; syntax errors: 20
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L18) `BugTrapNet.h` — relative-exact: [RanSource/BugTrap/BugTrapNet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapNet.h)

## Conditional compilation and directives
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L17) `#ifdef _MANAGED`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L110) `#endif`

## Function list
- [L34–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L34-L51) `private ref class StackFrameEnumerator` → [`StackFrameEnumerator`](../../symbols/0a.md#sym-0a845cdb8a8303f3714b73ed6d1c7b5f35a523f5)
- [L42–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L42-L45) `property System::Exception^ Exception` → [`Exception`](../../symbols/20.md#sym-20049bc069b0a04404c23d571b5e0b56f0660c02)
- [L53–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L53-L57) `inline StackFrameEnumerator::StackFrameEnumerator(Thread^ thread)` → [`Thread`](../../symbols/78.md#sym-7863f7503e5377891a3b7452c7d6cc377d443fe7)
- [L59–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L59-L64) `inline StackFrameEnumerator::StackFrameEnumerator(System::Exception^ exception)` → [`exception`](../../symbols/5d.md#sym-5d42ad1769f229c76031f30a404b4f7863d68de0)
- [L66–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L66-L69) `inline void StackFrameEnumerator::InitStackTrace(void)` → [`InitStackTrace`](../../symbols/cb.md#sym-cb2e88f232ecf641a344e95323f8f4f8b2851734)
- [L71–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L71-L75) `inline StackFrame^ StackFrameEnumerator::GetFirstStackTraceEntry(void)` → [`GetFirstStackTraceEntry`](../../symbols/35.md#sym-359611331c837668241d05ba43528aa07e08405b)
- [L77–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L77-L80) `inline System::Exception^ StackFrameEnumerator::Exception::get(void)` → [`get`](../../symbols/78.md#sym-783923e57ba5e8f1044632c31fd806ee24814bb5)
- [L82–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L82-L93) `private ref class AssemblyEnumerator` → [`AssemblyEnumerator`](../../symbols/a6.md#sym-a60310f0ade985c203474f2b4afcf4c7b9d8dea2)
- [L95–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L95-L98) `inline void AssemblyEnumerator::InitAssemblies(void)` → [`InitAssemblies`](../../symbols/97.md#sym-97ea103898bdef304fdb91c216242afa72874098)
- [L100–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L100-L104) `inline Assembly^ AssemblyEnumerator::GetFirstAssembly(void)` → [`GetFirstAssembly`](../../symbols/6a.md#sym-6a5231fcc5301b84218eb435ca7542fe2f53d0d1)

### StackFrameEnumerator — [L34–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L34-L51)

`private ref class StackFrameEnumerator`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L37) **binary_expression** `Thread^ thread`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L37) **call_expression** `StackFrameEnumerator(Thread^ thread)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L38) **binary_expression** `Exception^ exception`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L38) **call_expression** `StackFrameEnumerator(Exception^ exception)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L40) **binary_expression** `StackFrame^ GetFirstStackTraceEntry(void)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L40) **call_expression** `GetFirstStackTraceEntry(void)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L41) **binary_expression** `StackFrame^ GetNextStackTraceEntry(void)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L41) **call_expression** `GetNextStackTraceEntry(void)`

### System::Exception^ Exception — [L42–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L42-L45)

`property System::Exception^ Exception`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L44) **binary_expression** `System::Exception^ get(void)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L44) **call_expression** `get(void)`

### Thread — [L53–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L53-L57)

`inline StackFrameEnumerator::StackFrameEnumerator(Thread^ thread)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L55) **assignment_expression** `this->stackTrace = gcnew StackTrace(thread, true)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L55) **call_expression** `StackTrace(thread, true)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L56) **assignment_expression** `this->frameIndex = int::MaxValue`

### System::Exception^ exception — [L59–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L59-L64)

`inline StackFrameEnumerator::StackFrameEnumerator(System::Exception^ exception)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L61) **assignment_expression** `this->stackTrace = gcnew StackTrace(exception, true)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L61) **call_expression** `StackTrace(exception, true)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L62) **assignment_expression** `this->frameIndex = int::MaxValue`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L63) **assignment_expression** `this->exception = exception`

### StackFrameEnumerator::InitStackTrace — [L66–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L66-L69)

`inline void StackFrameEnumerator::InitStackTrace(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L68) **assignment_expression** `this->frameIndex = 0`

### StackFrameEnumerator::GetFirstStackTraceEntry — [L71–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L71-L75)

`inline StackFrame^ StackFrameEnumerator::GetFirstStackTraceEntry(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L73) **call_expression** `this->InitStackTrace()`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L74) **call_expression** `this->GetNextStackTraceEntry()`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L74) **return_statement** `return this->GetNextStackTraceEntry();`

### StackFrameEnumerator::Exception::get — [L77–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L77-L80)

`inline System::Exception^ StackFrameEnumerator::Exception::get(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L79) **return_statement** `return this->exception;`

### AssemblyEnumerator — [L82–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L82-L93)

`private ref class AssemblyEnumerator`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L87) **binary_expression** `Assembly^ GetFirstAssembly(void)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L87) **call_expression** `GetFirstAssembly(void)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L88) **binary_expression** `Assembly^ GetNextAssembly(void)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L88) **call_expression** `GetNextAssembly(void)`
- [L91–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L91-L92) **binary_expression** `Assembly^>^ assemblies; IEnumerator`
- [L91–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L91-L92) **binary_expression** `Assembly^>^ assemblies; IEnumerator^ assemblyEnumerator`

### AssemblyEnumerator::InitAssemblies — [L95–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L95-L98)

`inline void AssemblyEnumerator::InitAssemblies(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L97) **call_expression** `this->assemblyEnumerator->Reset()`

### AssemblyEnumerator::GetFirstAssembly — [L100–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L100-L104)

`inline Assembly^ AssemblyEnumerator::GetFirstAssembly(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L102) **call_expression** `this->InitAssemblies()`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L103) **call_expression** `this->GetNextAssembly()`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L103) **return_statement** `return this->GetNextAssembly();`

## Call-name cross-reference candidates
- [`GetFirstAssembly`](../../symbols/6a.md#sym-6a5231fcc5301b84218eb435ca7542fe2f53d0d1): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L87)
- [`GetFirstStackTraceEntry`](../../symbols/35.md#sym-359611331c837668241d05ba43528aa07e08405b): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L40)
- [`GetNextAssembly`](../../symbols/66.md#sym-667064a20c17de516cd8796140bf8fe1c569787e): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L88), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L103)
- [`GetNextStackTraceEntry`](../../symbols/3f.md#sym-3f423c8c85f1e43d6a6c70561d2942c9f04ff95f): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L41), [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L74)
- [`InitAssemblies`](../../symbols/97.md#sym-97ea103898bdef304fdb91c216242afa72874098): [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L102)
- [`InitStackTrace`](../../symbols/cb.md#sym-cb2e88f232ecf641a344e95323f8f4f8b2851734): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L73)
- [`Reset`](../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L97)
- [`StackFrameEnumerator`](../../symbols/0a.md#sym-0a845cdb8a8303f3714b73ed6d1c7b5f35a523f5): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L37), [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L38)
- [`StackTrace`](../../symbols/c7.md#sym-c7d890a6474c971c057ab4ea575d83552a62c69b): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L55), [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L61)
- [`get`](../../symbols/78.md#sym-783923e57ba5e8f1044632c31fd806ee24814bb5): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L44)

## Parser issue locations
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L34) ERROR
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L40) ERROR
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L41) ERROR
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L42) ERROR
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L44) ERROR
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L48) ERROR
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L49) ERROR
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L53) ERROR
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L55) ERROR
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L56) ERROR
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L59) ERROR
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L61) ERROR
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L62) ERROR
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L71) ERROR
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L77) ERROR
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L82) ERROR
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L87) ERROR
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L88) ERROR
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L91) ERROR
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h#L100) ERROR
