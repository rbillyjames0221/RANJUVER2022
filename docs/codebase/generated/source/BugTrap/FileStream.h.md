# RanSource/BugTrap/FileStream.h

Source: [RanSource/BugTrap/FileStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h)

- Encoding: `utf-8-sig`; lines: 219
- Parsed function definitions: 12; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L16) `Stream.h` — relative-exact: [RanSource/BugTrap/Stream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Stream.h)

## Types, fields, declarations, enumerators and macros
- [L20–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L20-L113) **class_specifier** `CFileStream`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L24) **declaration** `explicit CFileStream(int nBufferSize = 1024);`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L26) **declaration** `CFileStream(PCTSTR pszFileName, DWORD dwCreationDisposition, DWORD dwDesiredAccess = GENERIC_READ \| GENERIC_WRITE, DWORD dwShareMode = 0, DWORD dwFlagsAndAttributes = FILE_ATTRIBUTE_NORMAL, int nBufferSize = 1024);`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L28) **declaration** `CFileStream(HANDLE hFile, int nBufferSize = 1024);`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L30) **declaration** `virtual ~CFileStream(void);`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L32) **field_declaration** `virtual unsigned GetFeatures(void) const;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L34) **field_declaration** `bool Open(PCTSTR pszFileName, DWORD dwCreationDisposition, DWORD dwDesiredAccess = GENERIC_READ \| GENERIC_WRITE, DWORD dwShareMode = 0, DWORD dwFlagsAndAttributes = FILE_ATTRIBUTE_NORMAL);`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L36) **field_declaration** `virtual bool IsOpen(void) const;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L38) **field_declaration** `virtual void Close(void);`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L40) **field_declaration** `virtual bool GetName(PTSTR pszName) const;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L42) **field_declaration** `virtual long GetLastError(void) const;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L44) **field_declaration** `virtual int GetLength(void) const;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L46) **field_declaration** `virtual int GetPosition(void) const;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L48) **field_declaration** `virtual int SetPosition(int nOffset, int nMoveMethod);`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L50) **field_declaration** `virtual bool IsEndOfStream(void) const;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L52) **field_declaration** `virtual bool ReadByte(unsigned char& bValue);`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L54) **field_declaration** `virtual int ReadBytes(unsigned char* arrBytes, int nCount);`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L56) **field_declaration** `virtual int SetLength(int nLength);`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L58) **field_declaration** `virtual bool WriteByte(unsigned char bValue);`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L60) **field_declaration** `virtual int WriteBytes(const unsigned char* arrBytes, int nCount);`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L62) **field_declaration** `void SetBufferSize(int nBufferSize);`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L64) **field_declaration** `int GetBufferSize(void) const;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L68) **declaration** `CFileStream(const CFileStream& rStream);`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L70) **field_declaration** `CFileStream& operator=(const CFileStream& rStream);`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L72) **field_declaration** `void InitVars(int nBufferSize);`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L74) **field_declaration** `void InitBuffer(int nBufferSize);`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L76) **field_declaration** `void ResetFile(LONG lLastError);`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L78) **field_declaration** `void ResetBuffer(void);`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L80) **field_declaration** `bool SynchronizeBuffer(void);`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L82) **field_declaration** `bool FlushBuffer(void);`
- [L85–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L85-L93) **enum_specifier** `BUFFER_TYPE`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L88) **enumerator** `BT_EMPTY`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L90) **enumerator** `BT_READ`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L92) **enumerator** `BT_WRITE`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L96) **field_declaration** `TCHAR m_szFileName[MAX_PATH];`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L98) **field_declaration** `HANDLE m_hFile;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L100) **field_declaration** `mutable LONG m_lLastError;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L102) **field_declaration** `bool m_bEndOfFile;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L104) **field_declaration** `PBYTE m_pBuffer;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L106) **field_declaration** `int m_nBufferSize;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L108) **field_declaration** `int m_nBufferLength;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L110) **field_declaration** `int m_nBufferPos;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L112) **field_declaration** `BUFFER_TYPE m_eBufferType;`

## Function list
- [L118–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L118-L121) `inline CFileStream::CFileStream(int nBufferSize)` → [`CFileStream`](../../symbols/83.md#sym-8316db795105b4e56d1cbe775bd7a01835b654f2)
- [L131–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L131-L135) `inline CFileStream::CFileStream(PCTSTR pszFileName, DWORD dwCreationDisposition, DWORD dwDesiredAccess, DWORD dwShareMode, DWORD dwFlagsAndAttributes, int nBufferSize)` → [`CFileStream`](../../symbols/83.md#sym-8316db795105b4e56d1cbe775bd7a01835b654f2)
- [L141–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L141-L146) `inline CFileStream::CFileStream(HANDLE hFile, int nBufferSize)` → [`CFileStream`](../../symbols/83.md#sym-8316db795105b4e56d1cbe775bd7a01835b654f2)
- [L148–152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L148-L152) `inline CFileStream::~CFileStream(void)` → [`~CFileStream`](../../symbols/51.md#sym-5181f4f7d59d36b728798f083e86eba6aee0a76d)
- [L157–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L157-L161) `inline void CFileStream::InitVars(int nBufferSize)` → [`InitVars`](../../symbols/e8.md#sym-e85898c23538114de12aeb023964b1c62e9a900e)
- [L166–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L166-L169) `inline unsigned CFileStream::GetFeatures(void) const` → [`GetFeatures`](../../symbols/30.md#sym-30706db182c3a85fa7079d2af6100ce091590761)
- [L174–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L174-L177) `inline bool CFileStream::IsOpen(void) const` → [`IsOpen`](../../symbols/cc.md#sym-cc84edd968071fe2a07fad199c836497b65140ba)
- [L182–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L182-L185) `inline long CFileStream::GetLastError(void) const` → [`GetLastError`](../../symbols/01.md#sym-014f95e7fe494efb615cafb9df74edca26637353)
- [L190–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L190-L193) `inline int CFileStream::GetBufferSize(void) const` → [`GetBufferSize`](../../symbols/90.md#sym-907e739c8e3491d551760bec1f64bb132a9834b4)
- [L198–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L198-L201) `inline bool CFileStream::IsEndOfStream(void) const` → [`IsEndOfStream`](../../symbols/b1.md#sym-b16bdf403f5a8fdfc49d6bdd753498bc68d1eb3d)
- [L207–210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L207-L210) `inline bool CFileStream::ReadByte(unsigned char& bValue)` → [`ReadByte`](../../symbols/57.md#sym-57a817b8d8b9fd4833fe43ff06936c1f2e0b1551)
- [L216–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L216-L219) `inline bool CFileStream::WriteByte(unsigned char bValue)` → [`WriteByte`](../../symbols/49.md#sym-49e5dfd437195309bc8234a1bc98376f93470ae4)

### CFileStream::CFileStream — [L118–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L118-L121)

`inline CFileStream::CFileStream(int nBufferSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L120) **call_expression** `InitVars(nBufferSize)`

### CFileStream::CFileStream — [L131–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L131-L135)

`inline CFileStream::CFileStream(PCTSTR pszFileName, DWORD dwCreationDisposition, DWORD dwDesiredAccess, DWORD dwShareMode, DWORD dwFlagsAndAttributes, int nBufferSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L133) **call_expression** `InitVars(nBufferSize)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L134) **call_expression** `Open(pszFileName, dwCreationDisposition, dwDesiredAccess, dwShareMode, dwFlagsAndAttributes)`

### CFileStream::CFileStream — [L141–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L141-L146)

`inline CFileStream::CFileStream(HANDLE hFile, int nBufferSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L143) **binary_expression** `hFile != INVALID_HANDLE_VALUE`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L143) **call_expression** `_ASSERTE(hFile != INVALID_HANDLE_VALUE)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L144) **call_expression** `InitVars(nBufferSize)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L145) **assignment_expression** `m_hFile = hFile`

### CFileStream::~CFileStream — [L148–152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L148-L152)

`inline CFileStream::~CFileStream(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L150) **call_expression** `Close()`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L151) **delete_expression** `delete[] m_pBuffer`

### CFileStream::InitVars — [L157–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L157-L161)

`inline void CFileStream::InitVars(int nBufferSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L159) **call_expression** `ResetFile(NOERROR)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L160) **call_expression** `InitBuffer(nBufferSize)`

### CFileStream::GetFeatures — [L166–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L166-L169)

`inline unsigned CFileStream::GetFeatures(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L168) **binary_expression** `SF_ISOPEN \| SF_CLOSE`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L168) **binary_expression** `SF_ISOPEN \| SF_CLOSE \| SF_GETNAME`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L168) **binary_expression** `SF_ISOPEN \| SF_CLOSE \| SF_GETNAME \| SF_GETLASTERROR`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L168) **binary_expression** `SF_ISOPEN \| SF_CLOSE \| SF_GETNAME \| SF_GETLASTERROR \| SF_GETLENGTH`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L168) **binary_expression** `SF_ISOPEN \| SF_CLOSE \| SF_GETNAME \| SF_GETLASTERROR \| SF_GETLENGTH \| SF_SETLENGTH`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L168) **binary_expression** `SF_ISOPEN \| SF_CLOSE \| SF_GETNAME \| SF_GETLASTERROR \| SF_GETLENGTH \| SF_SETLENGTH \| SF_GETPOSITION`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L168) **binary_expression** `SF_ISOPEN \| SF_CLOSE \| SF_GETNAME \| SF_GETLASTERROR \| SF_GETLENGTH \| SF_SETLENGTH \| SF_GETPOSITION \| SF_SETPOSITION`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L168) **return_statement** `return (SF_ISOPEN \| SF_CLOSE \| SF_GETNAME \| SF_GETLASTERROR \| SF_GETLENGTH \| SF_SETLENGTH \| SF_GETPOSITION \| SF_SETPOSITION);`

### CFileStream::IsOpen — [L174–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L174-L177)

`inline bool CFileStream::IsOpen(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L176) **binary_expression** `m_hFile != INVALID_HANDLE_VALUE`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L176) **return_statement** `return (m_hFile != INVALID_HANDLE_VALUE);`

### CFileStream::GetLastError — [L182–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L182-L185)

`inline long CFileStream::GetLastError(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L184) **return_statement** `return m_lLastError;`

### CFileStream::GetBufferSize — [L190–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L190-L193)

`inline int CFileStream::GetBufferSize(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L192) **return_statement** `return m_nBufferSize;`

### CFileStream::IsEndOfStream — [L198–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L198-L201)

`inline bool CFileStream::IsEndOfStream(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L200) **binary_expression** `m_bEndOfFile && (m_eBufferType != BT_READ \|\| m_nBufferPos == m_nBufferLength)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L200) **binary_expression** `m_eBufferType != BT_READ`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L200) **binary_expression** `m_eBufferType != BT_READ \|\| m_nBufferPos == m_nBufferLength`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L200) **binary_expression** `m_nBufferPos == m_nBufferLength`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L200) **return_statement** `return (m_bEndOfFile && (m_eBufferType != BT_READ \|\| m_nBufferPos == m_nBufferLength));`

### CFileStream::ReadByte — [L207–210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L207-L210)

`inline bool CFileStream::ReadByte(unsigned char& bValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L209) **binary_expression** `ReadBytes(&bValue, sizeof(bValue)) == sizeof(bValue)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L209) **call_expression** `ReadBytes(&bValue, sizeof(bValue))`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L209) **return_statement** `return (ReadBytes(&bValue, sizeof(bValue)) == sizeof(bValue));`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L209) **sizeof_expression** `sizeof(bValue)`

### CFileStream::WriteByte — [L216–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L216-L219)

`inline bool CFileStream::WriteByte(unsigned char bValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L218) **binary_expression** `WriteBytes(&bValue, sizeof(bValue)) == sizeof(bValue)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L218) **call_expression** `WriteBytes(&bValue, sizeof(bValue))`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L218) **return_statement** `return (WriteBytes(&bValue, sizeof(bValue)) == sizeof(bValue));`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L218) **sizeof_expression** `sizeof(bValue)`

## Global, member initializer and inline expression evidence
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L26) **binary_expression** `GENERIC_READ \| GENERIC_WRITE`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L34) **binary_expression** `GENERIC_READ \| GENERIC_WRITE`

## Call-name cross-reference candidates
- [`Close`](../../symbols/bb.md#sym-bbfa773e5a63a5ea58c9b6207e608ca0120e592a): [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L150)
- [`InitBuffer`](../../symbols/6f.md#sym-6f9e146e66ac7bd294d4e8bdfc8d5f39544ed9ba): [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L160)
- [`InitVars`](../../symbols/e8.md#sym-e85898c23538114de12aeb023964b1c62e9a900e): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L120), [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L133), [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L144)
- [`Open`](../../symbols/cf.md#sym-cf9b77061f7b3126b49d50a6fa68f7ca8c26b7a3): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L134)
- [`ReadBytes`](../../symbols/ee.md#sym-eef2aeb46a8521564c5332edad435f38d127aed9): [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L209)
- [`ResetFile`](../../symbols/ea.md#sym-ea9b5d8cb0b7182acb671110ae209372b1605e8c): [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L159)
- [`WriteBytes`](../../symbols/83.md#sym-8367f647e2932ccfff5f3ca944391b0430fadad9): [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L218)
- [`_ASSERTE`](../../symbols/6a.md#sym-6ad00fc48b4947efa21f10cca3c49c9fdb7623ec): [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L143)

## Lexical fallback (review macro or parser coverage)
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L24) `explicit CFileStream(int nBufferSize = 1024);`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L28) `CFileStream(HANDLE hFile, int nBufferSize = 1024);`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L54) `virtual int ReadBytes(unsigned char* arrBytes, int nCount);`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h#L60) `virtual int WriteBytes(const unsigned char* arrBytes, int nCount);`
