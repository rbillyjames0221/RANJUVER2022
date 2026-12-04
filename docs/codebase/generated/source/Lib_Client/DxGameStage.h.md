# RanSource/Lib_Client/DxGameStage.h

Source: [RanSource/Lib_Client/DxGameStage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h)

- Encoding: `cp949`; lines: 180
- Parsed function definitions: 5; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L7) `DxStage.h` — relative-exact: [RanSource/Lib_Client/DxStage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxStage.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L9) `GLCharacter.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLCharacter.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L10) `D3DApp.h` — basename-candidate: [RanSource/Lib_Engine/DxFrame/d3dapp.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L2-L3) **preproc_def** `#define DXGAMESTAGE_H_`
- [L12–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L12-L137) **struct_specifier** `DxCharJoinData`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L14) **field_declaration** `bool m_bCharJoin;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L15) **field_declaration** `DWORD m_dwCharID;`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L17) **field_declaration** `DWORD m_dwClientID;`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L18) **field_declaration** `DWORD m_dwGaeaID;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L19) **field_declaration** `SNATIVEID m_sMapID;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L20) **field_declaration** `D3DXVECTOR3 m_vPos;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L24) **field_declaration** `DWORD m_dwPutOnItems;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L25) **field_declaration** `DWORD m_dwNumInvenItem;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L26) **field_declaration** `DWORD m_dwNumVNInvenItem;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L27) **field_declaration** `DWORD m_dwNumSkill;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L28) **field_declaration** `DWORD m_dwNumQuestProc;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L29) **field_declaration** `DWORD m_dwNumQuestEnd;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L30) **field_declaration** `DWORD m_dwChargeItem;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L31) **field_declaration** `DWORD m_dwClubMember;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L32) **field_declaration** `DWORD m_dwClubAlliance;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L33) **field_declaration** `DWORD m_dwClubBattle;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L34) **field_declaration** `DWORD m_dwItemCoolTime;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L37) **field_declaration** `DWORD m_dwReceiveInvenItem;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L38) **field_declaration** `DWORD m_dwReceiveVNInvenItem;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L39) **field_declaration** `DWORD m_dwReceiveSkill;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L40) **field_declaration** `DWORD m_dwReceiveQuestProc;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L41) **field_declaration** `DWORD m_dwReceiveQuestEnd;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L42) **field_declaration** `DWORD m_dwReceiveChargeItem;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L43) **field_declaration** `DWORD m_dwReceiveClubMember;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L44) **field_declaration** `DWORD m_dwReceiveClubAlliance;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L45) **field_declaration** `DWORD m_dwReceiveClubBattle;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L46) **field_declaration** `DWORD m_dwReceiveItemCoolTime;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L48) **field_declaration** `bool m_bReceiveClubInfo;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L50) **field_declaration** `GLCLUB m_cCLUB;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L51) **field_declaration** `SCHARDATA2 m_CharData2;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L54) **field_declaration** `bool m_bReceiveItemFood;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L57) **field_declaration** `DWORD m_dwNumActivityProg;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L58) **field_declaration** `DWORD m_dwNumActivityDone;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L59) **field_declaration** `DWORD m_dwReceiveActivityProg;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L60) **field_declaration** `DWORD m_dwReceiveActivityDone;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L106) **field_declaration** `void ResetData ();`
- [L139–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L139-L178) **class_specifier** `DxGameStage`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L142) **field_declaration** `D3DCAPSQ m_d3dCaps;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L143) **field_declaration** `D3DSURFACE_DESC m_d3dsdBackBuffer;`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L145) **field_declaration** `DxCharJoinData m_CharJoinData;`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L147) **field_declaration** `BOOL m_bUseInterface;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L150) **field_declaration** `void OnInitLogin ();`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L152) **field_declaration** `void ResetCharJoinData ();`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L158) **field_declaration** `void SetSelectChar ( SCHARINFO_LOBBY *pCharInfo );`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L161) **field_declaration** `virtual HRESULT OneTimeSceneInit ( HWND hWnd, WORD wWidth, WORD wHeight, const char* szAppPath );`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L162) **field_declaration** `virtual HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L163) **field_declaration** `virtual HRESULT RestoreDeviceObjects ();`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L164) **field_declaration** `virtual HRESULT InvalidateDeviceObjects ();`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L165) **field_declaration** `virtual HRESULT DeleteDeviceObjects ();`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L166) **field_declaration** `virtual HRESULT FinalCleanup ();`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L169) **field_declaration** `virtual HRESULT FrameMove ( float m_fTime, float m_fElapsedTime );`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L170) **field_declaration** `virtual HRESULT Render ();`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L172) **field_declaration** `virtual void MsgProcess ( NET_MSG_GENERIC* nmg );`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L173) **field_declaration** `virtual HRESULT ReSizeWindow ( WORD wWidth, WORD wHeight );`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L176) **declaration** `DxGameStage(void);`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L177) **declaration** `~DxGameStage(void);`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L1) `#ifndef DXGAMESTAGE_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L2) `#define DXGAMESTAGE_H_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L4) `#if _MSC_VER > 1000`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L6) `#endif`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L124) `#if defined(VN_PARAM)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L126) `#endif`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L180) `#endif`

## Function list
- [L62–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L62-L104) `DxCharJoinData () : m_bCharJoin(false), m_dwCharID(0), m_dwClientID(0), m_dwGaeaID(0), m_sMapID(0,0), m_vPos(0,0,0), m_dwPutOnItems(0), m_dwNumInvenItem(0), m_dwNumVNInvenItem(0), m_dwNumSkill(0), m_dwNumQuestProc(0), m_dwNumQuestEnd(0), m_dwChargeItem(0), m_dwClubMember(0), m_dwClubAlliance(0), m_dwClubBattle(0), m_dwItemCoolTime(0), m_dwReceiveInvenItem(0), m_dwReceiveVNInvenItem(0), m_dwReceiveSkill(0), m_dwReceiveQuestProc(0), m_dwReceiveQuestEnd(0), m_dwReceiveChargeItem(0), m_dwReceiveClubMember(0), m_dwReceiveClubAlliance(0), m_dwReceiveClubBattle(0), m_dwReceiveItemCoolTime(0), m_bReceiveClubInfo(false), /*itemfood system, Juver, 2017/05/25 */ m_bReceiveItemFood(false), /*activity system, Juver, 2017/10/30 */ m_dwNumActivityProg(0), m_dwNumActivityDone(0), m_dwReceiveActivityProg(0), m_dwReceiveActivityDone(0)` → [`DxCharJoinData`](../../symbols/7b.md#sym-7bb22cc8f2cae1815dae7cbb0d2ca513ef2fec73)
- [L108–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L108-L136) `bool CheckReceive ()` → [`CheckReceive`](../../symbols/71.md#sym-71a2b68708eb2461f2b471f2def9e60cc1bbe6de)
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L154) `DWORD GetGaeaID ()` → [`GetGaeaID`](../../symbols/db.md#sym-dbd60313d02a743bf7156599e5688ad42a4ecdf4)
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L155) `DWORD GetClientID ()` → [`GetClientID`](../../symbols/88.md#sym-8834aef7401679c89dd439c1afc74d97df255c9d)
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L156) `const DxCharJoinData& GetCharJoinData()` → [`GetCharJoinData`](../../symbols/d5.md#sym-d5a304f71d5c24c00c27dff979acd5f22c7645b2)

### DxCharJoinData — [L62–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L62-L104)

`DxCharJoinData () : m_bCharJoin(false), m_dwCharID(0), m_dwClientID(0), m_dwGaeaID(0), m_sMapID(0,0), m_vPos(0,0,0), m_dwPutOnItems(0), m_dwNumInvenItem(0), m_dwNumVNInvenItem(0), m_dwNumSkill(0), m_dwNumQuestProc(0), m_dwNumQuestEnd(0), m_dwChargeItem(0), m_dwClubMember(0), m_dwClubAlliance(0), m_dwClubBattle(0), m_dwItemCoolTime(0), m_dwReceiveInvenItem(0), m_dwReceiveVNInvenItem(0), m_dwReceiveSkill(0), m_dwReceiveQuestProc(0), m_dwReceiveQuestEnd(0), m_dwReceiveChargeItem(0), m_dwReceiveClubMember(0), m_dwReceiveClubAlliance(0), m_dwReceiveClubBattle(0), m_dwReceiveItemCoolTime(0), m_bReceiveClubInfo(false), /*itemfood system, Juver, 2017/05/25 */ m_bReceiveItemFood(false), /*activity system, Juver, 2017/10/30 */ m_dwNumActivityProg(0), m_dwNumActivityDone(0), m_dwReceiveActivityProg(0), m_dwReceiveActivityDone(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CheckReceive — [L108–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L108-L136)

`bool CheckReceive ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L110) **if_statement** `if ( !m_bCharJoin )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L110) **return_statement** `return false;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L110) **unary_expression** `!m_bCharJoin`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L111) **binary_expression** `m_dwPutOnItems != SLOT_TSIZE`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L111) **if_statement** `if ( m_dwPutOnItems != SLOT_TSIZE )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L111) **return_statement** `return false;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L112) **binary_expression** `m_dwNumInvenItem!=m_dwReceiveInvenItem`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L112) **if_statement** `if ( m_dwNumInvenItem!=m_dwReceiveInvenItem )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L112) **return_statement** `return false;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L113) **binary_expression** `m_dwNumSkill!=m_dwReceiveSkill`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L113) **if_statement** `if ( m_dwNumSkill!=m_dwReceiveSkill )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L113) **return_statement** `return false;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L114) **binary_expression** `m_dwNumQuestProc!=m_dwReceiveQuestProc`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L114) **if_statement** `if ( m_dwNumQuestProc!=m_dwReceiveQuestProc )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L114) **return_statement** `return false;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L115) **binary_expression** `m_dwNumQuestEnd!=m_dwReceiveQuestEnd`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L115) **if_statement** `if ( m_dwNumQuestEnd!=m_dwReceiveQuestEnd )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L115) **return_statement** `return false;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L116) **binary_expression** `m_dwChargeItem!=m_dwReceiveChargeItem`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L116) **if_statement** `if ( m_dwChargeItem!=m_dwReceiveChargeItem )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L116) **return_statement** `return false;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L117) **binary_expression** `m_dwItemCoolTime!=m_dwItemCoolTime`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L117) **if_statement** `if ( m_dwItemCoolTime!=m_dwItemCoolTime )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L117) **return_statement** `return false;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L119) **if_statement** `if ( !m_bReceiveClubInfo )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L119) **return_statement** `return false;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L119) **unary_expression** `!m_bReceiveClubInfo`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L120) **binary_expression** `m_dwClubMember!=m_dwReceiveClubMember`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L120) **if_statement** `if ( m_dwClubMember!=m_dwReceiveClubMember )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L120) **return_statement** `return false;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L121) **binary_expression** `m_dwClubAlliance!=m_dwReceiveClubAlliance`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L121) **if_statement** `if ( m_dwClubAlliance!=m_dwReceiveClubAlliance )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L121) **return_statement** `return false;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L122) **binary_expression** `m_dwClubBattle!=m_dwReceiveClubBattle`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L122) **if_statement** `if ( m_dwClubBattle!=m_dwReceiveClubBattle )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L122) **return_statement** `return false;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L125) **binary_expression** `m_dwNumVNInvenItem!=m_dwReceiveVNInvenItem`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L125) **if_statement** `if ( m_dwNumVNInvenItem!=m_dwReceiveVNInvenItem )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L125) **return_statement** `return false;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L129) **if_statement** `if ( !m_bReceiveItemFood )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L129) **return_statement** `return false;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L129) **unary_expression** `!m_bReceiveItemFood`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L132) **binary_expression** `m_dwNumActivityProg!=m_dwReceiveActivityProg`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L132) **if_statement** `if ( m_dwNumActivityProg!=m_dwReceiveActivityProg )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L132) **return_statement** `return false;`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L133) **binary_expression** `m_dwNumActivityDone!=m_dwReceiveActivityDone`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L133) **if_statement** `if ( m_dwNumActivityDone!=m_dwReceiveActivityDone )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L133) **return_statement** `return false;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L135) **return_statement** `return true;`

### GetGaeaID — [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L154)

`DWORD GetGaeaID ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L154) **return_statement** `return m_CharJoinData.m_dwGaeaID;`

### GetClientID — [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L155)

`DWORD GetClientID ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L155) **return_statement** `return m_CharJoinData.m_dwClientID;`

### GetCharJoinData — [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L156)

`const DxCharJoinData& GetCharJoinData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L156) **return_statement** `return m_CharJoinData;`

## Global, member initializer and inline expression evidence
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L4) **binary_expression** `_MSC_VER > 1000`

## Lexical fallback (review macro or parser coverage)
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L158) `void SetSelectChar ( SCHARINFO_LOBBY *pCharInfo );`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L161) `virtual HRESULT OneTimeSceneInit ( HWND hWnd, WORD wWidth, WORD wHeight, const char* szAppPath );`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h#L172) `virtual void MsgProcess ( NET_MSG_GENERIC* nmg );`
