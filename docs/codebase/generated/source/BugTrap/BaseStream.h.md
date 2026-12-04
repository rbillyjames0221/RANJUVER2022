# RanSource/BugTrap/BaseStream.h

Source: [RanSource/BugTrap/BaseStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h)

- Encoding: `utf-8-sig`; lines: 131
- Parsed function definitions: 9; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L17–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L17-L61) **class_specifier** `CBaseStream`
- [L21–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L21-L41) **enum_specifier** `STREAM_FEATURES`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L24) **enumerator** `SF_NONE = 0x00`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L26) **enumerator** `SF_ISOPEN = 0x01`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L28) **enumerator** `SF_CLOSE = 0x02`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L30) **enumerator** `SF_GETNAME = 0x04`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L32) **enumerator** `SF_GETLASTERROR = 0x08`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L34) **enumerator** `SF_GETLENGTH = 0x10`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L36) **enumerator** `SF_SETLENGTH = 0x20`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L38) **enumerator** `SF_GETPOSITION = 0x40`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L40) **enumerator** `SF_SETPOSITION = 0x80`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L44) **declaration** `virtual ~CBaseStream(void);`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L46) **field_declaration** `virtual unsigned GetFeatures(void) const;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L48) **field_declaration** `virtual bool IsOpen(void) const;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L50) **field_declaration** `virtual void Close(void);`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L52) **field_declaration** `virtual bool GetName(PTSTR pszName, int nNameSize) const;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L54) **field_declaration** `virtual long GetLastError(void) const;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L56) **field_declaration** `virtual int GetLength(void) const;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L58) **field_declaration** `virtual int GetPosition(void) const;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L60) **field_declaration** `virtual int SetPosition(int nOffset, int nMoveMethod);`

## Function list
- [L63–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L63-L65) `inline CBaseStream::~CBaseStream(void)` → [`~CBaseStream`](../../symbols/00.md#sym-003fe5b2c53777ee3979535a08be827b26d2e676)
- [L70–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L70-L73) `inline bool CBaseStream::IsOpen(void) const` → [`IsOpen`](../../symbols/cc.md#sym-cc84edd968071fe2a07fad199c836497b65140ba)
- [L78–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L78-L81) `inline unsigned CBaseStream::GetFeatures(void) const` → [`GetFeatures`](../../symbols/30.md#sym-30706db182c3a85fa7079d2af6100ce091590761)
- [L83–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L83-L85) `inline void CBaseStream::Close(void)` → [`Close`](../../symbols/bb.md#sym-bbfa773e5a63a5ea58c9b6207e608ca0120e592a)
- [L92–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L92-L97) `inline bool CBaseStream::GetName(PTSTR pszName, int nNameSize) const` → [`GetName`](../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6)
- [L102–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L102-L105) `inline int CBaseStream::GetLength(void) const` → [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681)
- [L110–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L110-L113) `inline int CBaseStream::GetPosition(void) const` → [`GetPosition`](../../symbols/2e.md#sym-2e5b7ed23375f6dd2f716f60dcb89e1ef6ef9214)
- [L120–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L120-L123) `inline int CBaseStream::SetPosition(int /*nOffset*/, int /*nMoveMethod*/)` → [`SetPosition`](../../symbols/b4.md#sym-b4d50563d15bbabecc5a80b480ee8fd0952e3f83)
- [L128–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L128-L131) `inline long CBaseStream::GetLastError(void) const` → [`GetLastError`](../../symbols/01.md#sym-014f95e7fe494efb615cafb9df74edca26637353)

### CBaseStream::~CBaseStream — [L63–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L63-L65)

`inline CBaseStream::~CBaseStream(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CBaseStream::IsOpen — [L70–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L70-L73)

`inline bool CBaseStream::IsOpen(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L72) **return_statement** `return true;`

### CBaseStream::GetFeatures — [L78–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L78-L81)

`inline unsigned CBaseStream::GetFeatures(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L80) **return_statement** `return SF_NONE;`

### CBaseStream::Close — [L83–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L83-L85)

`inline void CBaseStream::Close(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CBaseStream::GetName — [L92–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L92-L97)

`inline bool CBaseStream::GetName(PTSTR pszName, int nNameSize) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L94) **binary_expression** `nNameSize > 0`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L94) **if_statement** `if (nNameSize > 0)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L95) **assignment_expression** `*pszName = _T("<string>")`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L95) **call_expression** `_T("<string>")`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L96) **return_statement** `return false;`

### CBaseStream::GetLength — [L102–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L102-L105)

`inline int CBaseStream::GetLength(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L104) **return_statement** `return -1;`

### CBaseStream::GetPosition — [L110–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L110-L113)

`inline int CBaseStream::GetPosition(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L112) **return_statement** `return -1;`

### CBaseStream::SetPosition — [L120–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L120-L123)

`inline int CBaseStream::SetPosition(int /*nOffset*/, int /*nMoveMethod*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L122) **return_statement** `return -1;`

### CBaseStream::GetLastError — [L128–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L128-L131)

`inline long CBaseStream::GetLastError(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L130) **return_statement** `return NOERROR;`

## Call-name cross-reference candidates
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L95)

## Lexical fallback (review macro or parser coverage)
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L24) `SF_NONE = 0x00,`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L26) `SF_ISOPEN = 0x01,`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L28) `SF_CLOSE = 0x02,`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L30) `SF_GETNAME = 0x04,`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L32) `SF_GETLASTERROR = 0x08,`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L34) `SF_GETLENGTH = 0x10,`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L36) `SF_SETLENGTH = 0x20,`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L38) `SF_GETPOSITION = 0x40,`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h#L40) `SF_SETPOSITION = 0x80`
