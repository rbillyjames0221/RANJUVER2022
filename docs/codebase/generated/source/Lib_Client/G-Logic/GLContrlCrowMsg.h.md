# RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h

Source: [RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h)

- Encoding: `cp949`; lines: 209
- Parsed function definitions: 12; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L2) `GLContrlBaseMsg.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L4) `GLPVPTyrannyDefine.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPVPTyrannyDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyDefine.h)

## Types, fields, declarations, enumerators and macros
- [L22–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L22-L31) **struct_specifier** `SNETCROW`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L24) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L25) **field_declaration** `DWORD dwGlobID;`
- [L34–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L34-L53) **struct_specifier** `SNETCROW_MOVETO`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L36) **field_declaration** `DWORD dwActState;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L37) **field_declaration** `D3DXVECTOR3 vCurPos;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L38) **field_declaration** `D3DXVECTOR3 vTarPos;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L39) **field_declaration** `DWORD dwCellID;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L40) **field_declaration** `BOOL bTrace;`
- [L56–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L56-L71) **struct_specifier** `SNETCROW_ATTACK`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L58) **field_declaration** `EMCROW emTarCrow;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L59) **field_declaration** `DWORD dwTarID;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L60) **field_declaration** `DWORD dwAType;`
- [L74–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L74-L87) **struct_specifier** `SNETCROW_AVOID`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L76) **field_declaration** `EMCROW emTarCrow;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L77) **field_declaration** `DWORD dwTarID;`
- [L90–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L90-L109) **struct_specifier** `SNETCROW_DAMAGE`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L92) **field_declaration** `EMCROW emTarCrow;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L93) **field_declaration** `DWORD dwTarID;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L94) **field_declaration** `int nDamage;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L95) **field_declaration** `DWORD dwNowHP;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L96) **field_declaration** `DWORD dwDamageFlag;`
- [L111–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L111-L159) **struct_specifier** `SNETCROW_SKILL`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L113) **field_declaration** `DWORD dwAType;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L114) **field_declaration** `SNATIVEID skill_id;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L115) **field_declaration** `WORD skill_lev;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L117) **field_declaration** `D3DXVECTOR3 vTARPOS;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L118) **field_declaration** `WORD wTARNUM;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L119) **field_declaration** `STARID sTARIDS[EMTARGET_NET];`
- [L162–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L162-L173) **struct_specifier** `SNETCROW_TYRANNY_OWNER`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L164) **field_declaration** `WORD wTyrannyOwner;`
- [L176–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L176-L189) **struct_specifier** `SNETCROW_TYRANNY_DAMAGE`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L178) **field_declaration** `float fTyrannyDamage[TYRANNY_SCHOOL_SIZE];`
- [L193–204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L193-L204) **struct_specifier** `SNETCROW_CAPTURE_THE_FLAG_SET_HIDE`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L195) **field_declaration** `bool bHide;`

## Function list
- [L27–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L27-L30) `SNETCROW () : dwGlobID(0)` → [`SNETCROW`](../../../symbols/cb.md#sym-cb594f598982e86cb8241ac649e205baa7af6b52)
- [L42–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L42-L52) `SNETCROW_MOVETO () : dwActState(NULL) , vCurPos(0,0,0) , vTarPos(0,0,0) , dwCellID(0) , bTrace(FALSE)` → [`SNETCROW_MOVETO`](../../../symbols/62.md#sym-6250e52bb420aadfdcfb00007731605a689cffae)
- [L62–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L62-L70) `SNETCROW_ATTACK () : emTarCrow(CROW_PC) , dwTarID(0) , dwAType(0)` → [`SNETCROW_ATTACK`](../../../symbols/87.md#sym-8706128bebb030d6f0ff49347fafaf24df8e82df)
- [L79–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L79-L86) `SNETCROW_AVOID () : emTarCrow(CROW_PC) , dwTarID(0)` → [`SNETCROW_AVOID`](../../../symbols/d4.md#sym-d488ef3a212790d218096969cabfe9adbeccb8e4)
- [L98–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L98-L108) `SNETCROW_DAMAGE () : emTarCrow(CROW_PC) , dwTarID(0) , nDamage(0) , dwNowHP(0) , dwDamageFlag(DAMAGE_TYPE_NONE)` → [`SNETCROW_DAMAGE`](../../../symbols/9e.md#sym-9e66f952fa2f8a695a0f20983dc039b3c14bfacb)
- [L121–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L121-L132) `SNETCROW_SKILL () : SNETCROW() , dwAType(0) , skill_id(0,0) , skill_lev(0) , vTARPOS(0,0,0) , wTARNUM(0)` → [`SNETCROW_SKILL`](../../../symbols/98.md#sym-980790f4220c8c322cfa291ddbdc08c69aef5af4)
- [L134–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L134-L137) `void CALCSIZE ()` → [`CALCSIZE`](../../../symbols/0f.md#sym-0f7b2bbcf20d40204f5dfc8b9a7ba4eaab0b75d2)
- [L139–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L139-L153) `BOOL ADDTARGET ( EMCROW emCrow, DWORD dwID )` → [`ADDTARGET`](../../../symbols/f3.md#sym-f3d17462ce4e5cf7daf1fca181a1cc6f4caf0b44)
- [L155–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L155-L158) `BOOL ADDTARGET ( const STARID &starget )` → [`ADDTARGET`](../../../symbols/f3.md#sym-f3d17462ce4e5cf7daf1fca181a1cc6f4caf0b44)
- [L166–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L166-L172) `SNETCROW_TYRANNY_OWNER () : wTyrannyOwner( TYRANNY_SCHOOL_SIZE )` → [`SNETCROW_TYRANNY_OWNER`](../../../symbols/cf.md#sym-cfcbdb6173d7bfba3c526e44b8365b9667eb75ba)
- [L180–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L180-L188) `SNETCROW_TYRANNY_DAMAGE ()` → [`SNETCROW_TYRANNY_DAMAGE`](../../../symbols/f7.md#sym-f7ef2bb08acbbc40cf469a1a47358b81095a08f9)
- [L197–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L197-L203) `SNETCROW_CAPTURE_THE_FLAG_SET_HIDE () : bHide( false )` → [`SNETCROW_CAPTURE_THE_FLAG_SET_HIDE`](../../../symbols/58.md#sym-58defe43e32e0f3a3ed1a9605baf61acfea373fd)

### SNETCROW — [L27–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L27-L30)

`SNETCROW () : dwGlobID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SNETCROW_MOVETO — [L42–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L42-L52)

`SNETCROW_MOVETO () : dwActState(NULL) , vCurPos(0,0,0) , vTarPos(0,0,0) , dwCellID(0) , bTrace(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L49) **assignment_expression** `nmg.dwSize = sizeof(SNETCROW_MOVETO)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L49) **sizeof_expression** `sizeof(SNETCROW_MOVETO)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L50) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CROW_MOVETO`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L51) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L51) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETCROW_ATTACK — [L62–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L62-L70)

`SNETCROW_ATTACK () : emTarCrow(CROW_PC) , dwTarID(0) , dwAType(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L67) **assignment_expression** `nmg.dwSize = sizeof(SNETCROW_ATTACK)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L67) **sizeof_expression** `sizeof(SNETCROW_ATTACK)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L68) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CROW_ATTACK`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L69) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L69) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETCROW_AVOID — [L79–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L79-L86)

`SNETCROW_AVOID () : emTarCrow(CROW_PC) , dwTarID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L83) **assignment_expression** `nmg.dwSize = sizeof(SNETCROW_AVOID)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L83) **sizeof_expression** `sizeof(SNETCROW_AVOID)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L84) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CROW_AVOID`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L85) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L85) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETCROW_DAMAGE — [L98–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L98-L108)

`SNETCROW_DAMAGE () : emTarCrow(CROW_PC) , dwTarID(0) , nDamage(0) , dwNowHP(0) , dwDamageFlag(DAMAGE_TYPE_NONE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L105) **assignment_expression** `nmg.dwSize = sizeof(SNETCROW_DAMAGE)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L105) **sizeof_expression** `sizeof(SNETCROW_DAMAGE)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L106) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CROW_DAMAGE`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L107) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L107) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETCROW_SKILL — [L121–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L121-L132)

`SNETCROW_SKILL () : SNETCROW() , dwAType(0) , skill_id(0,0) , skill_lev(0) , vTARPOS(0,0,0) , wTARNUM(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L129) **assignment_expression** `nmg.dwSize = sizeof(SNETCROW_SKILL)`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L129) **sizeof_expression** `sizeof(SNETCROW_SKILL)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L130) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CROW_SKILL`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L131) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L131) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### CALCSIZE — [L134–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L134-L137)

`void CALCSIZE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L136) **assignment_expression** `nmg.dwSize = sizeof(SNETCROW_SKILL) - ( sizeof(STARID) * (EMTARGET_NET - wTARNUM) )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L136) **binary_expression** `EMTARGET_NET - wTARNUM`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L136) **binary_expression** `sizeof(SNETCROW_SKILL) - ( sizeof(STARID) * (EMTARGET_NET - wTARNUM) )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L136) **binary_expression** `sizeof(STARID) * (EMTARGET_NET - wTARNUM)`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L136) **sizeof_expression** `sizeof(SNETCROW_SKILL)`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L136) **sizeof_expression** `sizeof(STARID)`

### ADDTARGET — [L139–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L139-L153)

`BOOL ADDTARGET ( EMCROW emCrow, DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L141) **binary_expression** `wTARNUM>=EMTARGET_NET`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L141) **if_statement** `if ( wTARNUM>=EMTARGET_NET )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L143) **return_statement** `return FALSE;`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L147) **assignment_expression** `sTARIDS[wTARNUM].wCrow = static_cast<EMCROW>(emCrow)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L147) **call_expression** `static_cast<EMCROW>(emCrow)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L148) **assignment_expression** `sTARIDS[wTARNUM].wID = static_cast<WORD>(dwID)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L148) **call_expression** `static_cast<WORD>(dwID)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L149) **update_expression** `wTARNUM++`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L150) **call_expression** `CALCSIZE ()`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L151) **return_statement** `return TRUE;`

### ADDTARGET — [L155–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L155-L158)

`BOOL ADDTARGET ( const STARID &starget )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L157) **call_expression** `ADDTARGET(starget.GETCROW(),starget.GETID())`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L157) **call_expression** `starget.GETCROW()`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L157) **call_expression** `starget.GETID()`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L157) **return_statement** `return ADDTARGET(starget.GETCROW(),starget.GETID());`

### SNETCROW_TYRANNY_OWNER — [L166–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L166-L172)

`SNETCROW_TYRANNY_OWNER () : wTyrannyOwner( TYRANNY_SCHOOL_SIZE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L169) **assignment_expression** `nmg.dwSize = sizeof(SNETCROW_TYRANNY_OWNER)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L169) **sizeof_expression** `sizeof(SNETCROW_TYRANNY_OWNER)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L170) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_CROW_OWNER`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L171) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L171) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETCROW_TYRANNY_DAMAGE — [L180–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L180-L188)

`SNETCROW_TYRANNY_DAMAGE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L182) **binary_expression** `i< TYRANNY_SCHOOL_SIZE`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L182) **for_statement** `for ( int i=0; i< TYRANNY_SCHOOL_SIZE; ++ i )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L182) **init_declarator** `i=0`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L182) **update_expression** `++ i`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L183) **assignment_expression** `fTyrannyDamage[i] = 0.0f`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L185) **assignment_expression** `nmg.dwSize = sizeof(SNETCROW_TYRANNY_DAMAGE)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L185) **sizeof_expression** `sizeof(SNETCROW_TYRANNY_DAMAGE)`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L186) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_CROW_DAMAGE`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L187) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L187) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETCROW_CAPTURE_THE_FLAG_SET_HIDE — [L197–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L197-L203)

`SNETCROW_CAPTURE_THE_FLAG_SET_HIDE () : bHide( false )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L200) **assignment_expression** `nmg.dwSize = sizeof(SNETCROW_CAPTURE_THE_FLAG_SET_HIDE)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L200) **sizeof_expression** `sizeof(SNETCROW_CAPTURE_THE_FLAG_SET_HIDE)`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L201) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_CROW_HIDE`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L202) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L202) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

## Call-name cross-reference candidates
- [`ADDTARGET`](../../../symbols/f3.md#sym-f3d17462ce4e5cf7daf1fca181a1cc6f4caf0b44): [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L157)
- [`CALCSIZE`](../../../symbols/0f.md#sym-0f7b2bbcf20d40204f5dfc8b9a7ba4eaab0b75d2): [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L150)
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L51), [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L69), [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L85), [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L107), [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L131), [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L171), [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L187), [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L202)
- [`GETCROW`](../../../symbols/85.md#sym-85025ac0c6cf40f857c0b6226a5aef046746af4b): [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L157)
- [`GETID`](../../../symbols/ba.md#sym-baccdb5b6cb34e1ba7c309afaeddff1a4468329e): [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L157)
- [`static_cast`](../../../symbols/b0.md#sym-b07a87de0d75e1f3a716ff5035e105216d98e310): [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L147), [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L148)

## Lexical fallback (review macro or parser coverage)
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCrowMsg.h#L145) `else`
