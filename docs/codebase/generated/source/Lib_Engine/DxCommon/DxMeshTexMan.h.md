# RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h

Source: [RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h)

- Encoding: `utf-8-sig`; lines: 136
- Parsed function definitions: 5; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L2) `map` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L4) `string` — external/unresolved
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L5) `list` — external/unresolved
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L6) `../Meshs/DxSimpleMeshMan.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxSimpleMeshMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSimpleMeshMan.h)

## Types, fields, declarations, enumerators and macros
- [L8–9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L8-L9) **preproc_def** `#define D3DFVF_ITEM_VERTEX (D3DFVF_XYZ\|D3DFVF_DIFFUSE\|D3DFVF_TEX1)`
- [L10–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L10-L89) **class_specifier** `DxMeshTex`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L15) **enumerator** `TEXTURE_SIZE_X = 128`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L15) **enumerator** `TEXTURE_SIZE_Y = 128`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L19) **field_declaration** `std::string m_strMeshName;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L20) **field_declaration** `BOOL m_bDynamic;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L22) **field_declaration** `DxSimMesh* m_pMesh;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L23) **field_declaration** `LPDIRECT3DTEXTUREQ m_pMeshTexture;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L25) **field_declaration** `D3DXMATRIX m_matView, m_matProj, m_matWorld, m_matTrans, m_matScaling;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L26) **field_declaration** `D3DXVECTOR3 m_vObjectCenter;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L27) **field_declaration** `float m_fObjectRadius;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L29) **field_declaration** `float m_fTotTime;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L30) **field_declaration** `float m_fAngle;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L31) **field_declaration** `float m_fScalingFactor;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L34) **field_declaration** `DWORD m_dwRef;`
- [L35–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L35-L45) **struct_specifier** `TEXTUREPOS`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L37) **field_declaration** `float left;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L38) **field_declaration** `float top;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L39) **field_declaration** `float sizex;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L40) **field_declaration** `float sizey;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L48) **field_declaration** `int SetupOrthoProjForRenderCopy(LPDIRECT3DDEVICEQ pD3DDevice);`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L51) **field_declaration** `HRESULT Create ( LPDIRECT3DDEVICEQ pd3dDevice, std::string strMeshName, BOOL bDynamic );`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L52) **field_declaration** `HRESULT Delete ();`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L54) **field_declaration** `HRESULT LoadMesh ( LPDIRECT3DDEVICEQ pd3dDevice, std::string strMeshName );`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L57) **field_declaration** `HRESULT MakeTexture ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L58) **field_declaration** `HRESULT ReleaseTexture ();`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L61) **field_declaration** `HRESULT DrawTextureStatic ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L65) **field_declaration** `HRESULT UpdateRender ( float fElapsedTime, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L69) **field_declaration** `HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L70) **field_declaration** `HRESULT InvalidateDeviceObjects ();`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L90) **type_definition** `typedef DxMeshTex* PDXMESHTEX;`
- [L92–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L92-L136) **class_specifier** `DxMeshTexMan`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L95) **type_definition** `typedef std::map<std::string,DxMeshTex*> MESHTEXMAP;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L96) **type_definition** `typedef MESHTEXMAP::iterator MESHTEXMAP_ITER;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L97) **type_definition** `typedef std::list<LPDIRECT3DTEXTUREQ> REQTEXTURE;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L98) **type_definition** `typedef REQTEXTURE::iterator REQTEXTURE_ITER;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L101) **field_declaration** `MESHTEXMAP m_MeshTexMap;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L104) **field_declaration** `REQTEXTURE m_ReqTexture;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L106) **field_declaration** `HRESULT MakeTexture ( LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DTEXTUREQ &pMeshTexture );`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L107) **field_declaration** `HRESULT ReleaseTextureAll ();`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L110) **field_declaration** `HRESULT ReserveTexture ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L113) **field_declaration** `void PushTexture ( LPDIRECT3DTEXTUREQ pTexture );`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L114) **field_declaration** `LPDIRECT3DTEXTUREQ PopTexture ();`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L117) **field_declaration** `PDXMESHTEX CreateTexture ( LPDIRECT3DDEVICEQ pd3dDevice, std::string strMeshName, BOOL bDynamic );`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L118) **field_declaration** `HRESULT ReleaseTexture ( std::string strMeshName );`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L120) **field_declaration** `HRESULT DeleteAll ();`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L123) **field_declaration** `HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L124) **field_declaration** `HRESULT InvalidateDeviceObjects ();`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L126) **field_declaration** `HRESULT FrameMove ( float fTime, float fElapsedTime );`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L129) **declaration** `DxMeshTexMan(void);`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L132) **declaration** `~DxMeshTexMan(void);`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L135) **field_declaration** `static DxMeshTexMan& GetInstance();`

## Conditional compilation and directives
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L8) `#define D3DFVF_ITEM_VERTEX (D3DFVF_XYZ\|D3DFVF_DIFFUSE\|D3DFVF_TEX1)`

## Function list
- [L41–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L41-L44) `TEXTUREPOS()` → [`TEXTUREPOS`](../../../symbols/32.md#sym-3240fe19fd716bab0836fe3b21f5313e9a216235)
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L64) `LPDIRECT3DTEXTUREQ GetTexture ()` → [`GetTexture`](../../../symbols/38.md#sym-384a329994743ba88df06334c666168473ee1391)
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L66) `HRESULT ReSet ()` → [`ReSet`](../../../symbols/f0.md#sym-f07b2100d2d72c4eee633172b7134dbd1a91fb24)
- [L73–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L73-L85) `DxMeshTex () : m_bDynamic(FALSE), m_pMesh(NULL), m_pMeshTexture(NULL), m_fObjectRadius(0), m_fScalingFactor(0), m_fTotTime(0), m_fAngle(0), m_dwRef(0)` → [`DxMeshTex`](../../../symbols/50.md#sym-50d73909d693322f7ae9140dcfc5492ad3624842)
- [L86–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L86-L88) `~DxMeshTex ()` → [`~DxMeshTex`](../../../symbols/eb.md#sym-eb34a4d09c3a19941eda6f6da59d7ae85351a0e9)

### TEXTUREPOS — [L41–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L41-L44)

`TEXTUREPOS()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L43) **assignment_expression** `left=top=sizex=sizey=0.f`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L43) **assignment_expression** `sizex=sizey=0.f`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L43) **assignment_expression** `sizey=0.f`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L43) **assignment_expression** `top=sizex=sizey=0.f`

### GetTexture — [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L64)

`LPDIRECT3DTEXTUREQ GetTexture ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L64) **return_statement** `return m_pMeshTexture;`

### ReSet — [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L66)

`HRESULT ReSet ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L66) **assignment_expression** `m_fAngle = 0.0f`

### DxMeshTex — [L73–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L73-L85)

`DxMeshTex () : m_bDynamic(FALSE), m_pMesh(NULL), m_pMeshTexture(NULL), m_fObjectRadius(0), m_fScalingFactor(0), m_fTotTime(0), m_fAngle(0), m_dwRef(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~DxMeshTex — [L86–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L86-L88)

`~DxMeshTex ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Lexical fallback (review macro or parser coverage)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L15) `TEXTURE_SIZE_X = 128, TEXTURE_SIZE_Y = 128`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L22) `DxSimMesh* m_pMesh;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L90) `typedef DxMeshTex* PDXMESHTEX;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h#L95) `typedef std::map<std::string,DxMeshTex*> MESHTEXMAP;`
