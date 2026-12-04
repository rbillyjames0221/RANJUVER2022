# RanSource/Lib_Client/G-Logic/GLAnyPet.h

Source: [RanSource/Lib_Client/G-Logic/GLAnyPet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h)

- Encoding: `cp949`; lines: 123
- Parsed function definitions: 6; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L7) `GLPet.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPet.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L9) `../Lib_Engine/NaviMesh/Actor.h` — basename-candidate: [RanSource/Lib_Engine/NaviMesh/actor.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/actor.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L11) `../Lib_Engine/G-Logic/GLList.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLList.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L12) `../Lib_Engine/G-Logic/GLQuadTree.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLQuadTree.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L13) `DxSkinChar.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/DxSkinChar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinChar.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L15) `GLSkill.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkill.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L2-L3) **preproc_def** `#define GLANYPET_H_`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L18) **class_specifier** `DxEffSingleGroup`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L21) **class_specifier** `GLLandManClient`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L22) **class_specifier** `GLClientNode`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L23) **type_definition** `typedef SQUADNODE<GLClientNode> CLIENTQUADNODE;`
- [L26–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L26-L117) **class_specifier** `GLAnyPet`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L29) **field_declaration** `LPDIRECT3DDEVICEQ m_pd3dDevice;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L30) **field_declaration** `Actor m_actorMove;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L31) **field_declaration** `DxSkinChar* m_pSkinChar;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L33) **field_declaration** `D3DXVECTOR3 m_vDir;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L34) **field_declaration** `D3DXVECTOR3 m_vDirOrig;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L35) **field_declaration** `D3DXVECTOR3 m_vPos;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L36) **field_declaration** `D3DXMATRIX m_matTrans;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L38) **field_declaration** `D3DXVECTOR3 m_vTarPos;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L41) **field_declaration** `SGLNODE<GLAnyPet*>* m_pGlobNode;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L42) **field_declaration** `CLIENTQUADNODE* m_pQuadNode;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L43) **field_declaration** `SGLNODE<GLAnyPet*>* m_pCellNode;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L45) **field_declaration** `DWORD m_dwActionFlag;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L46) **field_declaration** `WORD m_wAniSub;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L49) **field_declaration** `D3DXVECTOR3 m_vMax;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L50) **field_declaration** `D3DXVECTOR3 m_vMin;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L51) **field_declaration** `float m_fHeight;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L53) **field_declaration** `D3DXVECTOR3 m_vMaxOrg;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L54) **field_declaration** `D3DXVECTOR3 m_vMinOrg;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L57) **declaration** `GLAnyPet(void);`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L58) **declaration** `~GLAnyPet(void);`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L60) **field_declaration** `void ASSIGN ( PSDROPPET pDropPet );`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L64) **field_declaration** `HRESULT Create ( PSDROPPET pDropPet, NavigationMesh* pNavi, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L65) **field_declaration** `HRESULT SkinLoad ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L66) **field_declaration** `HRESULT UpateAnimation ( float fTime, float fElapsedTime );`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L67) **field_declaration** `HRESULT UpdatePetState ( float fTime, float fElapsedTime );`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L68) **field_declaration** `HRESULT UpdateSuit ();`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L72) **field_declaration** `void GetSkinAABB( D3DXVECTOR3& vMin, D3DXVECTOR3& vMax );`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L73) **field_declaration** `float GetSkinScale();`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L74) **field_declaration** `float GetSkinHeight();`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L82) **field_declaration** `void MsgGoto ( NET_MSG_GENERIC* nmg );`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L83) **field_declaration** `void MsgStop ( NET_MSG_GENERIC* nmg );`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L86) **field_declaration** `void MsgSkillChange_A ( NET_MSG_GENERIC* nmg );`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L87) **field_declaration** `void MsgSkillChange_B ( NET_MSG_GENERIC* nmg );`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L89) **field_declaration** `void MsgUpdateMoveState ( NET_MSG_GENERIC* nmg );`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L90) **field_declaration** `void MsgRename ( NET_MSG_GENERIC* nmg );`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L91) **field_declaration** `void MsgChangeColor ( NET_MSG_GENERIC* nmg );`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L92) **field_declaration** `void MsgChangeStyle ( NET_MSG_GENERIC* nmg );`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L93) **field_declaration** `void MsgChangeAccessory ( NET_MSG_GENERIC* nmg );`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L94) **field_declaration** `void MsgLearnSkill ( NET_MSG_GENERIC* nmg );`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L95) **field_declaration** `void MsgRemoveSlotItem ( NET_MSG_GENERIC* nmg );`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L96) **field_declaration** `void MsgAttack ( NET_MSG_GENERIC* nmg );`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L97) **field_declaration** `void MsgSad ( NET_MSG_GENERIC* nmg );`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L98) **field_declaration** `void MsgFunny ( NET_MSG_GENERIC* nmg );`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L99) **field_declaration** `void MsgAccessoryDelete ( NET_MSG_GENERIC* nmg );`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L100) **field_declaration** `void MsgPetSkinPack ( NET_MSG_GENERIC* nmg );`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L103) **field_declaration** `HRESULT FrameMove( float fTime, float fElapsedTime );`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L104) **field_declaration** `HRESULT Render( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L105) **field_declaration** `HRESULT RenderShadow( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME &cv );`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L106) **field_declaration** `HRESULT RenderReflect( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L108) **field_declaration** `HRESULT InitDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L109) **field_declaration** `HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L110) **field_declaration** `HRESULT InvalidateDeviceObjects ();`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L111) **field_declaration** `HRESULT DeleteDeviceObjects ();`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L114) **field_declaration** `DxEffSingleGroup* SK_EFF_SELFZONE ( const SANIMSTRIKE &sStrikeEff, const SKILL::EMEFFECTPOS emPOS, const char* const szZONE_EFF, STARGETID *pTarget );`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L116) **field_declaration** `void MsgProcess ( NET_MSG_GENERIC* nmg );`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L119) **type_definition** `typedef GLAnyPet* PGLANYPET;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L120) **type_definition** `typedef CGLLIST<PGLANYPET> GLANYPETLIST;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L121) **type_definition** `typedef SGLNODE<PGLANYPET> GLANYPETNODE;`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L1) `#ifndef GLANYPET_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L2) `#define GLANYPET_H_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L4) `#if _MSC_VER > 1000`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L6) `#endif`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L20) `#ifndef GLLandManClient`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L24) `#endif`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L123) `#endif`

## Function list
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L62) `DxSkinChar* GetSkinChar ()` → [`GetSkinChar`](../../../symbols/a7.md#sym-a71f4c0c9da0391206efbeba44788cbb240b92f8)
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L70) `D3DXVECTOR3 GetPosition ()` → [`GetPosition`](../../../symbols/2e.md#sym-2e5b7ed23375f6dd2f716f60dcb89e1ef6ef9214)
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L76) `BOOL IsSTATE ( DWORD dwStateFlag )` → [`IsSTATE`](../../../symbols/1e.md#sym-1e2248d0617cd90a0b6d036ec6f55d373028787a)
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L77) `void SetSTATE ( DWORD dwStateFlag )` → [`SetSTATE`](../../../symbols/54.md#sym-5472ba9b41bd6c7727fd0996d2605797a06c6868)
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L78) `void ReSetSTATE ( DWORD dwStateFlag )` → [`ReSetSTATE`](../../../symbols/1f.md#sym-1f4f1f4e00ca13a1f1f86f31405ec3a3bac0117a)
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L80) `bool IsUsePetSkinPack()` → [`IsUsePetSkinPack`](../../../symbols/ef.md#sym-efe3790a3d82fd943cdfe18620b3cec09c6682e5)

### GetSkinChar — [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L62)

`DxSkinChar* GetSkinChar ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L62) **return_statement** `return m_pSkinChar;`

### GetPosition — [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L70)

`D3DXVECTOR3 GetPosition ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L70) **return_statement** `return m_vPos;`

### IsSTATE — [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L76)

`BOOL IsSTATE ( DWORD dwStateFlag )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L76) **binary_expression** `m_dwActionFlag&dwStateFlag`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L76) **return_statement** `return m_dwActionFlag&dwStateFlag;`

### SetSTATE — [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L77)

`void SetSTATE ( DWORD dwStateFlag )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L77) **assignment_expression** `m_dwActionFlag \|= dwStateFlag`

### ReSetSTATE — [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L78)

`void ReSetSTATE ( DWORD dwStateFlag )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L78) **assignment_expression** `m_dwActionFlag &= ~dwStateFlag`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L78) **unary_expression** `~dwStateFlag`

### IsUsePetSkinPack — [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L80)

`bool IsUsePetSkinPack()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L80) **return_statement** `return m_sPetSkinPackState.bUsePetSkinPack;`

## Global, member initializer and inline expression evidence
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L4) **binary_expression** `_MSC_VER > 1000`

## Lexical fallback (review macro or parser coverage)
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L31) `DxSkinChar* m_pSkinChar;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L41) `SGLNODE<GLAnyPet*>* m_pGlobNode;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L42) `CLIENTQUADNODE* m_pQuadNode;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L43) `SGLNODE<GLAnyPet*>* m_pCellNode;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L64) `HRESULT Create ( PSDROPPET pDropPet, NavigationMesh* pNavi, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L82) `void MsgGoto ( NET_MSG_GENERIC* nmg );`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L83) `void MsgStop ( NET_MSG_GENERIC* nmg );`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L86) `void MsgSkillChange_A ( NET_MSG_GENERIC* nmg );`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L87) `void MsgSkillChange_B ( NET_MSG_GENERIC* nmg );`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L89) `void MsgUpdateMoveState ( NET_MSG_GENERIC* nmg );`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L90) `void MsgRename ( NET_MSG_GENERIC* nmg );`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L91) `void MsgChangeColor ( NET_MSG_GENERIC* nmg );`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L92) `void MsgChangeStyle ( NET_MSG_GENERIC* nmg );`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L93) `void MsgChangeAccessory ( NET_MSG_GENERIC* nmg );`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L94) `void MsgLearnSkill ( NET_MSG_GENERIC* nmg );`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L95) `void MsgRemoveSlotItem ( NET_MSG_GENERIC* nmg );`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L96) `void MsgAttack ( NET_MSG_GENERIC* nmg );`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L97) `void MsgSad ( NET_MSG_GENERIC* nmg );`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L98) `void MsgFunny ( NET_MSG_GENERIC* nmg );`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L99) `void MsgAccessoryDelete ( NET_MSG_GENERIC* nmg );`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L100) `void MsgPetSkinPack ( NET_MSG_GENERIC* nmg );`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L114) `DxEffSingleGroup* SK_EFF_SELFZONE ( const SANIMSTRIKE &sStrikeEff, const SKILL::EMEFFECTPOS emPOS, const char* const szZONE_EFF, STARGETID *pTarget );`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L116) `void MsgProcess ( NET_MSG_GENERIC* nmg );`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h#L119) `typedef GLAnyPet* PGLANYPET;`
