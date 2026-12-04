# RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h

Source: [RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h)

- Encoding: `cp949`; lines: 175
- Parsed function definitions: 9; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L2) `DxEffAni.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/EffAni/DxEffAni.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAni.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L4) `DxMethods.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxMethods.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L5) `list` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L8) **class_specifier** `DxSkinChar`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L10) **class_specifier** `DxAttBone`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L11) **class_specifier** `DxAttBoneRender`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L14) **class_specifier** `DxVehicle`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L16) **struct_specifier** `EFF_PROPGROUP`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L17) **class_specifier** `DxEffSingleGroup`
- [L19–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L19-L39) **struct_specifier** `EFFANI_PROPERTY_GHOSTING`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L21) **field_declaration** `DWORD m_dwFlags;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L22) **field_declaration** `DWORD m_dwFrame_1;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L23) **field_declaration** `DWORD m_dwFrame_2;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L24) **field_declaration** `DWORD m_dwGhostingNum;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L25) **field_declaration** `DWORD m_dwAlphaMax;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L26) **field_declaration** `DWORD m_dwUnit;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L27) **field_declaration** `D3DCOLOR m_dwColor;`
- [L41–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L41-L102) **class_specifier** `DxEffAniData_Ghosting`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L44) **field_declaration** `static DWORD VERSION;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L45) **field_declaration** `static DWORD TYPEID;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L46) **field_declaration** `static char NAME[64];`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L58) **field_declaration** `EFFANI_PROPERTY_GHOSTING m_Property;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L63) **field_declaration** `DWORD m_dwFlags;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L64) **field_declaration** `DWORD m_dwFrame_1;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L65) **field_declaration** `DWORD m_dwFrame_2;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L66) **field_declaration** `DWORD m_dwGhostingNum;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L67) **field_declaration** `DWORD m_dwAlphaMax;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L68) **field_declaration** `DWORD m_dwUnit;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L69) **field_declaration** `D3DCOLOR m_dwColor;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L74) **field_declaration** `BOOL m_bCreated;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L78) **field_declaration** `BOOL CheckEff ( DWORD dwCurKeyTime, DWORD dwPrevFrame );`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L92) **field_declaration** `virtual DxEffAni* NEWOBJ( SAnimContainer* pAnimContainer );`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L93) **field_declaration** `virtual HRESULT LoadFile ( basestream &SFile, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L94) **field_declaration** `virtual HRESULT SaveFile ( CSerialFile &SFile );`
- [L104–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L104-L174) **class_specifier** `DxEffAniGhosting`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L107) **field_declaration** `DWORD m_dwFlags;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L108) **field_declaration** `DWORD m_dwFrame_1;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L109) **field_declaration** `DWORD m_dwFrame_2;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L110) **field_declaration** `DWORD m_dwGhostingNum;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L111) **field_declaration** `DWORD m_dwAlphaMax;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L112) **field_declaration** `DWORD m_dwUnit;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L113) **field_declaration** `D3DCOLOR m_dwColor;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L116) **field_declaration** `LPDIRECT3DDEVICEQ m_pd3dDevice;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L118) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pSavedBaseSB;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L119) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pEffectBaseSB;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L122) **field_declaration** `int m_nPrevKeyTime;`
- [L124–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L124-L138) **struct_specifier** `GHOSTING_INFORMATION`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L126) **field_declaration** `BOOL m_Use;`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L127) **field_declaration** `DWORD m_UseNum;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L128) **field_declaration** `DWORD m_dwKeyTime;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L129) **field_declaration** `D3DXMATRIX m_matCurAni;`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L140) **type_definition** `typedef std::list<GHOSTING_INFORMATION> GHOSTINGLIST;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L141) **type_definition** `typedef GHOSTINGLIST::iterator GHOSTINGLIST_ITER;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L143) **field_declaration** `GHOSTINGLIST m_listGhosting;`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L146) **field_declaration** `static HRESULT CreateDevice ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L147) **field_declaration** `static HRESULT ReleaseDevice ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L150) **field_declaration** `virtual HRESULT OneTimeSceneInit ();`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L151) **field_declaration** `virtual HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L152) **field_declaration** `virtual HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L153) **field_declaration** `virtual HRESULT InvalidateDeviceObjects ();`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L154) **field_declaration** `virtual HRESULT DeleteDeviceObjects ();`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L155) **field_declaration** `virtual HRESULT FinalCleanup ();`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L158) **field_declaration** `virtual HRESULT FrameMove ( float fTime, float fElapsedTime );`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L159) **field_declaration** `virtual HRESULT Render ( const LPDIRECT3DDEVICEQ pd3dDevice, DxSkinChar* pSkinChar, const D3DXMATRIX& matCurPos );`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L162) **field_declaration** `virtual HRESULT Render ( const LPDIRECT3DDEVICEQ pd3dDevice, DxAttBone* pAttBone, const D3DXMATRIX& matCurPos );`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L163) **field_declaration** `virtual HRESULT Render ( const LPDIRECT3DDEVICEQ pd3dDevice, DxAttBoneRender* pAttBone, const D3DXMATRIX& matCurPos );`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L166) **field_declaration** `virtual HRESULT Render ( const LPDIRECT3DDEVICEQ pd3dDevice, DxVehicle* pVehicle, const D3DXMATRIX& matCurPos );`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L172) **declaration** `DxEffAniGhosting(void);`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L173) **declaration** `~DxEffAniGhosting(void);`

## Function list
- [L29–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L29-L38) `EFFANI_PROPERTY_GHOSTING () : m_dwFlags(0L), m_dwFrame_1(0), m_dwFrame_2(0), m_dwGhostingNum(3), m_dwAlphaMax(130), m_dwUnit(3), m_dwColor(0x00ffffff)` → [`EFFANI_PROPERTY_GHOSTING`](../../../../symbols/34.md#sym-341414e310ac20e0b8b3b1833e1a6ceab9a6b7e3)
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L49) `virtual DWORD GetTypeID ()` → [`GetTypeID`](../../../../symbols/a7.md#sym-a7268ec1393e685a1acca00d489708a0893f0dff)
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L50) `virtual DWORD GetFlag ()` → [`GetFlag`](../../../../symbols/f5.md#sym-f576cd270458ab637742f67325fc1ed7b9255fb2)
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L51) `virtual const char* GetName ()` → [`GetName`](../../../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6)
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L75) `void SetCreated ( BOOL bCreated )` → [`SetCreated`](../../../../symbols/7c.md#sym-7c49aad2fe839838bd65b8f6bee5f493482b38cb)
- [L81–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L81-L84) `virtual void SetProperty ( EFFANI_PROPERTY *pProperty )` → [`SetProperty`](../../../../symbols/15.md#sym-1562b5edf30b192df21434b9764df793e881dfc4)
- [L86–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L86-L89) `virtual EFFANI_PROPERTY* GetProperty ()` → [`GetProperty`](../../../../symbols/14.md#sym-14dd1482b9f8026aa754e24158dafdd7a11c7c86)
- [L97–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L97-L101) `DxEffAniData_Ghosting () : DxEffAniData(), m_bCreated(FALSE)` → [`DxEffAniData_Ghosting`](../../../../symbols/25.md#sym-25ee3f2d0b7b034c26f54128e6cc9354f6d18929)
- [L131–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L131-L137) `GHOSTING_INFORMATION() : m_Use(FALSE), m_UseNum(0), m_dwKeyTime(0)` → [`GHOSTING_INFORMATION`](../../../../symbols/b7.md#sym-b7e0be5e78e6c9220ccb373110045134d0aff340)

### EFFANI_PROPERTY_GHOSTING — [L29–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L29-L38)

`EFFANI_PROPERTY_GHOSTING () : m_dwFlags(0L), m_dwFrame_1(0), m_dwFrame_2(0), m_dwGhostingNum(3), m_dwAlphaMax(130), m_dwUnit(3), m_dwColor(0x00ffffff)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GetTypeID — [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L49)

`virtual DWORD GetTypeID ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L49) **return_statement** `return TYPEID;`

### GetFlag — [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L50)

`virtual DWORD GetFlag ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L50) **return_statement** `return NULL;`

### GetName — [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L51)

`virtual const char* GetName ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L51) **return_statement** `return NAME;`

### SetCreated — [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L75)

`void SetCreated ( BOOL bCreated )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L75) **assignment_expression** `m_bCreated = bCreated`

### SetProperty — [L81–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L81-L84)

`virtual void SetProperty ( EFFANI_PROPERTY *pProperty )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L83) **assignment_expression** `m_Property = *((EFFANI_PROPERTY_GHOSTING*)pProperty)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L83) **cast_expression** `(EFFANI_PROPERTY_GHOSTING*)pProperty`

### GetProperty — [L86–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L86-L89)

`virtual EFFANI_PROPERTY* GetProperty ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L88) **return_statement** `return &m_Property;`

### DxEffAniData_Ghosting — [L97–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L97-L101)

`DxEffAniData_Ghosting () : DxEffAniData(), m_bCreated(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GHOSTING_INFORMATION — [L131–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L131-L137)

`GHOSTING_INFORMATION() : m_Use(FALSE), m_UseNum(0), m_dwKeyTime(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L136) **call_expression** `D3DXMatrixIdentity ( &m_matCurAni )`

## Call-name cross-reference candidates
- [`D3DXMatrixIdentity`](../../../../symbols/3c.md#sym-3cc0174bbcd3452da521d34dadedd85701fac0af): [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L136)

## Lexical fallback (review macro or parser coverage)
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L81) `virtual void SetProperty ( EFFANI_PROPERTY *pProperty )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L86) `virtual EFFANI_PROPERTY* GetProperty ()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L92) `virtual DxEffAni* NEWOBJ( SAnimContainer* pAnimContainer );`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L159) `virtual HRESULT Render ( const LPDIRECT3DDEVICEQ pd3dDevice, DxSkinChar* pSkinChar, const D3DXMATRIX& matCurPos );`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L162) `virtual HRESULT Render ( const LPDIRECT3DDEVICEQ pd3dDevice, DxAttBone* pAttBone, const D3DXMATRIX& matCurPos );`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L163) `virtual HRESULT Render ( const LPDIRECT3DDEVICEQ pd3dDevice, DxAttBoneRender* pAttBone, const D3DXMATRIX& matCurPos );`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h#L166) `virtual HRESULT Render ( const LPDIRECT3DDEVICEQ pd3dDevice, DxVehicle* pVehicle, const D3DXMATRIX& matCurPos );`
