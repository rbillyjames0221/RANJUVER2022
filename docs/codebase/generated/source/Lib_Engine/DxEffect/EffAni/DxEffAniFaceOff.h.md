# RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h

Source: [RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h)

- Encoding: `cp949`; lines: 130
- Parsed function definitions: 8; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L2) `DxEffAni.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/EffAni/DxEffAni.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAni.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L4) `DxMethods.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxMethods.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L5) `list` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L8) **class_specifier** `DxSkinChar`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L10) **class_specifier** `DxAttBone`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L11) **class_specifier** `DxAttBoneRender`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L14) **class_specifier** `DxVehicle`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L16) **struct_specifier** `EFF_PROPGROUP`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L17) **class_specifier** `DxEffSingleGroup`
- [L19–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L19-L27) **struct_specifier** `EFFANI_PROPERTY_FACEOFF`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L21) **field_declaration** `TCHAR m_szTexture[32];`
- [L29–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L29-L84) **class_specifier** `DxEffAniData_FaceOff`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L32) **field_declaration** `static DWORD VERSION;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L33) **field_declaration** `static DWORD TYPEID;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L34) **field_declaration** `static TCHAR NAME[64];`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L46) **field_declaration** `EFFANI_PROPERTY_FACEOFF m_Property;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L51) **field_declaration** `TCHAR m_szTexture[32];`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L56) **field_declaration** `BOOL m_bCreated;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L60) **field_declaration** `BOOL CheckEff ( DWORD dwCurKeyTime, DWORD dwPrevFrame );`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L74) **field_declaration** `virtual DxEffAni* NEWOBJ( SAnimContainer* pAnimContainer );`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L75) **field_declaration** `virtual HRESULT LoadFile ( basestream &SFile, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L76) **field_declaration** `virtual HRESULT SaveFile ( CSerialFile &SFile );`
- [L86–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L86-L129) **class_specifier** `DxEffAniFaceOff`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L89) **field_declaration** `TCHAR m_szTexture[32];`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L92) **field_declaration** `LPDIRECT3DTEXTUREQ m_pTexture;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L95) **field_declaration** `LPDIRECT3DDEVICEQ m_pd3dDevice;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L97) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pSavedBaseSB;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L98) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pEffectBaseSB;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L101) **field_declaration** `static HRESULT CreateDevice ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L102) **field_declaration** `static HRESULT ReleaseDevice ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L105) **field_declaration** `virtual HRESULT OneTimeSceneInit ();`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L106) **field_declaration** `virtual HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L107) **field_declaration** `virtual HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L108) **field_declaration** `virtual HRESULT InvalidateDeviceObjects ();`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L109) **field_declaration** `virtual HRESULT DeleteDeviceObjects ();`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L110) **field_declaration** `virtual HRESULT FinalCleanup ();`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L113) **field_declaration** `virtual HRESULT FrameMove ( float fTime, float fElapsedTime );`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L114) **field_declaration** `virtual HRESULT Render ( const LPDIRECT3DDEVICEQ pd3dDevice, DxSkinChar* pSkinChar, const D3DXMATRIX& matCurPos );`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L117) **field_declaration** `virtual HRESULT Render ( const LPDIRECT3DDEVICEQ pd3dDevice, DxAttBone* pAttBone, const D3DXMATRIX& matCurPos );`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L118) **field_declaration** `virtual HRESULT Render ( const LPDIRECT3DDEVICEQ pd3dDevice, DxAttBoneRender* pAttBone, const D3DXMATRIX& matCurPos );`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L121) **field_declaration** `virtual HRESULT Render ( const LPDIRECT3DDEVICEQ pd3dDevice, DxVehicle* pVehicle, const D3DXMATRIX& matCurPos );`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L124) **field_declaration** `virtual BOOL IsHeadDrawChild();`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L127) **declaration** `DxEffAniFaceOff(void);`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L128) **declaration** `~DxEffAniFaceOff(void);`

## Function list
- [L23–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L23-L26) `EFFANI_PROPERTY_FACEOFF ()` → [`EFFANI_PROPERTY_FACEOFF`](../../../../symbols/f1.md#sym-f1e79ef7736bea9635e3d42bb74b93172044ad88)
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L37) `virtual DWORD GetTypeID ()` → [`GetTypeID`](../../../../symbols/a7.md#sym-a7268ec1393e685a1acca00d489708a0893f0dff)
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L38) `virtual DWORD GetFlag ()` → [`GetFlag`](../../../../symbols/f5.md#sym-f576cd270458ab637742f67325fc1ed7b9255fb2)
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L39) `virtual const TCHAR* GetName ()` → [`GetName`](../../../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6)
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L57) `void SetCreated ( BOOL bCreated )` → [`SetCreated`](../../../../symbols/7c.md#sym-7c49aad2fe839838bd65b8f6bee5f493482b38cb)
- [L63–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L63-L66) `virtual void SetProperty ( EFFANI_PROPERTY *pProperty )` → [`SetProperty`](../../../../symbols/15.md#sym-1562b5edf30b192df21434b9764df793e881dfc4)
- [L68–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L68-L71) `virtual EFFANI_PROPERTY* GetProperty ()` → [`GetProperty`](../../../../symbols/14.md#sym-14dd1482b9f8026aa754e24158dafdd7a11c7c86)
- [L79–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L79-L83) `DxEffAniData_FaceOff () : DxEffAniData(), m_bCreated(FALSE)` → [`DxEffAniData_FaceOff`](../../../../symbols/3d.md#sym-3dac7c65edf9b2d28351458b35bfe2a1428f7c42)

### EFFANI_PROPERTY_FACEOFF — [L23–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L23-L26)

`EFFANI_PROPERTY_FACEOFF ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L25) **call_expression** `StringCchCopy( m_szTexture, 32, _T("<string>") )`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L25) **call_expression** `_T("<string>")`

### GetTypeID — [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L37)

`virtual DWORD GetTypeID ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L37) **return_statement** `return TYPEID;`

### GetFlag — [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L38)

`virtual DWORD GetFlag ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L38) **return_statement** `return NULL;`

### GetName — [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L39)

`virtual const TCHAR* GetName ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L39) **return_statement** `return NAME;`

### SetCreated — [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L57)

`void SetCreated ( BOOL bCreated )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L57) **assignment_expression** `m_bCreated = bCreated`

### SetProperty — [L63–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L63-L66)

`virtual void SetProperty ( EFFANI_PROPERTY *pProperty )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L65) **assignment_expression** `m_Property = *((EFFANI_PROPERTY_FACEOFF*)pProperty)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L65) **cast_expression** `(EFFANI_PROPERTY_FACEOFF*)pProperty`

### GetProperty — [L68–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L68-L71)

`virtual EFFANI_PROPERTY* GetProperty ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L70) **return_statement** `return &m_Property;`

### DxEffAniData_FaceOff — [L79–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L79-L83)

`DxEffAniData_FaceOff () : DxEffAniData(), m_bCreated(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Call-name cross-reference candidates
- [`StringCchCopy`](../../../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L25)
- [`_T`](../../../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L25)

## Lexical fallback (review macro or parser coverage)
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L63) `virtual void SetProperty ( EFFANI_PROPERTY *pProperty )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L68) `virtual EFFANI_PROPERTY* GetProperty ()`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L74) `virtual DxEffAni* NEWOBJ( SAnimContainer* pAnimContainer );`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L114) `virtual HRESULT Render ( const LPDIRECT3DDEVICEQ pd3dDevice, DxSkinChar* pSkinChar, const D3DXMATRIX& matCurPos );`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L117) `virtual HRESULT Render ( const LPDIRECT3DDEVICEQ pd3dDevice, DxAttBone* pAttBone, const D3DXMATRIX& matCurPos );`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L118) `virtual HRESULT Render ( const LPDIRECT3DDEVICEQ pd3dDevice, DxAttBoneRender* pAttBone, const D3DXMATRIX& matCurPos );`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h#L121) `virtual HRESULT Render ( const LPDIRECT3DDEVICEQ pd3dDevice, DxVehicle* pVehicle, const D3DXMATRIX& matCurPos );`
