# RanSource/Lib_Client/G-Logic/GLMaterial.h

Source: [RanSource/Lib_Client/G-Logic/GLMaterial.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h)

- Encoding: `cp949`; lines: 211
- Parsed function definitions: 44; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L7) `deque` — external/unresolved
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L9) `./GLACTOR.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLACTOR.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLACTOR.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L11) `./GLMobSchedule.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLMobSchedule.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L13) `./GLCrowData.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCrowData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowData.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L14) `../../Lib_Engine/NaviMesh/Actor.h` — relative-casefold: [RanSource/Lib_Engine/NaviMesh/actor.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/actor.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L16) `../../Lib_Engine/Meshs/DxSkinChar.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxSkinChar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinChar.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L2-L3) **preproc_def** `#define GLMETERIAL_H_`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L19) **class_specifier** `GLLandMan`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L20) **class_specifier** `GLLandNode`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L21) **type_definition** `typedef SQUADNODE<GLLandNode> LANDQUADNODE;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L25) **class_specifier** `GLChar`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L26) **type_definition** `typedef GLChar* PGLCHAR;`
- [L29–204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L29-L204) **class_specifier** `GLMaterial`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L32) **field_declaration** `PCROWDATA m_pCrowData;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L33) **field_declaration** `SNATIVEID m_sNativeID;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L37) **field_declaration** `LPDIRECT3DDEVICEQ m_pd3dDevice;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L38) **field_declaration** `Actor m_actorMove;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L39) **field_declaration** `DxSkinChar* m_pSkinChar;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L41) **field_declaration** `D3DXVECTOR3 m_vDir;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L42) **field_declaration** `D3DXMATRIX m_matTrans;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L46) **field_declaration** `D3DXVECTOR3 m_vMaxOrg;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L47) **field_declaration** `D3DXVECTOR3 m_vMinOrg;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L50) **field_declaration** `D3DXVECTOR3 m_vMax;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L51) **field_declaration** `D3DXVECTOR3 m_vMin;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L56) **field_declaration** `DWORD m_dwGlobID;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L58) **field_declaration** `SNATIVEID m_sMapID;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L59) **field_declaration** `DWORD m_dwCeID;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L61) **field_declaration** `GLLandMan* m_pLandMan;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L62) **field_declaration** `SGLNODE<GLMaterial*>* m_pGlobNode;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L63) **field_declaration** `LANDQUADNODE* m_pQuadNode;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L64) **field_declaration** `SGLNODE<GLMaterial*>* m_pCellNode;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L66) **field_declaration** `DWORD m_dwGatherCharID;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L67) **field_declaration** `float m_fGatherTime;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L71) **field_declaration** `float m_fAge;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L72) **field_declaration** `EMACTIONTYPE m_Action;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L73) **field_declaration** `DWORD m_dwActState;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L74) **field_declaration** `DWORD m_dwCFlag;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L75) **field_declaration** `D3DXVECTOR3 m_vPos;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L76) **field_declaration** `D3DXVECTOR3 m_vGenPos;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L77) **field_declaration** `D3DXVECTOR3 m_vStartPos;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L78) **field_declaration** `float m_fIdleTime;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L82) **field_declaration** `GLMobSchedule* m_pMobSchedule;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L109) **field_declaration** `virtual BOOL IsDie () const;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L110) **field_declaration** `virtual BOOL IsValidBody () const;`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L160) **field_declaration** `virtual void SetBlockDamageBack( bool bSet );`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L163) **field_declaration** `void TurnAction ( EMACTIONTYPE toAction, bool bMsg=true );`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L169) **field_declaration** `DWORD GenerateGathering( DWORD dwGaeaID, bool& bDrop );`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L170) **field_declaration** `float CalculateItemGenRate( float fGenRate, PGLCHAR pChar, bool bParty );`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L173) **field_declaration** `NET_MSG_GENERIC* ReqNetMsg_Drop ();`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L176) **type_definition** `typedef std::vector<DWORD> VECPC;`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L177) **type_definition** `typedef VECPC::iterator VECPC_ITER;`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L179) **field_declaration** `DWORD m_dwPC_AMOUNT;`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L180) **field_declaration** `VECPC m_vecPC_VIEW;`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L182) **field_declaration** `void INSERT_PC_VIEW ( DWORD dwGAEAID );`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L185) **field_declaration** `HRESULT UpdateViewAround ();`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L186) **field_declaration** `HRESULT SendMsgViewAround ( NET_MSG_GENERIC* nmg );`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L190) **field_declaration** `HRESULT UpateAnimation ( float fTime, float fElapsedTime );`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L193) **field_declaration** `HRESULT FrameMove ( float fTime, float fElapsedTime );`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L194) **field_declaration** `HRESULT UpdateGathering( float fElapsedTime );`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L195) **field_declaration** `HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME &cv, BOOL bRendAABB );`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L198) **field_declaration** `void RESET_DATA ();`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L199) **field_declaration** `HRESULT CreateMaterial ( GLMobSchedule *pMobSchedule, GLLandMan* pLandMan, SNATIVEID sCROWID, LPDIRECT3DDEVICEQ pd3dDevice=NULL, LPD3DXVECTOR3 pPos=NULL );`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L202) **declaration** `GLMaterial(void);`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L203) **declaration** `~GLMaterial(void);`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L206) **type_definition** `typedef GLMaterial* PGLMATERIAL;`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L208) **type_definition** `typedef CGLLIST<PGLMATERIAL> GLMATERIALLIST;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L209) **type_definition** `typedef SGLNODE<PGLMATERIAL> GLMATERIALNODE;`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L1) `#ifndef GLMETERIAL_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L2) `#define GLMETERIAL_H_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L4) `#if _MSC_VER > 1000`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L6) `#endif`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L18) `#ifndef GLLandMan`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L22) `#endif`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L24) `#ifndef GLChar`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L27) `#endif`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L211) `#endif`

## Function list
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L85) `GLMobSchedule* GetMobSchedule ()` → [`GetMobSchedule`](../../../symbols/90.md#sym-90243783812a02b4ab880a710f8399c971cb70bc)
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L88) `BOOL IsACTION ( EMACTIONTYPE emCur ) const` → [`IsACTION`](../../../symbols/9c.md#sym-9c748eebb50e1f2ac295410ed3683b8eb9ca4295)
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L89) `BOOL ISDIE () const` → [`ISDIE`](../../../symbols/54.md#sym-5469d43a3ba891107f272c16f412a174384fbd48)
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L90) `BOOL IsSTATE ( DWORD dwState ) const` → [`IsSTATE`](../../../symbols/1e.md#sym-1e2248d0617cd90a0b6d036ec6f55d373028787a)
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L93) `void SetSTATE ( DWORD dwState )` → [`SetSTATE`](../../../symbols/54.md#sym-5472ba9b41bd6c7727fd0996d2605797a06c6868)
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L94) `void ReSetSTATE ( DWORD dwState )` → [`ReSetSTATE`](../../../symbols/1f.md#sym-1f4f1f4e00ca13a1f1f86f31405ec3a3bac0117a)
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L97) `DWORD GetGlobID ()` → [`GetGlobID`](../../../symbols/88.md#sym-88133e82b693d05eb1f22dbfa46e668d821886c4)
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L103) `virtual EMCROW GetCrow () const` → [`GetCrow`](../../../symbols/53.md#sym-533cca72b2f9296820aaf7f2c82d5f1459da7de5)
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L104) `virtual DWORD GetCtrlID () const` → [`GetCtrlID`](../../../symbols/c0.md#sym-c0f8b4466568374a30e09b7c84d841706d89eb57)
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L106) `virtual DWORD GetPartyID () const` → [`GetPartyID`](../../../symbols/d3.md#sym-d34935ae788b4ced6dbfd2885d98ce55b5626425)
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L108) `virtual BOOL IsAction ( EMACTIONTYPE emCur ) const` → [`IsAction`](../../../symbols/88.md#sym-883f141cac5c54221aa9e0ef184c6c3157ba685a)
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L112) `virtual const D3DXVECTOR3& GetPosition () const` → [`GetPosition`](../../../symbols/2e.md#sym-2e5b7ed23375f6dd2f716f60dcb89e1ef6ef9214)
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L113) `virtual WORD GetBodyRadius () const` → [`GetBodyRadius`](../../../symbols/83.md#sym-833aa52bfdc0c1b6b5af7a5d901d055d8150368b)
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L115) `virtual DWORD GETHOLDBLOW () const` → [`GETHOLDBLOW`](../../../symbols/b5.md#sym-b587f3b569994a0271bc75ef3eb26aa05ff5a0c2)
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L116) `virtual const SRESIST& GETRESIST () const` → [`GETRESIST`](../../../symbols/e3.md#sym-e3a277d2fcab06e059b7593f6c91f0d4a577c859)
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L117) `virtual WORD GetLevel () const` → [`GetLevel`](../../../symbols/85.md#sym-856ff6787eb41881b3d65bae2520eeeda4fa1bb0)
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L119) `virtual DWORD GETHP () const` → [`GETHP`](../../../symbols/9c.md#sym-9c1787d7d7dbfba690918b06f247cff3363f4997)
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L120) `virtual DWORD GetNowHP () const` → [`GetNowHP`](../../../symbols/05.md#sym-05dacff62755f80f16d9732fe936b0ea77b5c157)
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L121) `virtual DWORD GetMaxHP () const` → [`GetMaxHP`](../../../symbols/e0.md#sym-e01bcffc95b5fd8fff7d20e84f3f63069d98e9b8)
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L123) `virtual WORD GetNowMP () const` → [`GetNowMP`](../../../symbols/b2.md#sym-b24d6171a5c767fe784e6ef8c29264f57b81f5f1)
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L124) `virtual WORD GetMaxMP () const` → [`GetMaxMP`](../../../symbols/12.md#sym-12c372dca1acfc329d4c1c0f65f4e7b5d4502494)
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L126) `virtual WORD GetNowSP () const` → [`GetNowSP`](../../../symbols/2a.md#sym-2ac7fa51a4b2f4b0b98d8104a5906cbab2547277)
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L127) `virtual WORD GetMaxSP () const` → [`GetMaxSP`](../../../symbols/d5.md#sym-d5679a2639212c692d5e685846a27823238ca11f)
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L129) `virtual int GetDefense () const` → [`GetDefense`](../../../symbols/da.md#sym-da01562e472c79d41346d5d90ae99bc6191f903b)
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L130) `virtual DWORD GetBonusExp () const` → [`GetBonusExp`](../../../symbols/5f.md#sym-5fd7f96cd4d843c62d8b82e896193b69635223aa)
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L132) `virtual int GetAvoid () const` → [`GetAvoid`](../../../symbols/27.md#sym-27c8a9becc97da36cb486da38051fe77225d42e8)
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L133) `virtual EMBRIGHT GetBright () const` → [`GetBright`](../../../symbols/6f.md#sym-6f7d1b2d7a4e2be5a4742104cb26e5846fe6f3b0)
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L134) `virtual BOOL IsRunning () const` → [`IsRunning`](../../../symbols/5c.md#sym-5c7c00d73e62f551a11c989c8ca9606dd71d77e9)
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L136) `virtual DWORD ReceiveDamage ( const EMCROW emACrow, const DWORD dwAID, const DWORD dwDamage, const BOOL bShock )` → [`ReceiveDamage`](../../../symbols/27.md#sym-27a2e97bb754b035827e02db5c50d7be0a03e58c)
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L140) `virtual void ReceivePushPull ( const D3DXVECTOR3 &vMovePos, float fSpeed, bool bSkillMove, bool bReverseDir, bool bSkillDash, WORD wActionAnim )` → [`ReceivePushPull`](../../../symbols/42.md#sym-420b5e3169cf0db15d58b52fdaf5ab13096c34d4)
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L142) `virtual void STATEBLOW ( const SSTATEBLOW &sStateBlow )` → [`STATEBLOW`](../../../symbols/da.md#sym-da20b7c36aeb403cb9b3f3656509e5c4de99a14a)
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L143) `virtual void CURE_STATEBLOW ( DWORD dwCUREFLAG )` → [`CURE_STATEBLOW`](../../../symbols/ce.md#sym-ce0320a2c469b184d04eec6ecfde701713d5e589)
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L144) `virtual void BUFF_REMOVE( DWORD dwBuffFlag )` → [`BUFF_REMOVE`](../../../symbols/c2.md#sym-c25888e78b95414910d4dd9051d84d5e15f73c9d)
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L145) `virtual void VAR_BODY_POINT ( const EMCROW emACrow, const DWORD dwAID, const BOOL bPartySkill, int nvar_hp, int nvar_mp, int nvar_sp )` → [`VAR_BODY_POINT`](../../../symbols/33.md#sym-337ab6e1a351826fe30c096af94be6e649f3c596)
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L146) `virtual BOOL RECEIVE_SKILLFACT ( const SNATIVEID skill_id, const WORD wlevel, DWORD &dwSELECT, WORD _wCasterCrow, DWORD _dwCasterID )` → [`RECEIVE_SKILLFACT`](../../../symbols/30.md#sym-30d9d7df2a941b682f0ec25eb9ec01985c411ac8)
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L148) `virtual float GETSTATE_DAMAGE () const` → [`GETSTATE_DAMAGE`](../../../symbols/80.md#sym-80bb32bddd7d943c08926ba547b177a8837697c1)
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L150) `virtual DAMAGE_SPEC GetDamageSpec() const` → [`GetDamageSpec`](../../../symbols/40.md#sym-40dad7f79764a43807b8a4ec60f5cd88d05230b2)
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L151) `virtual DEFENSE_SKILL GetDefenseSkill() const` → [`GetDefenseSkill`](../../../symbols/fc.md#sym-fc4f2ab639f166faee5dd0263e8fbf180a4f2268)
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L152) `virtual void DamageReflectionProc ( int nDAMAGE, STARGETID sACTOR )` → [`DamageReflectionProc`](../../../symbols/69.md#sym-697251c5a6f43eddd5efc9e3485782b33254a296)
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L153) `virtual void DefenseSkill( SNATIVEID sNativeID, WORD wLevel, STARGETID sACTOR )` → [`DefenseSkill`](../../../symbols/0e.md#sym-0e1486fba2f2ef3668d116ac9e60bd8518634675)
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L156) `virtual BOOL IsIgnoreDamage () const` → [`IsIgnoreDamage`](../../../symbols/1c.md#sym-1cd91cc10a4d955c0c8b6aa602ead51c864aa8a1)
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L159) `virtual BOOL IsBlockDamageBack () const` → [`IsBlockDamageBack`](../../../symbols/98.md#sym-988b8b808003cf7495e238d6ebbde8c32ec44e95)
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L166) `float GetAge ()` → [`GetAge`](../../../symbols/10.md#sym-10237bd31589a8d9b363df1b37d5fc514e47cc60)
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L187) `virtual HRESULT SNDMSGAROUND ( NET_MSG_GENERIC *pnet )` → [`SNDMSGAROUND`](../../../symbols/5a.md#sym-5a4465c14dbef4ed27671d4f4e40d376e8449393)

### GetMobSchedule — [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L85)

`GLMobSchedule* GetMobSchedule ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L85) **return_statement** `return m_pMobSchedule;`

### IsACTION — [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L88)

`BOOL IsACTION ( EMACTIONTYPE emCur ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L88) **binary_expression** `m_Action == emCur`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L88) **return_statement** `return m_Action == emCur;`

### ISDIE — [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L89)

`BOOL ISDIE () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L89) **binary_expression** `m_Action==GLAT_DIE`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L89) **return_statement** `return m_Action==GLAT_DIE;`

### IsSTATE — [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L90)

`BOOL IsSTATE ( DWORD dwState ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L90) **binary_expression** `m_dwActState&dwState`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L90) **return_statement** `return m_dwActState&dwState;`

### SetSTATE — [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L93)

`void SetSTATE ( DWORD dwState )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L93) **assignment_expression** `m_dwActState \|= dwState`

### ReSetSTATE — [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L94)

`void ReSetSTATE ( DWORD dwState )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L94) **assignment_expression** `m_dwActState &= ~dwState`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L94) **unary_expression** `~dwState`

### GetGlobID — [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L97)

`DWORD GetGlobID ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L97) **return_statement** `return m_dwGlobID;`

### GetCrow — [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L103)

`virtual EMCROW GetCrow () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L103) **return_statement** `return CROW_MATERIAL;`

### GetCtrlID — [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L104)

`virtual DWORD GetCtrlID () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L104) **return_statement** `return m_dwGlobID;`

### GetPartyID — [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L106)

`virtual DWORD GetPartyID () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L106) **return_statement** `return 0;`

### IsAction — [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L108)

`virtual BOOL IsAction ( EMACTIONTYPE emCur ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L108) **call_expression** `IsACTION(emCur)`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L108) **return_statement** `return IsACTION(emCur);`

### GetPosition — [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L112)

`virtual const D3DXVECTOR3& GetPosition () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L112) **return_statement** `return m_vPos;`

### GetBodyRadius — [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L113)

`virtual WORD GetBodyRadius () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L113) **return_statement** `return m_pCrowData->m_sAction.m_wBodyRadius;`

### GETHOLDBLOW — [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L115)

`virtual DWORD GETHOLDBLOW () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L115) **return_statement** `return 0;`

### GETRESIST — [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L116)

`virtual const SRESIST& GETRESIST () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L116) **return_statement** `return m_pCrowData->m_sResist;`

### GetLevel — [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L117)

`virtual WORD GetLevel () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L117) **return_statement** `return m_pCrowData->m_wLevel;`

### GETHP — [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L119)

`virtual DWORD GETHP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L119) **return_statement** `return 0;`

### GetNowHP — [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L120)

`virtual DWORD GetNowHP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L120) **return_statement** `return 0;`

### GetMaxHP — [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L121)

`virtual DWORD GetMaxHP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L121) **return_statement** `return 0;`

### GetNowMP — [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L123)

`virtual WORD GetNowMP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L123) **return_statement** `return 0;`

### GetMaxMP — [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L124)

`virtual WORD GetMaxMP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L124) **return_statement** `return 0;`

### GetNowSP — [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L126)

`virtual WORD GetNowSP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L126) **return_statement** `return 0;`

### GetMaxSP — [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L127)

`virtual WORD GetMaxSP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L127) **return_statement** `return 0;`

### GetDefense — [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L129)

`virtual int GetDefense () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L129) **return_statement** `return 0;`

### GetBonusExp — [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L130)

`virtual DWORD GetBonusExp () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L130) **return_statement** `return 0;`

### GetAvoid — [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L132)

`virtual int GetAvoid () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L132) **return_statement** `return 0;`

### GetBright — [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L133)

`virtual EMBRIGHT GetBright () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L133) **return_statement** `return BRIGHT_LIGHT;`

### IsRunning — [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L134)

`virtual BOOL IsRunning () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L134) **return_statement** `return false;`

### ReceiveDamage — [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L136)

`virtual DWORD ReceiveDamage ( const EMCROW emACrow, const DWORD dwAID, const DWORD dwDamage, const BOOL bShock )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L136) **return_statement** `return 0;`

### ReceivePushPull — [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L140)

`virtual void ReceivePushPull ( const D3DXVECTOR3 &vMovePos, float fSpeed, bool bSkillMove, bool bReverseDir, bool bSkillDash, WORD wActionAnim )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### STATEBLOW — [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L142)

`virtual void STATEBLOW ( const SSTATEBLOW &sStateBlow )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CURE_STATEBLOW — [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L143)

`virtual void CURE_STATEBLOW ( DWORD dwCUREFLAG )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### BUFF_REMOVE — [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L144)

`virtual void BUFF_REMOVE( DWORD dwBuffFlag )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### VAR_BODY_POINT — [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L145)

`virtual void VAR_BODY_POINT ( const EMCROW emACrow, const DWORD dwAID, const BOOL bPartySkill, int nvar_hp, int nvar_mp, int nvar_sp )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### RECEIVE_SKILLFACT — [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L146)

`virtual BOOL RECEIVE_SKILLFACT ( const SNATIVEID skill_id, const WORD wlevel, DWORD &dwSELECT, WORD _wCasterCrow, DWORD _dwCasterID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L146) **return_statement** `return false;`

### GETSTATE_DAMAGE — [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L148)

`virtual float GETSTATE_DAMAGE () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L148) **return_statement** `return 0.0f;`

### GetDamageSpec — [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L150)

`virtual DAMAGE_SPEC GetDamageSpec() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L150) **call_expression** `DAMAGE_SPEC()`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L150) **return_statement** `return DAMAGE_SPEC();`

### GetDefenseSkill — [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L151)

`virtual DEFENSE_SKILL GetDefenseSkill() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L151) **call_expression** `DEFENSE_SKILL()`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L151) **return_statement** `return DEFENSE_SKILL();`

### DamageReflectionProc — [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L152)

`virtual void DamageReflectionProc ( int nDAMAGE, STARGETID sACTOR )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DefenseSkill — [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L153)

`virtual void DefenseSkill( SNATIVEID sNativeID, WORD wLevel, STARGETID sACTOR )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### IsIgnoreDamage — [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L156)

`virtual BOOL IsIgnoreDamage () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L156) **return_statement** `return FALSE;`

### IsBlockDamageBack — [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L159)

`virtual BOOL IsBlockDamageBack () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L159) **return_statement** `return FALSE;`

### GetAge — [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L166)

`float GetAge ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L166) **return_statement** `return m_fAge;`

### SNDMSGAROUND — [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L187)

`virtual HRESULT SNDMSGAROUND ( NET_MSG_GENERIC *pnet )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L187) **call_expression** `SendMsgViewAround ( pnet )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L187) **return_statement** `return SendMsgViewAround ( pnet );`

## Global, member initializer and inline expression evidence
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L4) **binary_expression** `_MSC_VER > 1000`

## Call-name cross-reference candidates
- [`DAMAGE_SPEC`](../../../symbols/55.md#sym-556cf10c22f03b4385c8f7b4d4b57c6134b7b7bb): [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L150)
- [`DEFENSE_SKILL`](../../../symbols/01.md#sym-0142cab6d7735038bef8804a8049f54a35a3690f): [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L151)
- [`IsACTION`](../../../symbols/9c.md#sym-9c748eebb50e1f2ac295410ed3683b8eb9ca4295): [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L108)
- [`SendMsgViewAround`](../../../symbols/0d.md#sym-0d762429c341cbceaae4fef1881bc4c030752012): [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L187)

## Lexical fallback (review macro or parser coverage)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L26) `typedef GLChar* PGLCHAR;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L39) `DxSkinChar* m_pSkinChar;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L61) `GLLandMan* m_pLandMan;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L62) `SGLNODE<GLMaterial*>* m_pGlobNode;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L63) `LANDQUADNODE* m_pQuadNode;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L64) `SGLNODE<GLMaterial*>* m_pCellNode;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L82) `GLMobSchedule* m_pMobSchedule;`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L173) `NET_MSG_GENERIC* ReqNetMsg_Drop ();`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L186) `HRESULT SendMsgViewAround ( NET_MSG_GENERIC* nmg );`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L199) `HRESULT CreateMaterial ( GLMobSchedule *pMobSchedule, GLLandMan* pLandMan, SNATIVEID sCROWID, LPDIRECT3DDEVICEQ pd3dDevice=NULL, LPD3DXVECTOR3 pPos=NULL );`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h#L206) `typedef GLMaterial* PGLMATERIAL;`
