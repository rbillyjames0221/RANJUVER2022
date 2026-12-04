# RanSource/Lib_Client/G-Logic/GLPetClient.h

Source: [RanSource/Lib_Client/G-Logic/GLPetClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h)

- Encoding: `cp949`; lines: 230
- Parsed function definitions: 11; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L2) `GLPet.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPet.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L4) `../../Lib_Engine/NaviMesh/Actor.h` — relative-casefold: [RanSource/Lib_Engine/NaviMesh/actor.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/actor.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L5) `DxSkinChar.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/DxSkinChar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinChar.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L6) `GLCharacter.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCharacter.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.h)

## Types, fields, declarations, enumerators and macros
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L9) **class_specifier** `DxEffSingleGroup`
- [L11–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L11-L17) **enum_specifier** `EM_FIELDITEM_STATE`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L13) **enumerator** `EM_FIELDITEM_STATE_REMOVED = 0`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L14) **enumerator** `EM_FIELDITEM_STATE_INSERTOK = 1`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L15) **enumerator** `EM_FIELDITEM_STATE_INSERTFAIL = 2`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L16) **enumerator** `EM_FIELDITEM_STATE_GENERALFAIL = 3`
- [L20–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L20-L219) **class_specifier** `GLPetClient`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L23) **field_declaration** `LPDIRECT3DDEVICEQ m_pd3dDevice;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L24) **field_declaration** `Actor m_actorMove;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L25) **field_declaration** `DxSkinChar* m_pSkinChar;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L27) **field_declaration** `D3DXVECTOR3 m_vDir;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L28) **field_declaration** `D3DXVECTOR3 m_vDirOrig;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L29) **field_declaration** `D3DXVECTOR3 m_vPos;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L30) **field_declaration** `D3DXMATRIX m_matTrans;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L32) **field_declaration** `GLCharacter* m_pOwner;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L34) **field_declaration** `bool m_bValid;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L37) **field_declaration** `bool m_bSkillProcessing_A;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L38) **field_declaration** `bool m_bSkillProcessing_B;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L40) **field_declaration** `STARGETID m_sSkillTARGET;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L42) **field_declaration** `DWORD m_dwActionFlag;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L45) **field_declaration** `DETECTMAP m_vecDroppedItems_A;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L46) **field_declaration** `DETECTMAP m_vecDroppedItems_B;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L48) **field_declaration** `PETDELAY_MAP m_SKILLDELAY;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L50) **field_declaration** `float m_fIdleTimer;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L51) **field_declaration** `float m_fAttackTimer;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L52) **field_declaration** `WORD m_wAniSub[3];`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L54) **field_declaration** `bool m_bCannotPickUpPileItem;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L55) **field_declaration** `bool m_bCannotPickUpItem;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L58) **field_declaration** `D3DXVECTOR3 m_vMax;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L59) **field_declaration** `D3DXVECTOR3 m_vMin;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L60) **field_declaration** `float m_fHeight;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L62) **field_declaration** `D3DXVECTOR3 m_vMaxOrg;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L63) **field_declaration** `D3DXVECTOR3 m_vMinOrg;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L67) **field_declaration** `SNATIVEID m_sPetCrowID;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L68) **field_declaration** `WORD m_wColorTEMP;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L69) **field_declaration** `WORD m_wStyleTEMP;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L71) **field_declaration** `BOOL m_bEnableSytle;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L72) **field_declaration** `BOOL m_bEnableColor;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L74) **field_declaration** `D3DXVECTOR3 m_vRandPos;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L76) **field_declaration** `HMODULE m_hCheckStrDLL;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L77) **declaration** `BOOL (_stdcall *m_pCheckString)(CString);`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L80) **declaration** `GLPetClient(void);`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L81) **declaration** `~GLPetClient(void);`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L86) **field_declaration** `DxEffSingleGroup* SK_EFF_SELFZONE ( const SANIMSTRIKE &sStrikeEff, const SKILL::EMEFFECTPOS emPOS, const char* const szZONE_EFF, STARGETID *pTarget );`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L91) **field_declaration** `void GetSkinAABB( D3DXVECTOR3& vMin, D3DXVECTOR3& vMax );`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L92) **field_declaration** `float GetSkinScale();`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L93) **field_declaration** `float GetSkinHeight();`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L100) **field_declaration** `void SetMoveState ( BOOL bRun );`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L104) **field_declaration** `D3DXVECTOR3 GetRandomOwnerTarget ();`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L106) **field_declaration** `EM_FIELDITEM_STATE IsInsertableInven ( STARGETID sTar );`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L108) **field_declaration** `bool CheckSkill ( SNATIVEID sSkillID );`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L109) **field_declaration** `void AccountSkill ( SNATIVEID sSkillID );`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L110) **field_declaration** `void UpdateSkillDelay ( float fElapsedTime );`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L111) **field_declaration** `float GetSkillDelayPercent ( SNATIVEID sSkillID );`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L113) **field_declaration** `HRESULT Create ( const PGLPET pPetData, D3DXVECTOR3 vPos, D3DXVECTOR3 vDir, NavigationMesh* pNavi, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L114) **field_declaration** `HRESULT SkinLoad ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L115) **field_declaration** `HRESULT UpdateAnimation ( float fTime, float fElapsedTime );`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L116) **field_declaration** `HRESULT UpdatePetState ( float fTime, float fElapsedTime );`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L117) **field_declaration** `HRESULT UpdateSuit ( BOOL bChangeStyle );`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L120) **field_declaration** `HRESULT FrameMove( float fTime, float fElapsedTime );`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L121) **field_declaration** `HRESULT Render( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L122) **field_declaration** `HRESULT RenderShadow( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L123) **field_declaration** `HRESULT RenderReflect( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L125) **field_declaration** `HRESULT InitDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L126) **field_declaration** `HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L127) **field_declaration** `HRESULT InvalidateDeviceObjects ();`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L128) **field_declaration** `HRESULT DeleteDeviceObjects ();`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L130) **field_declaration** `void MsgProcess ( NET_MSG_GENERIC* nmg );`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L133) **field_declaration** `void MakeAniSubKey ( float fTime );`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L136) **field_declaration** `void ReqGoto ( D3DXVECTOR3 vTarPos, bool bToPickUp );`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L137) **field_declaration** `void ReqStop ( bool bStopAttack = false );`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L138) **field_declaration** `void ReqUpdateVelocity ();`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L139) **field_declaration** `void ReqUpdateState ();`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L140) **field_declaration** `void ReqUpdateSkillState ();`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L141) **field_declaration** `void ReqGiveFood ( WORD wPosX, WORD wPosY );`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L142) **field_declaration** `void ReqInputName ( WORD wPosX, WORD wPosY );`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L143) **field_declaration** `void ReqRename ( const char* szCharName );`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L144) **field_declaration** `void ReqInputColor ( WORD wPosX, WORD wPosY );`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L145) **field_declaration** `void ReqChangeColor ( WORD wColor );`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L146) **field_declaration** `void ReqInputStyle ( WORD wPosX, WORD wPosY );`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L147) **field_declaration** `void ReqChangeStyle ( WORD wStyle );`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L150) **field_declaration** `void ReqEnableDualSkill ( WORD wPosX, WORD wPosY );`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L153) **field_declaration** `void ReqChangeActiveSkill_A ( SNATIVEID sSkillID, BOOL bFromUI = FALSE );`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L154) **field_declaration** `void ReqChangeActiveSkill_B ( SNATIVEID sSkillID, BOOL bFromUI = FALSE );`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L156) **field_declaration** `void ReqChangeAccessory ( EMSUIT emSUIT );`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L157) **field_declaration** `void ReqLearnSkill ( WORD wPosX, WORD wPosY );`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L158) **field_declaration** `void ReqLearnSkill ( DWORD dwChannel, WORD wPosX, WORD wPosY );`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L159) **field_declaration** `void ReqRemoveSlotItem ( EMSUIT emType );`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L162) **field_declaration** `void MsgGetRightOfItem_A ( NET_MSG_GENERIC* nmg );`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L163) **field_declaration** `void MsgGetRightOfItem_B ( NET_MSG_GENERIC* nmg );`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L165) **field_declaration** `void MsgUpdateFull ( NET_MSG_GENERIC* nmg );`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L166) **field_declaration** `void MsgRename ( NET_MSG_GENERIC* nmg );`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L167) **field_declaration** `void MsgChangeColor ( NET_MSG_GENERIC* nmg );`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L168) **field_declaration** `void MsgChangeStyle ( NET_MSG_GENERIC* nmg );`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L169) **field_declaration** `void MsgSlotExHold ( NET_MSG_GENERIC* nmg );`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L170) **field_declaration** `void MsgHoldToSlot ( NET_MSG_GENERIC* nmg );`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L171) **field_declaration** `void MsgSlotToHold ( NET_MSG_GENERIC* nmg );`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L174) **field_declaration** `void MsgSkillChange_A ( NET_MSG_GENERIC* nmg );`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L175) **field_declaration** `void MsgSkillChange_B ( NET_MSG_GENERIC* nmg );`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L177) **field_declaration** `void MsgLearnSkill ( NET_MSG_GENERIC* nmg );`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L178) **field_declaration** `void MsgRemoveSlotItem ( NET_MSG_GENERIC* nmg );`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L179) **field_declaration** `void MsgAttack ( NET_MSG_GENERIC* nmg );`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L180) **field_declaration** `void MsgSad ( NET_MSG_GENERIC* nmg );`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L181) **field_declaration** `void MsgAccessoryDelete ( NET_MSG_GENERIC* nmg );`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L184) **field_declaration** `void MsgRemoveSkillFact_A ( NET_MSG_GENERIC* nmg );`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L185) **field_declaration** `void MsgRemoveSkillFact_B ( NET_MSG_GENERIC* nmg );`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L190) **field_declaration** `void ProceedSkill_A ();`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L191) **field_declaration** `void StartSkillProc_A ();`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L192) **field_declaration** `void GetItembySkill_A ( SNATIVEID sSkillID );`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L193) **field_declaration** `void GetAllItems_A ();`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L194) **field_declaration** `void GetRareItems_A ();`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L195) **field_declaration** `void GetPotions_A ();`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L196) **field_declaration** `void GetMoney_A ();`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L197) **field_declaration** `void GetStone_A ();`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L201) **field_declaration** `void ProceedSkill_B ();`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L202) **field_declaration** `void StartSkillProc_B ();`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L203) **field_declaration** `void GetItembySkill_B ( SNATIVEID sSkillID );`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L204) **field_declaration** `void GetAllItems_B ();`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L205) **field_declaration** `void GetRareItems_B ();`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L206) **field_declaration** `void GetPotions_B ();`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L207) **field_declaration** `void GetMoney_B ();`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L208) **field_declaration** `void GetStone_B ();`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L211) **field_declaration** `void StyleInitData();`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L212) **field_declaration** `void StyleChange( WORD wStyle );`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L214) **field_declaration** `void ColorInitData();`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L215) **field_declaration** `void ColorChange( WORD wColor );`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L217) **field_declaration** `void StyleUpdate();`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L218) **field_declaration** `void ColorUpdate();`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L221) **type_definition** `typedef GLPetClient* PGLPETCLIENT;`

## Function list
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L83) `DxSkinChar* GetSkinChar ()` → [`GetSkinChar`](../../../symbols/a7.md#sym-a71f4c0c9da0391206efbeba44788cbb240b92f8)
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L88) `BOOL IsVALID ()` → [`IsVALID`](../../../symbols/f5.md#sym-f51a9c000988874e891ac314e53828fb53865df7)
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L89) `D3DXVECTOR3 GetPosition ()` → [`GetPosition`](../../../symbols/2e.md#sym-2e5b7ed23375f6dd2f716f60dcb89e1ef6ef9214)
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L95) `BOOL IsSTATE ( DWORD dwStateFlag )` → [`IsSTATE`](../../../symbols/1e.md#sym-1e2248d0617cd90a0b6d036ec6f55d373028787a)
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L96) `void SetSTATE ( DWORD dwStateFlag )` → [`SetSTATE`](../../../symbols/54.md#sym-5472ba9b41bd6c7727fd0996d2605797a06c6868)
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L97) `void ReSetSTATE ( DWORD dwStateFlag )` → [`ReSetSTATE`](../../../symbols/1f.md#sym-1f4f1f4e00ca13a1f1f86f31405ec3a3bac0117a)
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L98) `void ReSetAllSTATE ()` → [`ReSetAllSTATE`](../../../symbols/86.md#sym-86d78165b0546c99a273fc0d4c28cb24fd64aa73)
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L102) `bool IsUsePetSkinPack()` → [`IsUsePetSkinPack`](../../../symbols/ef.md#sym-efe3790a3d82fd943cdfe18620b3cec09c6682e5)
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L213) `void StyleEnd()` → [`StyleEnd`](../../../symbols/58.md#sym-58a4b94d3037980136b41656991530f42312c058)
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L216) `void ColorEnd()` → [`ColorEnd`](../../../symbols/95.md#sym-959a6e5cd4000cb189803026e53245a2c1a1b650)
- [L223–230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L223-L230) `inline D3DXVECTOR3 GLPetClient::GetRandomOwnerTarget ()` → [`GetRandomOwnerTarget`](../../../symbols/a9.md#sym-a926abb8745d35178060358dc1cc7d15abe0024c)

### GetSkinChar — [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L83)

`DxSkinChar* GetSkinChar ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L83) **return_statement** `return m_pSkinChar;`

### IsVALID — [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L88)

`BOOL IsVALID ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L88) **return_statement** `return m_bValid;`

### GetPosition — [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L89)

`D3DXVECTOR3 GetPosition ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L89) **return_statement** `return m_vPos;`

### IsSTATE — [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L95)

`BOOL IsSTATE ( DWORD dwStateFlag )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L95) **binary_expression** `m_dwActionFlag&dwStateFlag`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L95) **return_statement** `return m_dwActionFlag&dwStateFlag;`

### SetSTATE — [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L96)

`void SetSTATE ( DWORD dwStateFlag )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L96) **assignment_expression** `m_dwActionFlag \|= dwStateFlag`

### ReSetSTATE — [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L97)

`void ReSetSTATE ( DWORD dwStateFlag )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L97) **assignment_expression** `m_dwActionFlag &= ~dwStateFlag`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L97) **unary_expression** `~dwStateFlag`

### ReSetAllSTATE — [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L98)

`void ReSetAllSTATE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L98) **assignment_expression** `m_dwActionFlag = 0`

### IsUsePetSkinPack — [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L102)

`bool IsUsePetSkinPack()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L102) **return_statement** `return m_sPetSkinPackState.bUsePetSkinPack;`

### StyleEnd — [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L213)

`void StyleEnd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L213) **assignment_expression** `m_bEnableSytle = FALSE`

### ColorEnd — [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L216)

`void ColorEnd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L216) **assignment_expression** `m_bEnableColor = FALSE`

### GLPetClient::GetRandomOwnerTarget — [L223–230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L223-L230)

`inline D3DXVECTOR3 GLPetClient::GetRandomOwnerTarget ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L225) **call_expression** `GLPETDEFINE::GetRandomPostision ()`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L225) **init_declarator** `vRandPos = GLPETDEFINE::GetRandomPostision ()`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L226) **assignment_expression** `m_vRandPos = vRandPos`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L227) **call_expression** `m_pOwner->GetTargetID ()`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L227) **init_declarator** `sTargetID = m_pOwner->GetTargetID ()`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L228) **assignment_expression** `sTargetID.vPos += vRandPos`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L229) **return_statement** `return sTargetID.vPos;`

## Call-name cross-reference candidates
- [`GetRandomPostision`](../../../symbols/ba.md#sym-ba05a3c6121c28064f5cb395b34431a287719402): [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L225)
- [`GetTargetID`](../../../symbols/d3.md#sym-d3acb6b78acad5aa542b8631cc751f32874f2bc0): [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L227)

## Lexical fallback (review macro or parser coverage)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L13) `EM_FIELDITEM_STATE_REMOVED = 0,`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L14) `EM_FIELDITEM_STATE_INSERTOK = 1,`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L15) `EM_FIELDITEM_STATE_INSERTFAIL = 2,`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L16) `EM_FIELDITEM_STATE_GENERALFAIL = 3,`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L25) `DxSkinChar* m_pSkinChar;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L32) `GLCharacter* m_pOwner;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L77) `BOOL (_stdcall *m_pCheckString)(CString);`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L86) `DxEffSingleGroup* SK_EFF_SELFZONE ( const SANIMSTRIKE &sStrikeEff, const SKILL::EMEFFECTPOS emPOS, const char* const szZONE_EFF, STARGETID *pTarget );`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L113) `HRESULT Create ( const PGLPET pPetData, D3DXVECTOR3 vPos, D3DXVECTOR3 vDir, NavigationMesh* pNavi, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L130) `void MsgProcess ( NET_MSG_GENERIC* nmg );`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L137) `void ReqStop ( bool bStopAttack = false );`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L143) `void ReqRename ( const char* szCharName );`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L153) `void ReqChangeActiveSkill_A ( SNATIVEID sSkillID, BOOL bFromUI = FALSE );`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L154) `void ReqChangeActiveSkill_B ( SNATIVEID sSkillID, BOOL bFromUI = FALSE );`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L162) `void MsgGetRightOfItem_A ( NET_MSG_GENERIC* nmg );`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L163) `void MsgGetRightOfItem_B ( NET_MSG_GENERIC* nmg );`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L165) `void MsgUpdateFull ( NET_MSG_GENERIC* nmg );`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L166) `void MsgRename ( NET_MSG_GENERIC* nmg );`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L167) `void MsgChangeColor ( NET_MSG_GENERIC* nmg );`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L168) `void MsgChangeStyle ( NET_MSG_GENERIC* nmg );`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L169) `void MsgSlotExHold ( NET_MSG_GENERIC* nmg );`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L170) `void MsgHoldToSlot ( NET_MSG_GENERIC* nmg );`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L171) `void MsgSlotToHold ( NET_MSG_GENERIC* nmg );`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L174) `void MsgSkillChange_A ( NET_MSG_GENERIC* nmg );`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L175) `void MsgSkillChange_B ( NET_MSG_GENERIC* nmg );`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L177) `void MsgLearnSkill ( NET_MSG_GENERIC* nmg );`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L178) `void MsgRemoveSlotItem ( NET_MSG_GENERIC* nmg );`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L179) `void MsgAttack ( NET_MSG_GENERIC* nmg );`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L180) `void MsgSad ( NET_MSG_GENERIC* nmg );`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L181) `void MsgAccessoryDelete ( NET_MSG_GENERIC* nmg );`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L184) `void MsgRemoveSkillFact_A ( NET_MSG_GENERIC* nmg );`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L185) `void MsgRemoveSkillFact_B ( NET_MSG_GENERIC* nmg );`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h#L221) `typedef GLPetClient* PGLPETCLIENT;`
