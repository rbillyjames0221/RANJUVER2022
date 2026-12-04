# RanSource/Lib_Engine/Meshs/DxReplaceContainer.h

Source: [RanSource/Lib_Engine/Meshs/DxReplaceContainer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h)

- Encoding: `cp949`; lines: 334
- Parsed function definitions: 11; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L2) `map` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L4) `string` — external/unresolved
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L5) `../DxEffect/DxEffectFrame.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxEffectFrame.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectFrame.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L7) `../DxEffect/DxStaticMesh.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxStaticMesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMesh.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L8) `../DxOctree/DxLandEff.h` — relative-casefold: [RanSource/Lib_Engine/DxOctree/DXLANDEFF.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L9) `../Meshs/DxFrameMesh.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxFrameMesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxFrameMesh.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L10) `../Meshs/DxAnimationManager.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxAnimationManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAnimationManager.h)

## Types, fields, declarations, enumerators and macros
- [L12–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L12-L105) **struct_specifier** `DXREPLACEPIECE`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L14) **field_declaration** `char* szFileName;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L16) **field_declaration** `D3DXVECTOR3 vMax;`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L17) **field_declaration** `D3DXVECTOR3 vMin;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L19) **field_declaration** `DxFrame* pFrameRoot;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L20) **field_declaration** `DxFrame* pAphaMapFrameHead;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L22) **field_declaration** `DxStaticMesh* m_pStaticMesh;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L24) **field_declaration** `DxAnimationMan* pAniManHead;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L25) **field_declaration** `BOOL bRendAni;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L27) **field_declaration** `PDXEFFECTBASE pEffectHead;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L28) **field_declaration** `PDXEFFECTBASE pGlobalEffectHead;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L31) **field_declaration** `DWORD m_dwNumLandEff;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L32) **field_declaration** `PLANDEFF m_pLandEffList;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L34) **field_declaration** `int nRefCount;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L36) **field_declaration** `DXREPLACEPIECE* pNext;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L57) **declaration** `~DXREPLACEPIECE ();`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L59) **field_declaration** `HRESULT Load ( const char* szFile, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L61) **field_declaration** `HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L62) **field_declaration** `HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L63) **field_declaration** `HRESULT InvalidateDeviceObjects ();`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L64) **field_declaration** `HRESULT DeleteDeviceObjects ();`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L74) **field_declaration** `HRESULT UpdateFrames ( DxFrame *pframeCur, D3DXMATRIX &matCur );`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L92) **field_declaration** `HRESULT SetCurTime ( float fCurTime );`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L93) **field_declaration** `HRESULT FrameMove ( float fTime, float fETime );`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L96) **field_declaration** `void DrawFrame ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice, float fAlpha );`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L97) **field_declaration** `void DrawAlpha ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice, float fAlpha );`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L98) **field_declaration** `HRESULT RenderAlpha ( LPDIRECT3DDEVICEQ pd3dDevice, BOOL bShadow, float fAlpha );`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L100) **field_declaration** `void AddLandEff ( PLANDEFF pLandEff );`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L103) **field_declaration** `HRESULT Render( LPDIRECT3DDEVICEQ pd3dDevice, D3DXMATRIX* pMatWorld, CLIPVOLUME* pCV, float fAlpha );`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L104) **field_declaration** `void Render_ALPHA( LPDIRECT3DDEVICEQ pd3dDevice, D3DXMATRIX* pMatWorld, CLIPVOLUME* pCV, float fAlpha );`
- [L107–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L107-L169) **struct_specifier** `DXPIECEOBJ`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L109) **field_declaration** `float fCurTime;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L110) **field_declaration** `char* szFileName;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L112) **field_declaration** `char* szFrameName;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L113) **field_declaration** `D3DXMATRIX matComb;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L115) **field_declaration** `DXREPLACEPIECE* pReplacePiece;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L117) **field_declaration** `D3DXVECTOR3 m_vCenter;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L118) **field_declaration** `float m_fLengthPOW2;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L120) **field_declaration** `float m_fAlpha;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L121) **field_declaration** `BOOL m_bAplhaBlend;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L123) **field_declaration** `VEC_DWORD m_vecPointIndex;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L125) **field_declaration** `DXPIECEOBJ* pNext;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L126) **field_declaration** `DXPIECEOBJ* pPickAlphaNext;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L134) **field_declaration** `void CheckPickAlpha( const D3DXVECTOR3& vMax, const D3DXVECTOR3& vMin, float fLength, float fElapsedTime );`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L136) **field_declaration** `void CheckPointLight();`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L137) **field_declaration** `void RenderPointLight( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L163) **field_declaration** `static DWORD m_dwVERSION;`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L166) **field_declaration** `DWORD GetSaveSetSize ();`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L167) **field_declaration** `void SaveSet ( CSerialFile &SFile );`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L168) **field_declaration** `void SaveFile ( CSerialFile &SFile );`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L170) **type_definition** `typedef DXPIECEOBJ* LPDXPIECEOBJ;`
- [L172–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L172-L206) **struct_specifier** `DXPIECEOBJNODE`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L174) **field_declaration** `DXPIECEOBJ* pPieceObj;`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L178) **field_declaration** `float fMaxX, fMaxY, fMaxZ;`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L179) **field_declaration** `D3DXVECTOR3 vMax;`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L183) **field_declaration** `float fMinX, fMinY, fMinZ;`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L184) **field_declaration** `D3DXVECTOR3 vMin;`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L187) **field_declaration** `DXPIECEOBJNODE *pLeftChild;`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L188) **field_declaration** `DXPIECEOBJNODE *pRightChild;`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L190) **field_declaration** `BOOL IsCollisionVolume ( CLIPVOLUME &cv );`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L207) **type_definition** `typedef DXPIECEOBJNODE* LPDXPIECEOBJNODE;`
- [L214–240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L214-L240) **class_specifier** `DxPieceQuickSort2`
- [L217–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L217-L221) **struct_specifier** `PIECEDISTANCE`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L219) **field_declaration** `float m_fDistance;`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L220) **field_declaration** `DXPIECEOBJ* m_pPiece;`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L222) **field_declaration** `PIECEDISTANCE* m_pArrayPiece;`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L223) **field_declaration** `DWORD m_dwArraySize;`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L224) **field_declaration** `DWORD m_dwPieceCount;`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L227) **field_declaration** `void SetArrayMaxSize( DWORD dwCount );`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L228) **field_declaration** `void Reset();`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L229) **field_declaration** `void InsertData( DXPIECEOBJ* pPiece, const D3DXVECTOR3& vFromPt );`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L230) **field_declaration** `void QuickSortProcess();`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L231) **field_declaration** `void RenderPickAlpha( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L234) **field_declaration** `void DxQuickSort( PIECEDISTANCE pArray[], int m, int n );`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L235) **field_declaration** `void Swap( PIECEDISTANCE& pData1, PIECEDISTANCE& pData2 );`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L238) **declaration** `DxPieceQuickSort2();`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L239) **declaration** `~DxPieceQuickSort2();`
- [L242–334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L242-L334) **class_specifier** `DxReplaceContainer`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L245) **type_definition** `typedef std::map<std::string,DXREPLACEPIECE*> REPLACEMAP;`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L246) **type_definition** `typedef REPLACEMAP::iterator REPLACEMAP_ITER;`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L249) **field_declaration** `LPDIRECT3DDEVICEQ m_pd3dDevice;`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L252) **field_declaration** `char szPiecePath[MAX_PATH];`
- [L255–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L255-L260) **enum_specifier** `EMREFLECTOPTION`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L257) **enumerator** `EM_NULL = 0`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L258) **enumerator** `EM_REFLECT = 1`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L259) **enumerator** `EM_REFLECT_OLD = 2`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L266) **field_declaration** `REPLACEMAP m_mapReplace;`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L269) **field_declaration** `DXREPLACEPIECE* FindPice ( const char *szFile );`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L272) **field_declaration** `DXREPLACEPIECE* LoadPiece ( const char *szFile );`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L273) **field_declaration** `void ReleasePiece ( char *szXFile );`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L276) **field_declaration** `HRESULT CleanUp ();`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L279) **field_declaration** `HRESULT OneTimeSceneInit ( char* szPath );`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L280) **field_declaration** `HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L281) **field_declaration** `HRESULT RestoreDeviceObjects ();`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L282) **field_declaration** `HRESULT InvalidateDeviceObjects ();`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L283) **field_declaration** `HRESULT DeleteDeviceObjects ();`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L284) **field_declaration** `HRESULT FinalCleanup ();`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L286) **field_declaration** `HRESULT FrameMove ( float fTime, float fETime );`
- [L291–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L291-L292) **field_declaration** `static void MakeAABBTree ( LPDXPIECEOBJ *ppArray, DWORD dwArraySize, LPDXPIECEOBJNODE &pTreeNode, const D3DXVECTOR3 vMax, const D3DXVECTOR3 vMin );`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L295) **field_declaration** `static void MakeAABBTree ( LPDXPIECEOBJNODE &pTreeHead, LPDXPIECEOBJ pListHead );`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L300) **field_declaration** `static float m_fTime, m_fElapsedTime;`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L301) **field_declaration** `static BOOL m_bRendAABBB;`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L302) **field_declaration** `static DWORD m_dwRendPiece;`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L303) **field_declaration** `static DXPIECEOBJ* m_pPickAlpha;`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L304) **field_declaration** `static DxPieceQuickSort2 m_sQuickSort;`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L309) **field_declaration** `static HRESULT SetTime ( float fTime, float fElapsedTime );`
- [L312–313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L312-L313) **field_declaration** `static HRESULT DrawRePlacePiece( LPDIRECT3DDEVICEQ pd3dDevice, DXPIECEOBJ *pObjList, DXPIECEOBJNODE *pObjTree, CLIPVOLUME *pCV, EMREFLECTOPTION emReflect, float fDisPOW2 );`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L316) **field_declaration** `static void DrawRePlacePiece( LPDIRECT3DDEVICEQ pd3dDevice, DXPIECEOBJNODE *pObjTree, CLIPVOLUME *pCV, EMREFLECTOPTION emReflect, float fDisPOW2 );`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L317) **field_declaration** `static void DrawRePlacePiece_ALPHA( LPDIRECT3DDEVICEQ pd3dDevice, DXPIECEOBJNODE *pObjTree, CLIPVOLUME *pCV, EMREFLECTOPTION emReflect );`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L318) **field_declaration** `static void DrawRePlacePiecePickAlpha( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L321–322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L321-L322) **field_declaration** `static HRESULT DrawRePlacePieceNode ( LPDIRECT3DDEVICEQ pd3dDevice, DXPIECEOBJNODE *pNode, CLIPVOLUME *pCV, EMREFLECTOPTION emReflect, float fDisPOW2 );`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L324) **field_declaration** `static void DrawRePlacePieceNode_ALPHA( LPDIRECT3DDEVICEQ pd3dDevice, DXPIECEOBJNODE *pNode, CLIPVOLUME *pCV, EMREFLECTOPTION emReflect );`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L327) **declaration** `DxReplaceContainer(void);`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L330) **declaration** `virtual ~DxReplaceContainer(void);`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L333) **field_declaration** `static DxReplaceContainer& GetInstance();`

## Function list
- [L39–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L39-L55) `DXREPLACEPIECE () : szFileName(NULL), vMax(0,0,0), vMin(0,0,0), pFrameRoot(NULL), pAphaMapFrameHead(NULL), m_pStaticMesh(NULL), pAniManHead(NULL), bRendAni(TRUE), pEffectHead(NULL), pGlobalEffectHead(NULL), m_dwNumLandEff(0), m_pLandEffList(NULL), nRefCount(0), pNext(NULL)` → [`DXREPLACEPIECE`](../../../symbols/8b.md#sym-8bce418f10a7892827f3cebf1974f76c51412d6c)
- [L66–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L66-L71) `HRESULT CleanUp ()` → [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059)
- [L77–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L77-L89) `HRESULT UpdateEffect ( float fTime, float fETime )` → [`UpdateEffect`](../../../symbols/a9.md#sym-a9960e326d81b8c90e6de20c171a3bd7f6b0265b)
- [L128–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L128-L132) `void SetPiece ( DXREPLACEPIECE* pPiece )` → [`SetPiece`](../../../symbols/55.md#sym-55fc0fd4486560dcb3cf80ca147f1f27157d690f)
- [L139–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L139-L151) `DXPIECEOBJ () : fCurTime(0.0f), szFileName(NULL), szFrameName(NULL), pReplacePiece(NULL), m_vCenter(0.f,0.f,0.f), m_fLengthPOW2(0.f), m_fAlpha(1.f), m_bAplhaBlend(FALSE), pNext(NULL), pPickAlphaNext(NULL)` → [`DXPIECEOBJ`](../../../symbols/17.md#sym-178946411c8a77e94004773125d3dcfc416b6874)
- [L153–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L153-L160) `~DXPIECEOBJ()` → [`~DXPIECEOBJ`](../../../symbols/a5.md#sym-a5c55e8c6051445db62af243cac7d48dad14573e)
- [L192–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L192-L199) `DXPIECEOBJNODE () : pPieceObj(NULL), vMax(0,0,0), vMin(0,0,0), pLeftChild(NULL), pRightChild(NULL)` → [`DXPIECEOBJNODE`](../../../symbols/61.md#sym-61b289e43818c4dd9cc46d11d2cb7a3f5105a36a)
- [L201–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L201-L205) `~DXPIECEOBJNODE ()` → [`~DXPIECEOBJNODE`](../../../symbols/b9.md#sym-b9aa9f947a97cba4228445f7eb44f7cdc22289d4)
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L263) `char* GetPath ()` → [`GetPath`](../../../symbols/24.md#sym-241f3f5263723308529730fbb2229f7d5728b040)
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L307) `static BOOL IsRendAABB ()` → [`IsRendAABB`](../../../symbols/31.md#sym-319f67a825c8e30c72871bcf542540e41abad425)
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L308) `static void SetRendAABB ( BOOL bRend )` → [`SetRendAABB`](../../../symbols/2f.md#sym-2fd4f04408c0ecb9a4d231e9dc500654cbf0b913)

### DXREPLACEPIECE — [L39–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L39-L55)

`DXREPLACEPIECE () : szFileName(NULL), vMax(0,0,0), vMin(0,0,0), pFrameRoot(NULL), pAphaMapFrameHead(NULL), m_pStaticMesh(NULL), pAniManHead(NULL), bRendAni(TRUE), pEffectHead(NULL), pGlobalEffectHead(NULL), m_dwNumLandEff(0), m_pLandEffList(NULL), nRefCount(0), pNext(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CleanUp — [L66–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L66-L71)

`HRESULT CleanUp ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L68) **call_expression** `InvalidateDeviceObjects ()`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L69) **call_expression** `DeleteDeviceObjects ()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L70) **return_statement** `return S_OK;`

### UpdateEffect — [L77–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L77-L89)

`HRESULT UpdateEffect ( float fTime, float fETime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L79) **init_declarator** `hr=S_OK`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L81) **init_declarator** `pEffCur = pGlobalEffectHead`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L82) **assignment_expression** `pEffCur = pEffCur->pEffectNext`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L82) **for_statement** `for ( ; pEffCur; pEffCur = pEffCur->pEffectNext )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L84) **assignment_expression** `hr = pEffCur->FrameMove ( fTime, fETime )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L84) **call_expression** `pEffCur->FrameMove ( fTime, fETime )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L85) **call_expression** `FAILED(hr)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L85) **if_statement** `if ( FAILED(hr) )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L85) **return_statement** `return hr;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L88) **return_statement** `return S_OK;`

### SetPiece — [L128–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L128-L132)

`void SetPiece ( DXREPLACEPIECE* pPiece )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L130) **assignment_expression** `szFileName = pPiece->szFileName`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L131) **assignment_expression** `pReplacePiece = pPiece`

### DXPIECEOBJ — [L139–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L139-L151)

`DXPIECEOBJ () : fCurTime(0.0f), szFileName(NULL), szFrameName(NULL), pReplacePiece(NULL), m_vCenter(0.f,0.f,0.f), m_fLengthPOW2(0.f), m_fAlpha(1.f), m_bAplhaBlend(FALSE), pNext(NULL), pPickAlphaNext(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~DXPIECEOBJ — [L153–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L153-L160)

`~DXPIECEOBJ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L157) **call_expression** `SAFE_DELETE_ARRAY(szFrameName)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L158) **call_expression** `SAFE_DELETE(pNext)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L159) **assignment_expression** `pPickAlphaNext = NULL`

### DXPIECEOBJNODE — [L192–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L192-L199)

`DXPIECEOBJNODE () : pPieceObj(NULL), vMax(0,0,0), vMin(0,0,0), pLeftChild(NULL), pRightChild(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~DXPIECEOBJNODE — [L201–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L201-L205)

`~DXPIECEOBJNODE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L203) **call_expression** `SAFE_DELETE(pLeftChild)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L204) **call_expression** `SAFE_DELETE(pRightChild)`

### GetPath — [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L263)

`char* GetPath ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L263) **return_statement** `return szPiecePath;`

### IsRendAABB — [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L307)

`static BOOL IsRendAABB ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L307) **return_statement** `return m_bRendAABBB;`

### SetRendAABB — [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L308)

`static void SetRendAABB ( BOOL bRend )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L308) **assignment_expression** `m_bRendAABBB = bRend`

## Call-name cross-reference candidates
- [`DeleteDeviceObjects`](../../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L69)
- [`FAILED`](../../../symbols/8d.md#sym-8d33f3064fd0cf2aaa41f82a9b338d50cbbafde5): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L85)
- [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L84)
- [`InvalidateDeviceObjects`](../../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L68)
- [`SAFE_DELETE`](../../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L158), [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L203), [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L204)
- [`SAFE_DELETE_ARRAY`](../../../symbols/28.md#sym-286ad9bf6f23a6016914363c7f6478364ab875e9): [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L157)

## Lexical fallback (review macro or parser coverage)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L14) `char* szFileName;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L19) `DxFrame* pFrameRoot;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L20) `DxFrame* pAphaMapFrameHead;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L22) `DxStaticMesh* m_pStaticMesh;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L24) `DxAnimationMan* pAniManHead;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L36) `DXREPLACEPIECE* pNext;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L59) `HRESULT Load ( const char* szFile, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L74) `HRESULT UpdateFrames ( DxFrame *pframeCur, D3DXMATRIX &matCur );`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L96) `void DrawFrame ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice, float fAlpha );`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L97) `void DrawAlpha ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice, float fAlpha );`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L103) `HRESULT Render( LPDIRECT3DDEVICEQ pd3dDevice, D3DXMATRIX* pMatWorld, CLIPVOLUME* pCV, float fAlpha );`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L104) `void Render_ALPHA( LPDIRECT3DDEVICEQ pd3dDevice, D3DXMATRIX* pMatWorld, CLIPVOLUME* pCV, float fAlpha );`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L110) `char* szFileName;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L112) `char* szFrameName;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L115) `DXREPLACEPIECE* pReplacePiece;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L125) `DXPIECEOBJ* pNext;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L126) `DXPIECEOBJ* pPickAlphaNext;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L128) `void SetPiece ( DXREPLACEPIECE* pPiece )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L170) `typedef DXPIECEOBJ* LPDXPIECEOBJ;`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L174) `DXPIECEOBJ* pPieceObj;`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L187) `DXPIECEOBJNODE *pLeftChild;`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L188) `DXPIECEOBJNODE *pRightChild;`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L207) `typedef DXPIECEOBJNODE* LPDXPIECEOBJNODE;`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L220) `DXPIECEOBJ* m_pPiece;`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L222) `PIECEDISTANCE* m_pArrayPiece;`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L229) `void InsertData( DXPIECEOBJ* pPiece, const D3DXVECTOR3& vFromPt );`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L245) `typedef std::map<std::string,DXREPLACEPIECE*> REPLACEMAP;`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L257) `EM_NULL = 0,`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L258) `EM_REFLECT = 1,`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L259) `EM_REFLECT_OLD = 2,`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L269) `DXREPLACEPIECE* FindPice ( const char *szFile );`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L272) `DXREPLACEPIECE* LoadPiece ( const char *szFile );`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L273) `void ReleasePiece ( char *szXFile );`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L279) `HRESULT OneTimeSceneInit ( char* szPath );`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L291) `static void MakeAABBTree ( LPDXPIECEOBJ *ppArray, DWORD dwArraySize, LPDXPIECEOBJNODE &pTreeNode,`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L303) `static DXPIECEOBJ* m_pPickAlpha;`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L312) `static HRESULT DrawRePlacePiece( LPDIRECT3DDEVICEQ pd3dDevice, DXPIECEOBJ *pObjList, DXPIECEOBJNODE *pObjTree,`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L313) `CLIPVOLUME *pCV, EMREFLECTOPTION emReflect, float fDisPOW2 );`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L316) `static void DrawRePlacePiece( LPDIRECT3DDEVICEQ pd3dDevice, DXPIECEOBJNODE *pObjTree, CLIPVOLUME *pCV, EMREFLECTOPTION emReflect, float fDisPOW2 );`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L317) `static void DrawRePlacePiece_ALPHA( LPDIRECT3DDEVICEQ pd3dDevice, DXPIECEOBJNODE *pObjTree, CLIPVOLUME *pCV, EMREFLECTOPTION emReflect );`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L321) `static HRESULT DrawRePlacePieceNode ( LPDIRECT3DDEVICEQ pd3dDevice, DXPIECEOBJNODE *pNode,`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L322) `CLIPVOLUME *pCV, EMREFLECTOPTION emReflect, float fDisPOW2 );`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h#L324) `static void DrawRePlacePieceNode_ALPHA( LPDIRECT3DDEVICEQ pd3dDevice, DXPIECEOBJNODE *pNode, CLIPVOLUME *pCV, EMREFLECTOPTION emReflect );`
