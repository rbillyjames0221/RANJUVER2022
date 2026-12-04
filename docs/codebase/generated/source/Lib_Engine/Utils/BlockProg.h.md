# RanSource/Lib_Engine/Utils/BlockProg.h

Source: [RanSource/Lib_Engine/Utils/BlockProg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h)

- Encoding: `cp949`; lines: 155
- Parsed function definitions: 9; syntax errors: 1
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L2) `string` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L4) `vector` — external/unresolved
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L5) `strsafe.h` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L7–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L7-L64) **struct_specifier** `SBLOCK_INFO`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L9) **field_declaration** `std::string strName;`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L10) **field_declaration** `std::string strWindowText;`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L11) **field_declaration** `std::string strProductName;`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L12) **field_declaration** `std::string strFileDescription;`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L13) **field_declaration** `std::string strLoadDll;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L14) **field_declaration** `bool bBLOCK;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L15) **field_declaration** `bool bREPORT;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L16) **field_declaration** `bool bVALID;`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L18) **field_declaration** `std::string strFileStream;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L19) **field_declaration** `std::vector<BYTE> vecFileStream;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L66) **type_definition** `typedef std::vector<SBLOCK_INFO> VECBLOCK;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L67) **type_definition** `typedef VECBLOCK::iterator VECBLOCK_ITER;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L68) **class_specifier** `CHPro`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L69) **class_specifier** `CCriticalSection`
- [L71–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L71-L155) **class_specifier** `CBLOCK_PROG`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L74) **enumerator** `MAX_INFO = 512`
- [L76–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L76-L95) **struct_specifier** `SDETECT`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L78) **field_declaration** `DWORD dwID;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L79) **field_declaration** `bool bREPORT;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L80) **field_declaration** `char szINFO[MAX_INFO];`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L97) **type_definition** `typedef std::vector<SDETECT> VECDETECT;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L100) **field_declaration** `std::string m_strLIST_FILE;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L101) **field_declaration** `VECBLOCK m_vecBLOCK_LIST;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L102) **field_declaration** `CHPro* m_pHPro;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L104) **field_declaration** `bool m_bDETECT;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L105) **field_declaration** `VECDETECT m_vecDETECT;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L108) **field_declaration** `bool LOAD ( std::string strROOT, std::string strFile );`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L115) **field_declaration** `bool DoDETECT ();`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L119) **field_declaration** `SDETECT NextDETECT ();`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L122) **declaration** `CBLOCK_PROG ();`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L123) **declaration** `~CBLOCK_PROG ();`
- [L126–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L126-L139) **struct_specifier** `STHREAD`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L128) **field_declaration** `BOOL m_bFORCE_TERMINATE;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L129) **field_declaration** `BOOL m_bEND;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L130) **field_declaration** `void* m_pPROCESS;`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L142) **field_declaration** `static STHREAD m_sTHREAD;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L143) **field_declaration** `static CCriticalSection m_criticalSECT;`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L146) **field_declaration** `DWORD m_dwThreadID;`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L147) **field_declaration** `HANDLE m_hThread;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L150) **field_declaration** `BOOL DoSTARTTHREAD ();`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L151) **field_declaration** `void DoENDTHREAD ();`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L154) **field_declaration** `static unsigned int WINAPI ThreadMain ( LPVOID pData );`

## Function list
- [L21–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L21-L26) `SBLOCK_INFO () : bBLOCK(false), bREPORT(false), bVALID(false)` → [`SBLOCK_INFO`](../../../symbols/b7.md#sym-b7446cdd3c6a5bc708593ea8f89cb0ab18cc6831)
- [L28–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L28-L41) `SBLOCK_INFO ( const SBLOCK_INFO &sINFO )` → [`SBLOCK_INFO`](../../../symbols/b7.md#sym-b7446cdd3c6a5bc708593ea8f89cb0ab18cc6831)
- [L43–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L43-L58) `SBLOCK_INFO& operator = ( const SBLOCK_INFO &sINFO )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L60–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L60-L63) `bool valid ()` → [`valid`](../../../symbols/be.md#sym-bec262808ffd307630f5d167bb7aaf470eabbe6b)
- [L82–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L82-L87) `SDETECT() : dwID(0) , bREPORT(false)` → [`SDETECT`](../../../symbols/94.md#sym-9463eae61bb2bb8ae014e8d57bfa8e3f7fd61bfc)
- [L89–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L89-L94) `SDETECT ( DWORD _dwID, bool _bREPORT, const char* _szINFO ) : dwID(_dwID) , bREPORT(_bREPORT)` → [`SDETECT`](../../../symbols/94.md#sym-9463eae61bb2bb8ae014e8d57bfa8e3f7fd61bfc)
- [L109–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L109-L112) `VECBLOCK& GetVecBlock()` → [`GetVecBlock`](../../../symbols/32.md#sym-32c1d2c1e384821aed27fb1ffdd6f731d7ec30d0)
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L116) `bool IsDETECT ()` → [`IsDETECT`](../../../symbols/40.md#sym-4028bd1d35014667c9a9da4e8a704070f8f3d375)
- [L132–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L132-L138) `STHREAD () : m_bFORCE_TERMINATE(FALSE), m_bEND(TRUE), m_pPROCESS(NULL)` → [`STHREAD`](../../../symbols/90.md#sym-90249295f71c154121996d9548ca8cb2b671f7ae)

### SBLOCK_INFO — [L21–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L21-L26)

`SBLOCK_INFO () : bBLOCK(false), bREPORT(false), bVALID(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SBLOCK_INFO — [L28–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L28-L41)

`SBLOCK_INFO ( const SBLOCK_INFO &sINFO )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L30) **assignment_expression** `strName = sINFO.strName`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L31) **assignment_expression** `strWindowText = sINFO.strWindowText`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L32) **assignment_expression** `strProductName = sINFO.strProductName`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L33) **assignment_expression** `strFileDescription = sINFO.strFileDescription`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L34) **assignment_expression** `strLoadDll = sINFO.strLoadDll`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L35) **assignment_expression** `strFileStream = sINFO.strFileStream`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L36) **assignment_expression** `vecFileStream = sINFO.vecFileStream`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L38) **assignment_expression** `bBLOCK = sINFO.bBLOCK`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L39) **assignment_expression** `bREPORT = sINFO.bREPORT`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L40) **assignment_expression** `bVALID = sINFO.bVALID`

### operator = — [L43–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L43-L58)

`SBLOCK_INFO& operator = ( const SBLOCK_INFO &sINFO )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L45) **assignment_expression** `strName = sINFO.strName`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L46) **assignment_expression** `strWindowText = sINFO.strWindowText`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L47) **assignment_expression** `strProductName = sINFO.strProductName`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L48) **assignment_expression** `strFileDescription = sINFO.strFileDescription`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L49) **assignment_expression** `strLoadDll = sINFO.strLoadDll`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L50) **assignment_expression** `strFileStream = sINFO.strFileStream`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L51) **assignment_expression** `vecFileStream = sINFO.vecFileStream`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L53) **assignment_expression** `bBLOCK = sINFO.bBLOCK`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L54) **assignment_expression** `bREPORT = sINFO.bREPORT`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L55) **assignment_expression** `bVALID = sINFO.bVALID`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L57) **return_statement** `return *this;`

### valid — [L60–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L60-L63)

`bool valid ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L62) **binary_expression** `strFileDescription=="<string>"`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L62) **binary_expression** `strFileStream=="<string>"`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L62) **binary_expression** `strLoadDll=="<string>"`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L62) **binary_expression** `strName=="<string>"`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L62) **binary_expression** `strName=="<string>" && strWindowText=="<string>"`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L62) **binary_expression** `strName=="<string>" && strWindowText=="<string>" && strProductName=="<string>"`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L62) **binary_expression** `strName=="<string>" && strWindowText=="<string>" && strProductName=="<string>" && strFileDescription=="<string>"`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L62) **binary_expression** `strName=="<string>" && strWindowText=="<string>" && strProductName=="<string>" && strFileDescription=="<string>" && strLoadDll=="<string>"`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L62) **binary_expression** `strName=="<string>" && strWindowText=="<string>" && strProductName=="<string>" && strFileDescription=="<string>" && strLoadDll=="<string>" && strFileStream=="<string>"`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L62) **binary_expression** `strProductName=="<string>"`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L62) **binary_expression** `strWindowText=="<string>"`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L62) **return_statement** `return !( strName=="<string>" && strWindowText=="<string>" && strProductName=="<string>" && strFileDescription=="<string>" && strLoadDll=="<string>" && strFileStream=="<string>" );`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L62) **unary_expression** `!( strName=="<string>" && strWindowText=="<string>" && strProductName=="<string>" && strFileDescription=="<string>" && strLoadDll=="<string>" && strFileStream=="<string>" )`

### SDETECT — [L82–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L82-L87)

`SDETECT() : dwID(0) , bREPORT(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L86) **binary_expression** `sizeof(char) * MAX_INFO`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L86) **call_expression** `memset(szINFO, 0, sizeof(char) * MAX_INFO)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L86) **sizeof_expression** `sizeof(char)`

### SDETECT — [L89–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L89-L94)

`SDETECT ( DWORD _dwID, bool _bREPORT, const char* _szINFO ) : dwID(_dwID) , bREPORT(_bREPORT)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L93) **call_expression** `StringCchCopy(szINFO, MAX_INFO, _szINFO)`

### GetVecBlock — [L109–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L109-L112)

`VECBLOCK& GetVecBlock()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L111) **return_statement** `return m_vecBLOCK_LIST;`

### IsDETECT — [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L116)

`bool IsDETECT ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L116) **return_statement** `return m_bDETECT;`

### STHREAD — [L132–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L132-L138)

`STHREAD () : m_bFORCE_TERMINATE(FALSE), m_bEND(TRUE), m_pPROCESS(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Call-name cross-reference candidates
- [`StringCchCopy`](../../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L93)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L86)

## Lexical fallback (review macro or parser coverage)
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L43) `SBLOCK_INFO& operator = ( const SBLOCK_INFO &sINFO )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L74) `enum { MAX_INFO = 512 };`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L89) `SDETECT ( DWORD _dwID, bool _bREPORT, const char* _szINFO )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L102) `CHPro* m_pHPro;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L130) `void* m_pPROCESS;`

## Parser issue locations
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h#L154) ERROR
