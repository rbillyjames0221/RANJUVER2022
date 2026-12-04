# RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h

Source: [RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h)

- Encoding: `utf-8-sig`; lines: 50
- Parsed function definitions: 0; syntax errors: 0
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L2) `../EngineUiLib/GUInterface/UIGroup.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/UIGroup.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIGroup.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L4) `DxSkinChar.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/DxSkinChar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinChar.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L5) `GLVehicle.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLVEHICLE.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h)

## Types, fields, declarations, enumerators and macros
- [L7–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L7-L50) **class_specifier** `CCharacterWindowVehicleRender`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L16) **declaration** `CCharacterWindowVehicleRender ();`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L17) **declaration** `virtual ~CCharacterWindowVehicleRender ();`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L20) **field_declaration** `void CreateSubControl ();`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L23) **field_declaration** `virtual void Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl );`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L24) **field_declaration** `virtual HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L25) **field_declaration** `virtual HRESULT DeleteDeviceObjects ();`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L26) **field_declaration** `virtual HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L27) **field_declaration** `virtual HRESULT FrameMove( LPDIRECT3DDEVICEQ pd3dDevice, float fTime, float fElapsedTime );`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L30) **field_declaration** `DxSkinChar* m_pSkinChar;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L31) **field_declaration** `D3DXMATRIX m_matTrans;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L32) **field_declaration** `WORD m_wLastFace;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L33) **field_declaration** `WORD m_wLastHair;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L34) **field_declaration** `SVEHICLEITEMINFO sVehicleInfo;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L35) **field_declaration** `bool bRenderVehicle;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L36) **field_declaration** `SNATIVEID sVehicleID;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L37) **field_declaration** `D3DXVECTOR3 m_vTrans;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L38) **field_declaration** `D3DXVECTOR3 m_vRot;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L39) **field_declaration** `float m_fDelay;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L40) **field_declaration** `float m_fScale;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L41) **field_declaration** `float m_fFarZ;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L44) **field_declaration** `void CreateModel( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L45) **field_declaration** `void RenderModel( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L46) **field_declaration** `void UpdateSuit( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L47) **field_declaration** `void ClearRender();`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L48) **field_declaration** `void RenderVehicle( SNATIVEID sID, SVEHICLEITEMINFO sInfo );`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L49) **field_declaration** `void UpdateAnimation();`

## Lexical fallback (review macro or parser coverage)
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowVehicleRender.h#L30) `DxSkinChar* m_pSkinChar;`
