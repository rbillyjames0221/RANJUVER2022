# RanSource/Lib_Client/G-Logic/GLStrikeM.h

Source: [RanSource/Lib_Client/G-Logic/GLStrikeM.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h)

- Encoding: `cp949`; lines: 225
- Parsed function definitions: 17; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L2-L3) **preproc_def** `#define GLSTRIKEM_H_`
- [L10–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L10-L27) **struct_specifier** `SSTRIKE`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L12) **field_declaration** `float fLeng;`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L13) **field_declaration** `D3DXVECTOR3 vPos;`
- [L29–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L29-L39) **class_specifier** `SSTRIKE_COMP`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L41) **declaration** `static const int nSTRIKE_SIZE=4;`
- [L57–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L57-L123) **class_specifier** `CSELECTOR`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L60) **type_definition** `typedef std::vector<SSTRIKE> STRIKEARRAY;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L61) **type_definition** `typedef STRIKEARRAY::iterator STRIKEARRAY_ITER;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L64) **field_declaration** `D3DXVECTOR3 m_vTARPOS;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L65) **field_declaration** `DxCharPart* m_pCharPart;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L67) **field_declaration** `STRIKEARRAY m_arrayStrikes;`
- [L128–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L128-L145) **struct_specifier** `SSTRIKE`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L130) **field_declaration** `float fLeng;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L131) **field_declaration** `D3DXVECTOR3 vPos;`
- [L147–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L147-L157) **class_specifier** `SSTRIKE_COMP`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L159) **declaration** `static const int nSTRIKE_SIZE=1;`
- [L172–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L172-L222) **class_specifier** `CSELECTOR`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L175) **type_definition** `typedef std::vector<SSTRIKE> STRIKEARRAY;`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L176) **type_definition** `typedef STRIKEARRAY::iterator STRIKEARRAY_ITER;`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L179) **field_declaration** `D3DXVECTOR3 m_vTARPOS;`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L180) **field_declaration** `DxCharPart* m_pCharPart;`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L182) **field_declaration** `STRIKEARRAY m_arrayStrikes;`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L1) `#ifndef GLSTRIKEM_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L2) `#define GLSTRIKEM_H_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L4) `#if _MSC_VER > 1000`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L6) `#endif`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L225) `#endif`

## Function list
- [L15–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L15-L19) `SSTRIKE () : fLeng(0.0f), vPos(0,0,0)` → [`SSTRIKE`](../../../symbols/69.md#sym-69535738ce12d0cd510cd96cba0018f218f06e0a)
- [L21–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L21-L26) `SSTRIKE ( D3DXVECTOR3 _vpos, D3DXVECTOR3 _vtarget ) : vPos(_vpos)` → [`SSTRIKE`](../../../symbols/69.md#sym-69535738ce12d0cd510cd96cba0018f218f06e0a)
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L32) `SSTRIKE_COMP ()` → [`SSTRIKE_COMP`](../../../symbols/10.md#sym-108afd528b4f051236e85540b4281240ab784fb5)
- [L35–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L35-L38) `bool operator() ( const SSTRIKE &lvalue, const SSTRIKE &rvalue )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L42–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L42-L55) `inline std::string GETSTRIKE_NAME ( int nIndex )` → [`GETSTRIKE_NAME`](../../../symbols/08.md#sym-08a83624ee8e2819bf2f746fea4c9c9ca8820739)
- [L70–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L70-L74) `CSELECTOR ( const D3DXVECTOR3 &_tarpos, DxCharPart *_pcharpart ) : m_vTARPOS(_tarpos), m_pCharPart(_pcharpart)` → [`CSELECTOR`](../../../symbols/d9.md#sym-d98105605575db2bd80f4a0f9fc8f57638f82795)
- [L77–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L77-L90) `void SLOT_SELECT ( EMPIECECHAR emPIECE )` → [`SLOT_SELECT`](../../../symbols/c8.md#sym-c8a1eefd5ee1c6bee751a549c9907ccd67a89036)
- [L93–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L93-L106) `BOOL SELECT ( const SANIMSTRIKE &sStrikeEff, SSTRIKE &sStrike )` → [`SELECT`](../../../symbols/a4.md#sym-a4942c26d0735947d8a22a2fbe2735a12e381808)
- [L109–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L109-L122) `BOOL SELECT ( const SANIMSTRIKE &sStrikeEff, SSTRIKE &sStrike, EMPIECECHAR emPiece )` → [`SELECT`](../../../symbols/a4.md#sym-a4942c26d0735947d8a22a2fbe2735a12e381808)
- [L133–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L133-L137) `SSTRIKE () : fLeng(0.0f), vPos(0,0,0)` → [`SSTRIKE`](../../../symbols/69.md#sym-69535738ce12d0cd510cd96cba0018f218f06e0a)
- [L139–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L139-L144) `SSTRIKE ( D3DXVECTOR3 _vpos, D3DXVECTOR3 _vtarget ) : vPos(_vpos)` → [`SSTRIKE`](../../../symbols/69.md#sym-69535738ce12d0cd510cd96cba0018f218f06e0a)
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L150) `SSTRIKE_COMP ()` → [`SSTRIKE_COMP`](../../../symbols/10.md#sym-108afd528b4f051236e85540b4281240ab784fb5)
- [L153–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L153-L156) `bool operator() ( const SSTRIKE &lvalue, const SSTRIKE &rvalue )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L160–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L160-L170) `inline std::string GETSTRIKE_NAME ( int nIndex )` → [`GETSTRIKE_NAME`](../../../symbols/08.md#sym-08a83624ee8e2819bf2f746fea4c9c9ca8820739)
- [L185–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L185-L189) `CSELECTOR ( const D3DXVECTOR3 &_tarpos, DxCharPart *_pcharpart ) : m_vTARPOS(_tarpos), m_pCharPart(_pcharpart)` → [`CSELECTOR`](../../../symbols/d9.md#sym-d98105605575db2bd80f4a0f9fc8f57638f82795)
- [L192–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L192-L205) `void SLOT_SELECT ( EMPIECECHAR emPIECE )` → [`SLOT_SELECT`](../../../symbols/c8.md#sym-c8a1eefd5ee1c6bee751a549c9907ccd67a89036)
- [L208–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L208-L221) `BOOL SELECT ( SSTRIKE &sStrike )` → [`SELECT`](../../../symbols/a4.md#sym-a4942c26d0735947d8a22a2fbe2735a12e381808)

### SSTRIKE — [L15–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L15-L19)

`SSTRIKE () : fLeng(0.0f), vPos(0,0,0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SSTRIKE — [L21–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L21-L26)

`SSTRIKE ( D3DXVECTOR3 _vpos, D3DXVECTOR3 _vtarget ) : vPos(_vpos)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L24) **binary_expression** `_vtarget - vPos`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L24) **init_declarator** `vLeng = _vtarget - vPos`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L25) **assignment_expression** `fLeng = D3DXVec3LengthSq ( &vLeng )`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L25) **call_expression** `D3DXVec3LengthSq ( &vLeng )`

### SSTRIKE_COMP — [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L32)

`SSTRIKE_COMP ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator() — [L35–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L35-L38)

`bool operator() ( const SSTRIKE &lvalue, const SSTRIKE &rvalue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L37) **binary_expression** `lvalue.fLeng < rvalue.fLeng`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L37) **return_statement** `return lvalue.fLeng < rvalue.fLeng;`

### GETSTRIKE_NAME — [L42–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L42-L55)

`inline std::string GETSTRIKE_NAME ( int nIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L44) **binary_expression** `nIndex >= nSTRIKE_SIZE`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L44) **call_expression** `std::string("<string>")`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L44) **if_statement** `if ( nIndex >= nSTRIKE_SIZE )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L44) **return_statement** `return std::string("<string>");`
- [L46–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L46-L52) **init_declarator** `strSTRIKES[nSTRIKE_SIZE] = { STRACE_STRIKE01, STRACE_STRIKE02, STRACE_STRIKE11, STRACE_STRIKE12 }`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L54) **return_statement** `return strSTRIKES[nIndex];`

### CSELECTOR — [L70–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L70-L74)

`CSELECTOR ( const D3DXVECTOR3 &_tarpos, DxCharPart *_pcharpart ) : m_vTARPOS(_tarpos), m_pCharPart(_pcharpart)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SLOT_SELECT — [L77–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L77-L90)

`void SLOT_SELECT ( EMPIECECHAR emPIECE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L82) **binary_expression** `i<nSTRIKE_SIZE`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L82) **for_statement** `for ( int i=0; i<nSTRIKE_SIZE; ++i )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L82) **init_declarator** `i=0`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L82) **update_expression** `++i`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L84) **call_expression** `GETSTRIKE_NAME(i)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L84) **call_expression** `m_pCharPart[emPIECE].GetTracePos(GETSTRIKE_NAME(i))`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L84) **if_statement** `if ( m_pCharPart[emPIECE].GetTracePos(GETSTRIKE_NAME(i)) )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L86) **call_expression** `GETSTRIKE_NAME(i)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L86) **call_expression** `m_pCharPart[emPIECE].CalculateVertexInflu ( GETSTRIKE_NAME(i), vSTRIKE, vNORMAL )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L87) **call_expression** `SSTRIKE(vSTRIKE,m_vTARPOS)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L87) **call_expression** `m_arrayStrikes.push_back ( SSTRIKE(vSTRIKE,m_vTARPOS) )`

### SELECT — [L93–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L93-L106)

`BOOL SELECT ( const SANIMSTRIKE &sStrikeEff, SSTRIKE &sStrike )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L95) **call_expression** `m_arrayStrikes.clear()`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L96) **call_expression** `SLOT_SELECT(sStrikeEff.m_emPiece)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L98) **call_expression** `m_arrayStrikes.empty()`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L98) **if_statement** `if ( m_arrayStrikes.empty() )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L98) **return_statement** `return FALSE;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L100) **call_expression** `SSTRIKE_COMP()`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L100) **call_expression** `m_arrayStrikes.begin()`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L100) **call_expression** `m_arrayStrikes.end()`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L100) **call_expression** `std::sort ( m_arrayStrikes.begin(), m_arrayStrikes.end(), SSTRIKE_COMP() )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L103) **assignment_expression** `sStrike = *m_arrayStrikes.begin()`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L103) **call_expression** `m_arrayStrikes.begin()`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L105) **return_statement** `return TRUE;`

### SELECT — [L109–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L109-L122)

`BOOL SELECT ( const SANIMSTRIKE &sStrikeEff, SSTRIKE &sStrike, EMPIECECHAR emPiece )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L111) **call_expression** `m_arrayStrikes.clear()`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L112) **call_expression** `SLOT_SELECT(emPiece)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L114) **call_expression** `m_arrayStrikes.empty()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L114) **if_statement** `if ( m_arrayStrikes.empty() )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L114) **return_statement** `return FALSE;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L116) **call_expression** `SSTRIKE_COMP()`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L116) **call_expression** `m_arrayStrikes.begin()`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L116) **call_expression** `m_arrayStrikes.end()`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L116) **call_expression** `std::sort ( m_arrayStrikes.begin(), m_arrayStrikes.end(), SSTRIKE_COMP() )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L119) **assignment_expression** `sStrike = *m_arrayStrikes.begin()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L119) **call_expression** `m_arrayStrikes.begin()`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L121) **return_statement** `return TRUE;`

### SSTRIKE — [L133–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L133-L137)

`SSTRIKE () : fLeng(0.0f), vPos(0,0,0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SSTRIKE — [L139–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L139-L144)

`SSTRIKE ( D3DXVECTOR3 _vpos, D3DXVECTOR3 _vtarget ) : vPos(_vpos)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L142) **binary_expression** `_vtarget - vPos`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L142) **init_declarator** `vLeng = _vtarget - vPos`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L143) **assignment_expression** `fLeng = D3DXVec3LengthSq ( &vLeng )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L143) **call_expression** `D3DXVec3LengthSq ( &vLeng )`

### SSTRIKE_COMP — [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L150)

`SSTRIKE_COMP ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator() — [L153–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L153-L156)

`bool operator() ( const SSTRIKE &lvalue, const SSTRIKE &rvalue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L155) **binary_expression** `lvalue.fLeng < rvalue.fLeng`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L155) **return_statement** `return lvalue.fLeng < rvalue.fLeng;`

### GETSTRIKE_NAME — [L160–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L160-L170)

`inline std::string GETSTRIKE_NAME ( int nIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L162) **binary_expression** `nIndex >= nSTRIKE_SIZE`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L162) **call_expression** `std::string("<string>")`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L162) **if_statement** `if ( nIndex >= nSTRIKE_SIZE )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L162) **return_statement** `return std::string("<string>");`
- [L164–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L164-L167) **init_declarator** `strSTRIKES[nSTRIKE_SIZE] = { STRACE_ARROW01 }`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L169) **return_statement** `return strSTRIKES[nIndex];`

### CSELECTOR — [L185–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L185-L189)

`CSELECTOR ( const D3DXVECTOR3 &_tarpos, DxCharPart *_pcharpart ) : m_vTARPOS(_tarpos), m_pCharPart(_pcharpart)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SLOT_SELECT — [L192–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L192-L205)

`void SLOT_SELECT ( EMPIECECHAR emPIECE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L197) **binary_expression** `i<nSTRIKE_SIZE`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L197) **for_statement** `for ( int i=0; i<nSTRIKE_SIZE; ++i )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L197) **init_declarator** `i=0`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L197) **update_expression** `++i`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L199) **call_expression** `GETSTRIKE_NAME(i)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L199) **call_expression** `m_pCharPart[emPIECE].GetTracePos(GETSTRIKE_NAME(i))`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L199) **if_statement** `if ( m_pCharPart[emPIECE].GetTracePos(GETSTRIKE_NAME(i)) )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L201) **call_expression** `GETSTRIKE_NAME(i)`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L201) **call_expression** `m_pCharPart[emPIECE].CalculateVertexInflu ( GETSTRIKE_NAME(i), vSTRIKE, vNORMAL )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L202) **call_expression** `SSTRIKE(vSTRIKE,m_vTARPOS)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L202) **call_expression** `m_arrayStrikes.push_back ( SSTRIKE(vSTRIKE,m_vTARPOS) )`

### SELECT — [L208–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L208-L221)

`BOOL SELECT ( SSTRIKE &sStrike )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L210) **call_expression** `m_arrayStrikes.clear()`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L211) **binary_expression** `i<PIECE_SIZE`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L211) **call_expression** `EMPIECECHAR(i)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L211) **call_expression** `SLOT_SELECT ( EMPIECECHAR(i) )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L211) **for_statement** `for ( int i=0; i<PIECE_SIZE; ++i )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L211) **init_declarator** `i=0`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L211) **update_expression** `++i`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L213) **call_expression** `m_arrayStrikes.empty()`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L213) **if_statement** `if ( m_arrayStrikes.empty() )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L213) **return_statement** `return FALSE;`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L215) **call_expression** `SSTRIKE_COMP()`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L215) **call_expression** `m_arrayStrikes.begin()`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L215) **call_expression** `m_arrayStrikes.end()`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L215) **call_expression** `std::sort ( m_arrayStrikes.begin(), m_arrayStrikes.end(), SSTRIKE_COMP() )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L218) **assignment_expression** `sStrike = *m_arrayStrikes.begin()`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L218) **call_expression** `m_arrayStrikes.begin()`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L220) **return_statement** `return TRUE;`

## Global, member initializer and inline expression evidence
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L4) **binary_expression** `_MSC_VER > 1000`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L41) **init_declarator** `nSTRIKE_SIZE=4`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L159) **init_declarator** `nSTRIKE_SIZE=1`

## Call-name cross-reference candidates
- [`CalculateVertexInflu`](../../../symbols/31.md#sym-31f79b16092e5a84da0cdd4bf593dbd3177c5f36): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L86), [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L201)
- [`D3DXVec3LengthSq`](../../../symbols/42.md#sym-4260d59ad0e778b38295382480ffdb703a346519): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L25), [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L143)
- [`EMPIECECHAR`](../../../symbols/8e.md#sym-8e3163dca93fdcba9223d4026c4b7e267fbb2184): [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L211)
- [`GETSTRIKE_NAME`](../../../symbols/08.md#sym-08a83624ee8e2819bf2f746fea4c9c9ca8820739): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L84), [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L86), [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L199), [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L201)
- [`GetTracePos`](../../../symbols/4b.md#sym-4becaad5df90884277b49e19b8c441e08cba4406): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L84), [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L199)
- [`SLOT_SELECT`](../../../symbols/c8.md#sym-c8a1eefd5ee1c6bee751a549c9907ccd67a89036): [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L96), [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L112), [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L211)
- [`SSTRIKE`](../../../symbols/69.md#sym-69535738ce12d0cd510cd96cba0018f218f06e0a): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L87), [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L202)
- [`SSTRIKE_COMP`](../../../symbols/10.md#sym-108afd528b4f051236e85540b4281240ab784fb5): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L100), [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L116), [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L215)
- [`begin`](../../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L100), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L103), [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L116), [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L119), [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L215), [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L218)
- [`clear`](../../../symbols/16.md#sym-168cbb2ea52b9e34d271accecfa7d7951e948a99): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L95), [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L111), [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L210)
- [`empty`](../../../symbols/ad.md#sym-ad87109bfff0765f4dd8cf4943b04d16a4070fea): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L98), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L114), [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L213)
- [`end`](../../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L100), [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L116), [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L215)
- [`push_back`](../../../symbols/1f.md#sym-1f89f3103b6ade7028ab38d41f8e2ebe6152f8e0): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L87), [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L202)
- [`sort`](../../../symbols/98.md#sym-98c4b8f6e2d770a0f2b54233669d65ff6eddc472): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L100), [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L116), [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L215)
- [`string`](../../../symbols/ec.md#sym-ecb252044b5ea0f679ee78ec1a12904739e2904d): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L44), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L162)

## Lexical fallback (review macro or parser coverage)
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L65) `DxCharPart* m_pCharPart;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L70) `CSELECTOR ( const D3DXVECTOR3 &_tarpos, DxCharPart *_pcharpart ) :`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L180) `DxCharPart* m_pCharPart;`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h#L185) `CSELECTOR ( const D3DXVECTOR3 &_tarpos, DxCharPart *_pcharpart ) :`
