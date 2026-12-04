# RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h

Source: [RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h)

- Encoding: `cp949`; lines: 118
- Parsed function definitions: 6; syntax errors: 2
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L11) `SerialFile.h` — basename-candidate: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L13) `DxCustomTypes.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxCustomTypes.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxCustomTypes.h)

## Types, fields, declarations, enumerators and macros
- [L15–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L15-L59) **class_specifier** `DxStaticMesh_THREAD`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L18) **field_declaration** `DWORD dwThreadID;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L19) **field_declaration** `HANDLE hThread;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L20) **field_declaration** `HANDLE hEventTerminate;`
- [L23–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L23-L40) **struct_specifier** `DATA`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L25) **field_declaration** `LPDIRECT3DDEVICEQ pd3dDevice;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L26) **field_declaration** `BOOL bEnable;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L27) **field_declaration** `BOOL bDelete;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L28) **field_declaration** `CSerialFile* pSFile;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L29) **field_declaration** `LOADINGDATALIST* plistLoadingData;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L30) **field_declaration** `CRITICAL_SECTION* pCSLockLoading;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L42) **field_declaration** `DATA m_sData;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L45) **field_declaration** `BOOL StartThread ( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile* pSFile, LOADINGDATALIST* plistLoadingData, CRITICAL_SECTION* pCSLockLoading );`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L46) **field_declaration** `void EndThread ();`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L49) **field_declaration** `static unsigned int WINAPI LoadThread( LPVOID pData );`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L58) **declaration** `~DxStaticMesh_THREAD();`
- [L61–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L61-L117) **class_specifier** `DxStaticMeshColor_THREAD`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L64) **field_declaration** `DWORD dwThreadID;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L65) **field_declaration** `HANDLE hThread;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L66) **field_declaration** `HANDLE hEventTerminate;`
- [L69–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L69-L86) **struct_specifier** `DATA`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L71) **field_declaration** `LPDIRECT3DDEVICEQ pd3dDevice;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L72) **field_declaration** `BOOL bEnable;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L73) **field_declaration** `BOOL bDelete;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L74) **field_declaration** `LOADINGDATALIST* plistLoadingData;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L75) **field_declaration** `CRITICAL_SECTION* pCSLockVB;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L76) **field_declaration** `BOOL bProgressInit;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L88) **field_declaration** `BOOL m_bGetListData;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L89) **field_declaration** `DATA m_sData;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L90) **field_declaration** `CRITICAL_SECTION m_CSLockColor;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L93) **field_declaration** `LOADINGDATALIST m_listColorData;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L94) **field_declaration** `BOOL m_bOctreeMode;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L97) **field_declaration** `void CheckListEmpty();`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L102) **field_declaration** `void DeleteList();`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L105) **field_declaration** `BOOL StartThread( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L106) **field_declaration** `void EndThread();`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L109) **field_declaration** `static unsigned int WINAPI LoadThread( LPVOID pData );`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L112) **declaration** `DxStaticMeshColor_THREAD();`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L113) **declaration** `~DxStaticMeshColor_THREAD();`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L116) **field_declaration** `static DxStaticMeshColor_THREAD& GetInstance();`

## Function list
- [L31–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L31-L39) `DATA() : bEnable(FALSE), bDelete(FALSE), pd3dDevice(NULL), pSFile(NULL), plistLoadingData(NULL), pCSLockLoading(NULL)` → [`DATA`](../../../symbols/58.md#sym-580393f5a94fb469585f5dd2a6859a4aab899f37)
- [L52–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L52-L57) `DxStaticMesh_THREAD() : dwThreadID ( UINT_MAX ), hThread ( NULL ), hEventTerminate ( NULL )` → [`DxStaticMesh_THREAD`](../../../symbols/eb.md#sym-eb21f9ac2962a9b4f0543f9baf472cc48e72f970)
- [L77–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L77-L85) `DATA() : bEnable(FALSE), bDelete(FALSE), pd3dDevice(NULL), plistLoadingData(NULL), pCSLockVB(NULL), bProgressInit(FALSE)` → [`DATA`](../../../symbols/58.md#sym-580393f5a94fb469585f5dd2a6859a4aab899f37)
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L98) `BOOL IsInsertListData()` → [`IsInsertListData`](../../../symbols/e9.md#sym-e927e383bbcfe94c3bb832bfb94a1239b253d909)
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L99) `void EnterCS()` → [`EnterCS`](../../../symbols/dd.md#sym-dd00eaed46a9ae19cc057cba64a740d790ab9d35)
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L100) `void LeaveCS()` → [`LeaveCS`](../../../symbols/9e.md#sym-9e0dc6e771a922d177f686360b35a3448ef4243d)

### DATA — [L31–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L31-L39)

`DATA() : bEnable(FALSE), bDelete(FALSE), pd3dDevice(NULL), pSFile(NULL), plistLoadingData(NULL), pCSLockLoading(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DxStaticMesh_THREAD — [L52–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L52-L57)

`DxStaticMesh_THREAD() : dwThreadID ( UINT_MAX ), hThread ( NULL ), hEventTerminate ( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DATA — [L77–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L77-L85)

`DATA() : bEnable(FALSE), bDelete(FALSE), pd3dDevice(NULL), plistLoadingData(NULL), pCSLockVB(NULL), bProgressInit(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### IsInsertListData — [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L98)

`BOOL IsInsertListData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L98) **return_statement** `return m_bGetListData;`

### EnterCS — [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L99)

`void EnterCS()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L99) **call_expression** `EnterCriticalSection( &m_CSLockColor )`

### LeaveCS — [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L100)

`void LeaveCS()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L100) **call_expression** `LeaveCriticalSection( &m_CSLockColor )`

## Call-name cross-reference candidates
- [`EnterCriticalSection`](../../../symbols/ee.md#sym-ee988a94ce06a903a7e15fdcee158be2b72bdbd0): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L99)
- [`LeaveCriticalSection`](../../../symbols/26.md#sym-262a4d36379fa349b233efe075332b0a78a9ed05): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L100)

## Lexical fallback (review macro or parser coverage)
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L28) `CSerialFile* pSFile;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L29) `LOADINGDATALIST* plistLoadingData;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L30) `CRITICAL_SECTION* pCSLockLoading;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L45) `BOOL StartThread ( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile* pSFile, LOADINGDATALIST* plistLoadingData, CRITICAL_SECTION* pCSLockLoading );`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L74) `LOADINGDATALIST* plistLoadingData;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L75) `CRITICAL_SECTION* pCSLockVB;`

## Parser issue locations
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L49) ERROR
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h#L109) ERROR
