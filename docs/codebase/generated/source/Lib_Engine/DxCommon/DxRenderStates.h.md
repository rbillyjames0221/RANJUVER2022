# RanSource/Lib_Engine/DxCommon/DxRenderStates.h

Source: [RanSource/Lib_Engine/DxCommon/DxRenderStates.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h)

- Encoding: `cp949`; lines: 132
- Parsed function definitions: 2; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L2-L3) **preproc_def** `#define DXLANDSTATES_H_`
- [L17–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L17-L130) **class_specifier** `DxRenderStates`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L21) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pSavedAlphaMapRS;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L22) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pDrawAlphaMapRS;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L25) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pONSavedAlphaMapRS;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L26) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pONDrawAlphaMapRS;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L29) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pONSavedSoftAlphaSB;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L30) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pONDrawSoftAlphaSB;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L33) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pSavedUIMapRS;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L34) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pDrawUIMapRS;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L37) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pSavedMake3DMapRS;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L38) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pDrawMake3DMapRS;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L41) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pSavedRender3DMapRS;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L42) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pDrawRender3DMapRS;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L45) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pSavedRenderMiniMapRS;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L46) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pDrawRenderMiniMapRS;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L49) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pSavedAlpha1LandRS;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L50) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pDrawAlpha1LandRS;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L53) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pSavedAlpha2LandRS;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L54) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pDrawAlpha2LandRS;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L57) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pSavedAlpha3LandRS;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L58) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pDrawAlpha3LandRS;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L61) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pSavedAlphaVisibleOff;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L62) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pDrawAlphaVisibleOff;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L65) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pSavedShadowSB;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L66) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pDrawShadowSB;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L69) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pSavedShadowColorSB;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L70) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pDrawShadowColorSB;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L73) **field_declaration** `void SetAlphaMap ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L74) **field_declaration** `void ReSetAlphaMap ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L76) **field_declaration** `void SetOnAlphaMap ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L77) **field_declaration** `void ReSetOnAlphaMap ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L79) **field_declaration** `void SetOnSoftAlphaMap ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L80) **field_declaration** `void ReSetOnSoftAlphaMap ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L82) **field_declaration** `void SetUIMap( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L83) **field_declaration** `void ReSetUIMap( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L85) **field_declaration** `void SetMake3DMap( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L86) **field_declaration** `void ReSetMake3DMap( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L88) **field_declaration** `void SetRender3DMap( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L89) **field_declaration** `void ReSetRender3DMap( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L91) **field_declaration** `void SetRenderMiniMap( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L92) **field_declaration** `void ReSetRenderMiniMap( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L94) **field_declaration** `void SetAlphaLand ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L95) **field_declaration** `void ReSetAlphaLand ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L97) **field_declaration** `void SetAlphaNoZWriLand ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L98) **field_declaration** `void ReSetAlphaNoZWriLand ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L100) **field_declaration** `void SetAlphaNoTestLand ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L101) **field_declaration** `void ReSetAlphaNoTestLand ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L103) **field_declaration** `void SetAlphaVisibleOff ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L104) **field_declaration** `void ReSetAlphaVisibleOff ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L106) **field_declaration** `void SetShadow ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L107) **field_declaration** `void ReSetShadow ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L109) **field_declaration** `void SetShadowColor ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L110) **field_declaration** `void ReSetShadowColor ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L116) **field_declaration** `void SAFE_RELEASE_BLOCK( LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DSTATEBLOCK9 pBLOCK );`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L119) **field_declaration** `virtual HRESULT RestoreDeviceObjects(LPDIRECT3DDEVICEQ pd3dDevice);`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L120) **field_declaration** `virtual HRESULT InvalidateDeviceObjects(LPDIRECT3DDEVICEQ pd3dDevice);`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L123) **declaration** `DxRenderStates(void);`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L126) **declaration** `~DxRenderStates(void);`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L129) **field_declaration** `static DxRenderStates& GetInstance();`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L1) `#ifndef DXLANDSTATES_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L2) `#define DXLANDSTATES_H_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L4) `#if _MSC_VER > 1000`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L6) `#endif`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L132) `#endif`

## Function list
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L112) `void SetOnAlphaApply( LPDIRECT3DDEVICEQ pd3dDevice )` → [`SetOnAlphaApply`](../../../symbols/26.md#sym-265b74c700fd2fb0912b3618705b45f1beb269fc)
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L113) `void SetOnSoftAlphaApply( LPDIRECT3DDEVICEQ pd3dDevice )` → [`SetOnSoftAlphaApply`](../../../symbols/98.md#sym-9851c8f8fbf2f8f9f46ef6fdfc54dc0665f32567)

### SetOnAlphaApply — [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L112)

`void SetOnAlphaApply( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L112) **call_expression** `m_pONDrawAlphaMapRS->Apply()`

### SetOnSoftAlphaApply — [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L113)

`void SetOnSoftAlphaApply( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L113) **call_expression** `m_pONDrawSoftAlphaSB->Apply()`

## Global, member initializer and inline expression evidence
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L4) **binary_expression** `_MSC_VER > 1000`

## Call-name cross-reference candidates
- [`Apply`](../../../symbols/cf.md#sym-cfea419c3b4e8b02ee586e70a28bf846e44cdda4): [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L112), [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h#L113)
