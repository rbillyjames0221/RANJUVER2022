# RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h

Source: [RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h)

- Encoding: `cp949`; lines: 72
- Parsed function definitions: 3; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L2) `list` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L5) **class_specifier** `DxEffAni`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L6) **class_specifier** `DxSkinChar`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L8) **class_specifier** `DxAttBone`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L9) **class_specifier** `DxAttBoneRender`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L12) **class_specifier** `DxVehicle`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L14) **struct_specifier** `SKINEFFDATA`
- [L19–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L19-L72) **class_specifier** `DxEffAniPlayer`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L22) **type_definition** `typedef std::list<DxEffAni*> EFFLIST;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L23) **type_definition** `typedef EFFLIST::iterator EFFLIST_ITER;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L26) **field_declaration** `LPDIRECT3DDEVICEQ m_pd3dDevice;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L28) **field_declaration** `float m_fTimer;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L29) **field_declaration** `EFFLIST m_listAni;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L30) **field_declaration** `EFFLIST m_listOneSet;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L33) **field_declaration** `void CreateEff ( DxEffAniData* pEff, PSANIMCONTAINER pAnimContainer );`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L36) **field_declaration** `void CheckCreateEff( PSANIMCONTAINER pAnimContainer );`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L37) **field_declaration** `void CheckCreateEff( PSANIMCONTAINER pAnimContainer, int dwPrevFrame, DWORD dwCurKeyTime );`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L38) **field_declaration** `void ResetEff( PSANIMCONTAINER pAnimContainer );`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L46) **field_declaration** `HRESULT RemoveAllEff ();`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L47) **field_declaration** `HRESULT DeleteEff ( const TCHAR* szFile );`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L50) **field_declaration** `HRESULT FrameMove ( PSANIMCONTAINER pAnimContainer, float fTime, float fElapsedTime, SKINEFFDATA& sSKINEFFDATA );`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L51) **field_declaration** `HRESULT Render ( const LPDIRECT3DDEVICEQ pd3dDevice, DxSkinChar* pSkinChar, const D3DXMATRIX& matCurPos );`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L54) **field_declaration** `HRESULT Render ( const LPDIRECT3DDEVICEQ pd3dDevice, DxAttBone* pAttBone, const D3DXMATRIX& matCurPos );`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L55) **field_declaration** `HRESULT Render ( const LPDIRECT3DDEVICEQ pd3dDevice, DxAttBoneRender* pAttBone, const D3DXMATRIX& matCurPos );`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L58) **field_declaration** `HRESULT Render ( const LPDIRECT3DDEVICEQ pd3dDevice, DxVehicle* pVehicle, const D3DXMATRIX& matCurPos );`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L61) **field_declaration** `HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L62) **field_declaration** `HRESULT RestoreDeviceObjects ();`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L64) **field_declaration** `HRESULT InvalidateDeviceObjects ();`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L65) **field_declaration** `HRESULT DeleteDeviceObjects ();`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L68) **declaration** `DxEffAniPlayer (void);`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L71) **declaration** `~DxEffAniPlayer (void);`

## Function list
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L41) `DWORD GetAmount ()` → [`GetAmount`](../../../../symbols/15.md#sym-15750f7de651b24485b0578d095ffbc668977343)
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L43) `void SetTime ( float fTimer )` → [`SetTime`](../../../../symbols/c8.md#sym-c861da715e5e6132e3ae93ce87a9926d6f068980)
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L44) `float GetTime ()` → [`GetTime`](../../../../symbols/95.md#sym-95a4b66ee9ef2bdb4ce87d311f9c7b7401d4056f)

### GetAmount — [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L41)

`DWORD GetAmount ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L41) **call_expression** `DWORD(m_listAni.size())`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L41) **call_expression** `m_listAni.size()`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L41) **return_statement** `return DWORD(m_listAni.size());`

### SetTime — [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L43)

`void SetTime ( float fTimer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L43) **assignment_expression** `m_fTimer = fTimer`

### GetTime — [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L44)

`float GetTime ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L44) **return_statement** `return m_fTimer;`

## Call-name cross-reference candidates
- [`DWORD`](../../../../symbols/c2.md#sym-c265d30d8d7b94595ee17c4acff00356cbe1e73a): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L41)
- [`size`](../../../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L41)

## Lexical fallback (review macro or parser coverage)
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L22) `typedef std::list<DxEffAni*> EFFLIST;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L33) `void CreateEff ( DxEffAniData* pEff, PSANIMCONTAINER pAnimContainer );`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L47) `HRESULT DeleteEff ( const TCHAR* szFile );`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L51) `HRESULT Render ( const LPDIRECT3DDEVICEQ pd3dDevice, DxSkinChar* pSkinChar, const D3DXMATRIX& matCurPos );`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L54) `HRESULT Render ( const LPDIRECT3DDEVICEQ pd3dDevice, DxAttBone* pAttBone, const D3DXMATRIX& matCurPos );`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L55) `HRESULT Render ( const LPDIRECT3DDEVICEQ pd3dDevice, DxAttBoneRender* pAttBone, const D3DXMATRIX& matCurPos );`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h#L58) `HRESULT Render ( const LPDIRECT3DDEVICEQ pd3dDevice, DxVehicle* pVehicle, const D3DXMATRIX& matCurPos );`
