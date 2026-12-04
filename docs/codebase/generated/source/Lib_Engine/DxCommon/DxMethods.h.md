# RanSource/Lib_Engine/DxCommon/DxMethods.h

Source: [RanSource/Lib_Engine/DxCommon/DxMethods.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h)

- Encoding: `cp949`; lines: 291
- Parsed function definitions: 14; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L3) `GASSERT.h` — basename-candidate: [RanSource/Lib_Engine/Common/gassert.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/gassert.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L5) `string` — external/unresolved
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L268) `DxCustomTypes.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxCustomTypes.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxCustomTypes.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L2-L3) **preproc_def** `#define _DXMATRIXDECOMP_H__INCLUDED_`
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L11-L12) **preproc_function_def** `#define RGBA_GETALPHA(rgb) ((rgb) >> 24)`
- [L12–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L12-L13) **preproc_function_def** `#define RGBA_GETRED(rgb) (((rgb) >> 16) & 0xff)`
- [L13–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L13-L14) **preproc_function_def** `#define RGBA_GETGREEN(rgb) (((rgb) >> 8) & 0xff)`
- [L14–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L14-L15) **preproc_function_def** `#define RGBA_GETBLUE(rgb) ((rgb) & 0xff)`
- [L15–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L15-L16) **preproc_function_def** `#define RGBA_MAKE(r, g, b, a) ((D3DCOLOR) (((a) << 24) \| ((r) << 16) \| ((g) << 8) \| (b)))`
- [L18–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L18-L20) **declaration** `void D3DXVec3Combine ( D3DXVECTOR3* pCOMBINE, const D3DXVECTOR3* V1, const float fScale1, const D3DXVECTOR3* v2, const float fScale2 );`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L22) **declaration** `float D3DXMatrixDeterminantX ( const D3DXMATRIX* pM );`
- [L24–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L24-L46) **enum_specifier** `ENUMDECOMP`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L26) **enumerator** `DECOMP_SCALEX = 0`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L27) **enumerator** `DECOMP_SCALEY = 1`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L28) **enumerator** `DECOMP_SCALEZ = 2`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L30) **enumerator** `DECOMP_SHEARXY = 3`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L31) **enumerator** `DECOMP_SHEARXZ = 4`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L32) **enumerator** `DECOMP_SHEARYZ = 5`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L34) **enumerator** `DECOMP_ROTATEX = 6`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L35) **enumerator** `DECOMP_ROTATEY = 7`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L36) **enumerator** `DECOMP_ROTATEZ = 8`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L38) **enumerator** `DECOMP_TRANSX = 9`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L39) **enumerator** `DECOMP_TRANSY = 10`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L40) **enumerator** `DECOMP_TRANSZ = 11`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L42) **enumerator** `DECOMP_PERSPX = 12`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L43) **enumerator** `DECOMP_PERSPY = 13`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L44) **enumerator** `DECOMP_PERSPZ = 14`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L45) **enumerator** `DECOMP_PERSPW = 15`
- [L48–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L48-L80) **struct_specifier** `DXDECOMP`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L54) **field_declaration** `float fScaleX, fScaleY, fScaleZ;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L55) **field_declaration** `float fShearXY, fShearXZ, fShearYZ;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L56) **field_declaration** `float fRotateX, fRotateY, fRotateZ;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L57) **field_declaration** `float fTransX, fTransY, fTransZ;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L58) **field_declaration** `float fPerspX, fPerspY, fPerspZ, fPerspW;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L63) **field_declaration** `float buffer[16];`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L82) **declaration** `BOOL D3DXMatrixDecomp ( const D3DMATRIX &Mat, DXDECOMP &Decomp );`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L83) **declaration** `BOOL D3DXMatrixDecompX ( const D3DMATRIX &Mat, D3DXVECTOR3 &vTrans, D3DXVECTOR3 &vRotate, D3DXVECTOR3 &vScale );`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L84) **declaration** `BOOL D3DXMatrixCompX ( D3DMATRIX &Mat, const D3DXVECTOR3 &vTrans, const D3DXVECTOR3 &vRotate, const D3DXVECTOR3 &vScale );`
- [L86–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L86-L98) **struct_specifier** `DXAFFINEPARTS`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L88) **field_declaration** `D3DXVECTOR3 vTrans;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L89) **field_declaration** `D3DXVECTOR3 vRotate;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L90) **field_declaration** `D3DXVECTOR3 vScale;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L100) **type_definition** `typedef DXAFFINEPARTS* LPDXAFFINEPARTS;`
- [L107–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L107-L156) **class_specifier** `DXAFFINEMATRIX`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L110) **field_declaration** `LPD3DXMATRIX m_pmatLocal;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L111) **field_declaration** `LPDXAFFINEPARTS m_pAffineParts;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L163) **declaration** `extern const D3DXVECTOR3 vDIRORIG;`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L199) **declaration** `D3DMATRIX& DxBillboardLookAt ( D3DXVECTOR3 *BillboardPos, D3DXMATRIX &matView );`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L200) **declaration** `D3DMATRIX& DxBillboardLookAt ( D3DXVECTOR3 *BillboardPos, D3DXVECTOR3 *CarmeraPos, D3DXVECTOR3 *UpPos );`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L201) **declaration** `D3DXMATRIX& DxBillboardLookAtHeight ( D3DXVECTOR3 *BillboardPos, D3DXMATRIX &matView );`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L202) **declaration** `D3DMATRIX& DxBillboardLookAtGround ( D3DXVECTOR3 *BillboardPos, D3DXVECTOR3 *CarmeraPos );`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L203) **declaration** `D3DMATRIX& DxBillboardLookAtDir ( D3DXVECTOR3 *BillboardPos, D3DXVECTOR3 *CarmeraPos );`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L204) **declaration** `D3DMATRIX& DxBillboardLookAtDir ( const D3DXVECTOR3 *Dir );`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L205) **declaration** `D3DMATRIX& DxBillboardLookAtDirXZ ( D3DXVECTOR3 *Dir );`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L206) **declaration** `D3DXVECTOR3 DxSplit ( D3DXPLANE *vPlane, D3DXVECTOR3 *vPos1, D3DXVECTOR3 *vPos2 );`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L207) **declaration** `D3DXVECTOR3 DxBezier ( D3DXVECTOR3 vParent, D3DXVECTOR3 vPrevPos, D3DXVECTOR3 vPrevPos2 );`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L208) **declaration** `DWORD VectortoRGBA( D3DXVECTOR3* v, FLOAT fHeight );`
- [L210–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L210-L211) **declaration** `void DxImageMap ( LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DTEXTUREQ pSrcTexture, LPDIRECT3DSURFACEQ pDestSurface, const DWORD dwTexSize );`
- [L212–213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L212-L213) **declaration** `void DxImageMap( LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DTEXTUREQ pSrcTex0, LPDIRECT3DTEXTUREQ pSrcTex1, LPDIRECT3DSURFACEQ pDestSurf, const DWORD dwTexSize );`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L214) **declaration** `void D3DXImageBlur( const LPDIRECT3DDEVICEQ pd3dDevice, const LPDIRECT3DTEXTUREQ pSrcTex, const float fTexWidth, const float fTexHeight );`
- [L215–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L215-L216) **declaration** `void D3DXImageCopy( const LPDIRECT3DDEVICEQ pd3dDevice, const LPDIRECT3DTEXTUREQ pSrcTex, const LPDIRECT3DSURFACEQ pDestSuf, const UINT nPoint, const UINT nFull, const UINT nTexSize );`
- [L217–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L217-L218) **declaration** `void DxImageMap ( LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DTEXTUREQ pSrcTexture, LPDIRECT3DSURFACEQ pDestSurface, D3DCOLOR cColor, const DWORD dwTexSize );`
- [L219–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L219-L220) **declaration** `void DxImageMapRHW ( LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DTEXTUREQ pSrcTexture, LPDIRECT3DSURFACEQ pDestSurface, const BOOL bNew, const DWORD dwTexSize );`
- [L221–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L221-L222) **declaration** `void DxImageMapRHW ( LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DTEXTUREQ pSrcTexture, LPDIRECT3DSURFACEQ pDestSurface, LPDIRECT3DSURFACEQ pDestZBuffer, const BOOL bNew, const DWORD dwWidth, const DWORD dwHeight );`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L224) **declaration** `D3DXVECTOR2 DxPosToTexUV( D3DXVECTOR3 vPos, const D3DXMATRIX& matVP, const DWORD dwWidth, const DWORD dwheight );`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L225) **declaration** `void DxSetTextureMatrix( LPDIRECT3DDEVICEQ pd3dDevice, DWORD dwStage, const D3DXMATRIX& matVP );`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L226) **declaration** `void DxSetTextureMatrix( LPDIRECT3DDEVICEQ pd3dDevice, DWORD dwStage, const D3DXVECTOR3& vDir );`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L227) **declaration** `void DxResetTextureMatrix( LPDIRECT3DDEVICEQ pd3dDevice, DWORD dwStage );`
- [L235–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L235-L236) **declaration** `void DxImageMove ( LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DTEXTUREQ pSrcTexture, LPDIRECT3DSURFACEQ pDestSurface, const D3DXVECTOR2 vMoveUV, const BOOL bNew, const DWORD dwFVF, const D3DCOLOR cColor, D3DXVECTOR2 vTexUV, const DWORD dwTexSize=128 );`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L238) **declaration** `void DxImageMoveDiffuse ( LPDIRECT3DDEVICEQ pd3dDevice, const D3DXVECTOR2 vMoveUV, const D3DCOLOR cColor, const DWORD dwTexSize, D3DXVECTOR2 vTexUV );`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L239) **declaration** `void DxImageMoveNoDiffuse ( LPDIRECT3DDEVICEQ pd3dDevice, const D3DXVECTOR2 vMoveUV, const DWORD dwTexSize, D3DXVECTOR2 vTexUV );`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L242) **declaration** `std::string GetSpecularName( std::string strSrcName, std::string strAddName );`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L243) **declaration** `std::string ChangeExtName( std::string strSrcName, std::string strExtName );`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L246) **declaration** `void D3DXMatrixMultiply_MM ( D3DXMATRIX& sOut, const D3DXMATRIX& sM1, const D3DXMATRIX& sM2 );`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L247) **declaration** `void D3DXMatrixMultiply_RM1 ( D3DXMATRIX& sOut, const D3DXMATRIX& sRotate, const D3DXMATRIX& sM );`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L248) **declaration** `void D3DXMatrixMultiply_RM2 ( const D3DXMATRIX& sRotate, D3DXMATRIX& sOut );`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L249) **declaration** `void D3DXMatrixMultiply_RM3 ( D3DXMATRIX& sOut, const D3DXMATRIX& sRotate );`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L250) **declaration** `void D3DXMatrixMultiply_SM_fUp ( const float fScale, D3DXMATRIX& sOut );`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L251) **declaration** `void D3DXMatrixMultiply_SM_fDown ( const float fScale, D3DXMATRIX& sOut );`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L252) **declaration** `void D3DXMatrixMultiply_SM ( D3DXMATRIX& sOut, const D3DXVECTOR3& vScale );`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L253) **declaration** `void D3DXMatrixMultiply_MIRROR ( D3DXMATRIX& sOut );`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L255) **declaration** `void D3DXMatrixBillboard ( D3DXMATRIX& sOut, const D3DXVECTOR3 *Dir );`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L256) **declaration** `void D3DXMatrixBillboardGround ( D3DXMATRIX& sOut );`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L258) **declaration** `void D3DXMatrixAABBTransform( D3DXVECTOR3& vMax, D3DXVECTOR3& vMin, const D3DXMATRIX& sM );`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L259) **declaration** `BOOL D3DXMatrixToSQT( D3DXVECTOR3& vScale, D3DXQUATERNION& sQuat, D3DXVECTOR3 &Trans, D3DXMATRIX matWorldIN );`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L262) **class_specifier** `CSerialFile`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L263) **declaration** `void LPD3DXMESH_Save( CSerialFile& SFile, LPD3DXMESH pMesh );`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L264) **declaration** `void LPD3DXMESH_Load( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, LPD3DXMESH& pMesh );`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L267) **declaration** `void MakeFolder(const char *dir);`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L272) **declaration** `void D3DXClipVolumeTransform ( CLIPVOLUME &pOut, const CLIPVOLUME &pCV, const D3DXMATRIX& matWorld );`
- [L275–276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L275-L276) **preproc_function_def** `#define FP_BITS(fp) (*(DWORD *)&(fp))`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L277) **declaration** `static unsigned int fast_sqrt_table[0x10000];`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L279) **declaration** `void build_sqrt_table();`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L1) `#if !defined(_DXMATRIXDECOMP_H__INCLUDED_)`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L2) `#define _DXMATRIXDECOMP_H__INCLUDED_`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L11) `#define RGBA_GETALPHA(rgb) ((rgb) >> 24)`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L12) `#define RGBA_GETRED(rgb) (((rgb) >> 16) & 0xff)`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L13) `#define RGBA_GETGREEN(rgb) (((rgb) >> 8) & 0xff)`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L14) `#define RGBA_GETBLUE(rgb) ((rgb) & 0xff)`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L15) `#define RGBA_MAKE(r, g, b, a) ((D3DCOLOR) (((a) << 24) \| ((r) << 16) \| ((g) << 8) \| (b)))`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L275) `#define FP_BITS(fp) (*(DWORD *)&(fp))`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L291) `#endif`

## Function list
- [L67–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L67-L70) `float& operator[] ( const int nIndex )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L72–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L72-L79) `DXDECOMP () : fScaleX(1.0f), fScaleY(1.0f), fScaleZ(1.0f), fShearXY(0.0f), fShearXZ(0.0f), fShearYZ(0.0f), fRotateX(0.0f), fRotateY(0.0f), fRotateZ(0.0f), fTransX(0.0f), fTransY(0.0f), fTransZ(0.0f), fPerspX(0.0f), fPerspY(0.0f), fPerspZ(0.0f), fPerspW(0.0f)` → [`DXDECOMP`](../../../symbols/00.md#sym-00da0c2a97ef2015ef058eb51b88c23eb3f29c76)
- [L92–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L92-L97) `DXAFFINEPARTS () : vTrans(D3DXVECTOR3(0,0,0)), vRotate(D3DXVECTOR3(0,0,0)), vScale(D3DXVECTOR3(1,1,1))` → [`DXAFFINEPARTS`](../../../symbols/89.md#sym-899c3ef7cca218e3a5c581d18fac5f6dee548e6e)
- [L102–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L102-L105) `inline BOOL D3DXMatrixCompX ( D3DMATRIX &Mat, const DXAFFINEPARTS &AffineParts )` → [`D3DXMatrixCompX`](../../../symbols/ac.md#sym-acafc6c10350e9fd485c503d9fe09945165f14e3)
- [L114–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L114-L123) `void UseAffineMatrix ()` → [`UseAffineMatrix`](../../../symbols/d7.md#sym-d7346fa2527b76279aa218ae8ad9ba78a009d17d)
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L125) `BOOL IsUseAffineMatrix ()` → [`IsUseAffineMatrix`](../../../symbols/79.md#sym-79bb74a66acc9f0378c1dcb16dcb6a861aebfbec)
- [L127–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L127-L140) `void SetAffineValue ( const LPDXAFFINEPARTS pAffineParts=NULL )` → [`SetAffineValue`](../../../symbols/b7.md#sym-b7e2bf347c66afaca44357f6f46269de88a24675)
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L142) `virtual void SerialData ()` → [`SerialData`](../../../symbols/ab.md#sym-abd223f61236fe5868d1e1f17eaa4d413d592d7b)
- [L145–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L145-L149) `DXAFFINEMATRIX() : m_pmatLocal(NULL), m_pAffineParts(NULL)` → [`DXAFFINEMATRIX`](../../../symbols/ca.md#sym-ca73b96d022efe3d0808ea8e22ac304281b0ca1e)
- [L151–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L151-L155) `virtual ~DXAFFINEMATRIX()` → [`~DXAFFINEMATRIX`](../../../symbols/0d.md#sym-0d35a0d01eedfeacee81a92c5d6acc32feeecb42)
- [L164–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L164-L187) `inline float DXGetThetaYFromDirection ( const D3DXVECTOR3 vDir, const D3DXVECTOR3 &vDirOrig )` → [`DXGetThetaYFromDirection`](../../../symbols/d1.md#sym-d159ac66a83533cb93ca3edf4d9c66f818addc3d)
- [L189–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L189-L192) `inline BOOL DxIsZeroVector ( D3DXVECTOR3 &vDir )` → [`DxIsZeroVector`](../../../symbols/23.md#sym-2386c597dc567f8ea25e4ad96f2a83a9323b48fe)
- [L194–197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L194-L197) `inline BOOL DxIsMinVector ( D3DXVECTOR3 &vDir, float fError )` → [`DxIsMinVector`](../../../symbols/65.md#sym-65701638d52b573d3589ddee6505cbcd319f9c43)
- [L281–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L281-L289) `inline float fastsqrt(float n)` → [`fastsqrt`](../../../symbols/b5.md#sym-b5ca71ff8d1371b16cf1991d9c9850d28c268c81)

### operator[] — [L67–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L67-L70)

`float& operator[] ( const int nIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L69) **return_statement** `return buffer[nIndex];`

### DXDECOMP — [L72–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L72-L79)

`DXDECOMP () : fScaleX(1.0f), fScaleY(1.0f), fScaleZ(1.0f), fShearXY(0.0f), fShearXZ(0.0f), fShearYZ(0.0f), fRotateX(0.0f), fRotateY(0.0f), fRotateZ(0.0f), fTransX(0.0f), fTransY(0.0f), fTransZ(0.0f), fPerspX(0.0f), fPerspY(0.0f), fPerspZ(0.0f), fPerspW(0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DXAFFINEPARTS — [L92–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L92-L97)

`DXAFFINEPARTS () : vTrans(D3DXVECTOR3(0,0,0)), vRotate(D3DXVECTOR3(0,0,0)), vScale(D3DXVECTOR3(1,1,1))`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L93) **call_expression** `D3DXVECTOR3(0,0,0)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L94) **call_expression** `D3DXVECTOR3(0,0,0)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L95) **call_expression** `D3DXVECTOR3(1,1,1)`

### D3DXMatrixCompX — [L102–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L102-L105)

`inline BOOL D3DXMatrixCompX ( D3DMATRIX &Mat, const DXAFFINEPARTS &AffineParts )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L104) **call_expression** `D3DXMatrixCompX ( Mat, AffineParts.vTrans, AffineParts.vRotate, AffineParts.vScale )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L104) **return_statement** `return D3DXMatrixCompX ( Mat, AffineParts.vTrans, AffineParts.vRotate, AffineParts.vScale );`

### UseAffineMatrix — [L114–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L114-L123)

`void UseAffineMatrix ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L116) **call_expression** `SAFE_DELETE(m_pmatLocal)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L117) **call_expression** `SAFE_DELETE(m_pAffineParts)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L119) **assignment_expression** `m_pmatLocal = new D3DXMATRIX`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L119) **new_expression** `new D3DXMATRIX`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L120) **assignment_expression** `m_pAffineParts = new DXAFFINEPARTS`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L120) **new_expression** `new DXAFFINEPARTS`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L122) **call_expression** `D3DXMatrixIdentity ( m_pmatLocal )`

### IsUseAffineMatrix — [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L125)

`BOOL IsUseAffineMatrix ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L125) **binary_expression** `m_pAffineParts!=NULL`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L125) **binary_expression** `m_pmatLocal!=NULL`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L125) **binary_expression** `m_pmatLocal!=NULL && m_pAffineParts!=NULL`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L125) **return_statement** `return m_pmatLocal!=NULL && m_pAffineParts!=NULL;`

### SetAffineValue — [L127–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L127-L140)

`void SetAffineValue ( const LPDXAFFINEPARTS pAffineParts=NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L129) **call_expression** `GASSERT(m_pmatLocal)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L130) **call_expression** `GASSERT(m_pAffineParts)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L132) **if_statement** `if ( pAffineParts )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L134) **assignment_expression** `*m_pAffineParts = *pAffineParts`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L137) **call_expression** `D3DXMatrixCompX ( *m_pmatLocal, *pAffineParts )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L139) **call_expression** `SerialData ()`

### SerialData — [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L142)

`virtual void SerialData ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DXAFFINEMATRIX — [L145–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L145-L149)

`DXAFFINEMATRIX() : m_pmatLocal(NULL), m_pAffineParts(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~DXAFFINEMATRIX — [L151–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L151-L155)

`virtual ~DXAFFINEMATRIX()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L153) **call_expression** `SAFE_DELETE(m_pmatLocal)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L154) **call_expression** `SAFE_DELETE(m_pAffineParts)`

### DXGetThetaYFromDirection — [L164–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L164-L187)

`inline float DXGetThetaYFromDirection ( const D3DXVECTOR3 vDir, const D3DXVECTOR3 &vDirOrig )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L169) **assignment_expression** `fLengthXZ = (float) sqrt ( vDirOrig.x*vDirOrig.x + vDirOrig.z*vDirOrig.z )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L169) **binary_expression** `vDirOrig.x*vDirOrig.x`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L169) **binary_expression** `vDirOrig.x*vDirOrig.x + vDirOrig.z*vDirOrig.z`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L169) **binary_expression** `vDirOrig.z*vDirOrig.z`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L169) **call_expression** `sqrt ( vDirOrig.x*vDirOrig.x + vDirOrig.z*vDirOrig.z )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L169) **cast_expression** `(float) sqrt ( vDirOrig.x*vDirOrig.x + vDirOrig.z*vDirOrig.z )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L170) **assignment_expression** `fLengthXZ = 0.001f`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L170) **binary_expression** `fLengthXZ == 0`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L170) **if_statement** `if ( fLengthXZ == 0 )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L172) **assignment_expression** `fThetaY = (float) acos ( vDirOrig.x / fLengthXZ )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L172) **binary_expression** `vDirOrig.x / fLengthXZ`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L172) **call_expression** `acos ( vDirOrig.x / fLengthXZ )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L172) **cast_expression** `(float) acos ( vDirOrig.x / fLengthXZ )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L173) **assignment_expression** `fThetaY = -fThetaY`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L173) **binary_expression** `vDirOrig.z>0`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L173) **if_statement** `if ( vDirOrig.z>0 )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L173) **unary_expression** `-fThetaY`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L175) **call_expression** `D3DXMatrixRotationY ( &matYRot, -fThetaY )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L175) **unary_expression** `-fThetaY`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L178) **call_expression** `D3DXVec3TransformCoord ( &vRotDir, &vDir, &matYRot )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L180) **assignment_expression** `fLengthXZ = (float) sqrt ( vRotDir.x*vRotDir.x + vRotDir.z*vRotDir.z )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L180) **binary_expression** `vRotDir.x*vRotDir.x`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L180) **binary_expression** `vRotDir.x*vRotDir.x + vRotDir.z*vRotDir.z`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L180) **binary_expression** `vRotDir.z*vRotDir.z`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L180) **call_expression** `sqrt ( vRotDir.x*vRotDir.x + vRotDir.z*vRotDir.z )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L180) **cast_expression** `(float) sqrt ( vRotDir.x*vRotDir.x + vRotDir.z*vRotDir.z )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L181) **assignment_expression** `fLengthXZ = 0.001f`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L181) **binary_expression** `fLengthXZ == 0`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L181) **if_statement** `if ( fLengthXZ == 0 )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L183) **assignment_expression** `fThetaY = (float) acos ( vRotDir.x / fLengthXZ )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L183) **binary_expression** `vRotDir.x / fLengthXZ`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L183) **call_expression** `acos ( vRotDir.x / fLengthXZ )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L183) **cast_expression** `(float) acos ( vRotDir.x / fLengthXZ )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L184) **assignment_expression** `fThetaY = -fThetaY`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L184) **binary_expression** `vRotDir.z>0`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L184) **if_statement** `if ( vRotDir.z>0 )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L184) **unary_expression** `-fThetaY`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L186) **return_statement** `return fThetaY;`

### DxIsZeroVector — [L189–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L189-L192)

`inline BOOL DxIsZeroVector ( D3DXVECTOR3 &vDir )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L191) **binary_expression** `vDir.x == 0.0f`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L191) **binary_expression** `vDir.x == 0.0f && vDir.y == 0.0f`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L191) **binary_expression** `vDir.x == 0.0f && vDir.y == 0.0f && vDir.z == 0.0f`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L191) **binary_expression** `vDir.y == 0.0f`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L191) **binary_expression** `vDir.z == 0.0f`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L191) **return_statement** `return vDir.x == 0.0f && vDir.y == 0.0f && vDir.z == 0.0f;`

### DxIsMinVector — [L194–197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L194-L197)

`inline BOOL DxIsMinVector ( D3DXVECTOR3 &vDir, float fError )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L196) **binary_expression** `fabs(vDir.x) < fError`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L196) **binary_expression** `fabs(vDir.x) < fError && fabs(vDir.y) < fError`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L196) **binary_expression** `fabs(vDir.x) < fError && fabs(vDir.y) < fError && fabs(vDir.z) < fError`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L196) **binary_expression** `fabs(vDir.y) < fError`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L196) **binary_expression** `fabs(vDir.z) < fError`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L196) **call_expression** `fabs(vDir.x)`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L196) **call_expression** `fabs(vDir.y)`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L196) **call_expression** `fabs(vDir.z)`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L196) **return_statement** `return ( fabs(vDir.x) < fError && fabs(vDir.y) < fError && fabs(vDir.z) < fError );`

### fastsqrt — [L281–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L281-L289)

`inline float fastsqrt(float n)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L283) **binary_expression** `FP_BITS(n) == 0`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L283) **call_expression** `FP_BITS(n)`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L283) **if_statement** `if (FP_BITS(n) == 0)`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L284) **return_statement** `return 0.0;`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L286) **assignment_expression** `FP_BITS(n) = fast_sqrt_table[(FP_BITS(n) >> 8) & 0xFFFF] \| ((((FP_BITS(n) - 0x3F800000) >> 1) + 0x3F800000) & 0x7F800000)`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L286) **binary_expression** `(((FP_BITS(n) - 0x3F800000) >> 1) + 0x3F800000) & 0x7F800000`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L286) **binary_expression** `((FP_BITS(n) - 0x3F800000) >> 1) + 0x3F800000`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L286) **binary_expression** `(FP_BITS(n) - 0x3F800000) >> 1`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L286) **binary_expression** `(FP_BITS(n) >> 8) & 0xFFFF`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L286) **binary_expression** `FP_BITS(n) - 0x3F800000`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L286) **binary_expression** `FP_BITS(n) >> 8`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L286) **binary_expression** `fast_sqrt_table[(FP_BITS(n) >> 8) & 0xFFFF] \| ((((FP_BITS(n) - 0x3F800000) >> 1) + 0x3F800000) & 0x7F800000)`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L286) **call_expression** `FP_BITS(n)`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L288) **return_statement** `return n;`

## Global, member initializer and inline expression evidence
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L1) **unary_expression** `!defined(_DXMATRIXDECOMP_H__INCLUDED_)`

## Call-name cross-reference candidates
- [`D3DXMatrixCompX`](../../../symbols/ac.md#sym-acafc6c10350e9fd485c503d9fe09945165f14e3): [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L104), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L137)
- [`D3DXMatrixIdentity`](../../../symbols/3c.md#sym-3cc0174bbcd3452da521d34dadedd85701fac0af): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L122)
- [`D3DXMatrixRotationY`](../../../symbols/85.md#sym-85ea85ca4ea35a7c6a8c94fbce8c0c527cace533): [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L175)
- [`D3DXVECTOR3`](../../../symbols/e4.md#sym-e461270ea9c28dcf7b1678cafebe413972ea086e): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L93), [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L94), [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L95)
- [`D3DXVec3TransformCoord`](../../../symbols/dd.md#sym-dd068d78ad8c20d02997315585552bb0467d9c0c): [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L178)
- [`FP_BITS`](../../../symbols/f4.md#sym-f446d79d66e275982fff1db0c004d18bef3fb0e7): [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L283), [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L286)
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L129), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L130)
- [`SAFE_DELETE`](../../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L116), [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L117), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L153), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L154)
- [`SerialData`](../../../symbols/ab.md#sym-abd223f61236fe5868d1e1f17eaa4d413d592d7b): [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L139)
- [`acos`](../../../symbols/32.md#sym-328f0742cf74e8ffdb253376b1803615055e215b): [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L172), [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L183)
- [`fabs`](../../../symbols/19.md#sym-195db6c7707f62bc764ff27f358431900af97df5): [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L196)
- [`sqrt`](../../../symbols/72.md#sym-72f3153cdbbfbaaca9285b4d7d97df1c90194172): [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L169), [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L180)

## Lexical fallback (review macro or parser coverage)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L18) `void D3DXVec3Combine ( D3DXVECTOR3* pCOMBINE,`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L19) `const D3DXVECTOR3* V1, const float fScale1,`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L20) `const D3DXVECTOR3* v2, const float fScale2 );`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L22) `float D3DXMatrixDeterminantX ( const D3DXMATRIX* pM );`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L26) `DECOMP_SCALEX = 0,`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L27) `DECOMP_SCALEY = 1,`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L28) `DECOMP_SCALEZ = 2,`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L30) `DECOMP_SHEARXY = 3,`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L31) `DECOMP_SHEARXZ = 4,`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L32) `DECOMP_SHEARYZ = 5,`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L34) `DECOMP_ROTATEX = 6,`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L35) `DECOMP_ROTATEY = 7,`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L36) `DECOMP_ROTATEZ = 8,`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L38) `DECOMP_TRANSX = 9,`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L39) `DECOMP_TRANSY = 10,`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L40) `DECOMP_TRANSZ = 11,`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L42) `DECOMP_PERSPX = 12,`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L43) `DECOMP_PERSPY = 13,`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L44) `DECOMP_PERSPZ = 14,`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L45) `DECOMP_PERSPW = 15`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L100) `typedef DXAFFINEPARTS* LPDXAFFINEPARTS;`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L199) `D3DMATRIX& DxBillboardLookAt ( D3DXVECTOR3 *BillboardPos, D3DXMATRIX &matView );`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L200) `D3DMATRIX& DxBillboardLookAt ( D3DXVECTOR3 *BillboardPos, D3DXVECTOR3 *CarmeraPos, D3DXVECTOR3 *UpPos );`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L201) `D3DXMATRIX& DxBillboardLookAtHeight ( D3DXVECTOR3 *BillboardPos, D3DXMATRIX &matView );`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L202) `D3DMATRIX& DxBillboardLookAtGround ( D3DXVECTOR3 *BillboardPos, D3DXVECTOR3 *CarmeraPos );`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L203) `D3DMATRIX& DxBillboardLookAtDir ( D3DXVECTOR3 *BillboardPos, D3DXVECTOR3 *CarmeraPos );`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L204) `D3DMATRIX& DxBillboardLookAtDir ( const D3DXVECTOR3 *Dir );`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L205) `D3DMATRIX& DxBillboardLookAtDirXZ ( D3DXVECTOR3 *Dir );`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L206) `D3DXVECTOR3 DxSplit ( D3DXPLANE *vPlane, D3DXVECTOR3 *vPos1, D3DXVECTOR3 *vPos2 );`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L208) `DWORD VectortoRGBA( D3DXVECTOR3* v, FLOAT fHeight );`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L255) `void D3DXMatrixBillboard ( D3DXMATRIX& sOut, const D3DXVECTOR3 *Dir );`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h#L267) `void MakeFolder(const char *dir);`
