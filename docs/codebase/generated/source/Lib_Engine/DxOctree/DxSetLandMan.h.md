# RanSource/Lib_Engine/DxOctree/DxSetLandMan.h

Source: [RanSource/Lib_Engine/DxOctree/DxSetLandMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h)

- Encoding: `utf-8-sig`; lines: 154
- Parsed function definitions: 21; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L7) `./DxLandDef.h` — relative-exact: [RanSource/Lib_Engine/DxOctree/DxLandDef.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxLandDef.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L9) `./DxLandEff.h` — relative-casefold: [RanSource/Lib_Engine/DxOctree/DXLANDEFF.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L10) `./DxLandGateMan.h` — relative-exact: [RanSource/Lib_Engine/DxOctree/DxLandGateMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxLandGateMan.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L11) `./DxLandSkinObj.h` — relative-casefold: [RanSource/Lib_Engine/DxOctree/DXLANDSKINOBJ.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDSKINOBJ.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L12) `./CollisionMap.h` — relative-exact: [RanSource/Lib_Engine/DxOctree/CollisionMap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/CollisionMap.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L13) `../DxCommon/DxCamAniMan.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxCamAniMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxCamAniMan.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L15) `../DxCommon/DxFogMan.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxFogMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxFogMan.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L16) `../DxCommon/DxLightMan.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxLightMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxLightMan.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L17) `../DxCommon/DxSkyMan.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxSkyMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyMan.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L18) `../DxCommon/DxWeatherMan.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxWeatherMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L19) `../DxEffect/DxPieceManager.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxPieceManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPieceManager.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L20) `../DxSound/BgmSoundData.h` — relative-exact: [RanSource/Lib_Engine/DxSound/BgmSoundData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSoundData.h)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L21) `../DxSound/StaticSoundMan.h` — relative-exact: [RanSource/Lib_Engine/DxSound/StaticSoundMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h)
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L22) `../Meshs/DxFrameMesh.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxFrameMesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxFrameMesh.h)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L23) `../NaviMesh/NavigationMesh.h` — relative-casefold: [RanSource/Lib_Engine/NaviMesh/navigationmesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L2-L3) **preproc_def** `#define DXSETLANDMAN_H_`
- [L25–152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L25-L152) **class_specifier** `DxSetLandMan`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L28) **field_declaration** `const static DWORD VERSION;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L31) **field_declaration** `SNATIVEID m_MapID;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L32) **field_declaration** `char m_szMapName[MAXLANDNAME];`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L34) **field_declaration** `DxFrameMesh m_FrameMesh;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L36) **field_declaration** `LPDXFRAME m_pNaviFrame;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L37) **field_declaration** `NavigationMesh m_NaviMesh;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L39) **field_declaration** `CStaticSoundMan m_StaticSoundMan;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L41) **field_declaration** `DWORD m_dwNumLandEff;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L42) **field_declaration** `PLANDEFF m_pLandEffList;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L43) **field_declaration** `OBJAABBNode* m_pLandEffTree;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L45) **field_declaration** `DWORD m_dwNumLandSkinObj;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L46) **field_declaration** `PLANDSKINOBJ m_pLandSkinObjList;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L47) **field_declaration** `OBJAABBNode* m_pLandSkinObjTree;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L49) **field_declaration** `DxLightMan m_LightMan;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L50) **field_declaration** `DxWeatherMan m_WeatherMan;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L51) **field_declaration** `DxCamAniMan m_CameraAniMan;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L52) **field_declaration** `DxLandGateMan m_LandGateMan;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L54) **field_declaration** `CCollisionMap m_CollisionMap;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L56) **field_declaration** `FOG_PROPERTY m_FOG_PROPERTY;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L57) **field_declaration** `SKY_PROPERTY m_SKY_PROPERTY;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L58) **field_declaration** `SBGMDATA m_BGMDATA;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L60) **field_declaration** `DxPieceManager m_PieceManager;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L63) **field_declaration** `void SetFogProperty ( FOG_PROPERTY& Property );`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L66) **field_declaration** `void SetSkyProperty ( SKY_PROPERTY& Property );`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L70) **field_declaration** `void SetNaviFrame ( DxFrame *pNaviMesh );`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L73) **field_declaration** `BOOL CreateNaviMesh ( LPDIRECT3DDEVICE9 pd3dDevice );`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L76) **field_declaration** `void Clone_MouseShift( LPDIRECT3DDEVICEQ pd3dDevice, LPD3DXMATRIX& pMatrix );`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L77) **field_declaration** `void SetObjRotate90();`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L100) **field_declaration** `void AddLandEff ( PLANDEFF pLandEff );`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L101) **field_declaration** `void DelLandEff ( PLANDEFF pLandEff );`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L102) **field_declaration** `PLANDEFF FindLandEff( char* szName );`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L103) **field_declaration** `PLANDEFF FindLandEff( D3DXVECTOR3& vCenter, D3DXVECTOR3& vTarget );`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L104) **field_declaration** `void ReverseListLandEff();`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L106) **field_declaration** `void BuildSingleEffTree ();`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L112) **field_declaration** `void AddLandSkinObj ( PLANDSKINOBJ pLandSkinObj );`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L113) **field_declaration** `void DelLandSkinObj ( PLANDSKINOBJ pLandSkinObj );`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L114) **field_declaration** `PLANDSKINOBJ FindLandSkinObj ( char* szName );`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L116) **field_declaration** `void BuildSkinObjTree ();`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L119) **field_declaration** `HRESULT ActiveMap ();`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L122) **field_declaration** `HRESULT OneTimeSceneInit();`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L123) **field_declaration** `HRESULT InitDeviceObjects(LPDIRECT3DDEVICEQ pd3dDevice);`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L124) **field_declaration** `HRESULT RestoreDeviceObjects(LPDIRECT3DDEVICEQ pd3dDevice);`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L125) **field_declaration** `HRESULT InvalidateDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L126) **field_declaration** `HRESULT DeleteDeviceObjects();`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L127) **field_declaration** `HRESULT FinalCleanup();`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L141) **field_declaration** `HRESULT FrameMove ( float fTime, float fElapsedTime );`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L142) **field_declaration** `HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L143) **field_declaration** `HRESULT Render_EFF ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L146) **field_declaration** `void LoadSet ( LPDIRECT3DDEVICEQ pd3dDevice, const char *pFileName );`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L147) **field_declaration** `void SaveSet ( LPDIRECT3DDEVICEQ pd3dDevice, const char *pFileName );`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L150) **declaration** `DxSetLandMan(void);`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L151) **declaration** `~DxSetLandMan(void);`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L1) `#ifndef DXSETLANDMAN_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L2) `#define DXSETLANDMAN_H_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L4) `#if _MSC_VER > 1000`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L6) `#endif`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L154) `#endif`

## Function list
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L64) `FOG_PROPERTY& GetFogProperty ()` → [`GetFogProperty`](../../../symbols/3d.md#sym-3d17b6a23c928ef24f14a454dd816da0cc2192f4)
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L67) `SKY_PROPERTY& GetSkyProperty ()` → [`GetSkyProperty`](../../../symbols/ed.md#sym-eda1511a498d8f912fd498c97f0ff0053d0ccd0f)
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L71) `void GetNaviFrame ( DxFrame **pNaviMesh )` → [`GetNaviFrame`](../../../symbols/52.md#sym-52f017b04c844d16312361298c9daada3262efd3)
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L80) `SNATIVEID GetMapID ()` → [`GetMapID`](../../../symbols/d2.md#sym-d2f6b451f16b5a82d04e31df3ac74fe845b52bd2)
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L81) `char* GetMapName ()` → [`GetMapName`](../../../symbols/3a.md#sym-3ad954cd1abc95e3e49b359148bc0332d0a08b31)
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L82) `DxFrameMesh* GetFrameMesh ()` → [`GetFrameMesh`](../../../symbols/a8.md#sym-a8d03ac7901ccfcd37d7c401536c3455973b1db0)
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L83) `CStaticSoundMan* GetStaticSoundMan()` → [`GetStaticSoundMan`](../../../symbols/2e.md#sym-2e12e30ff3fdf9d11073f7177917a7afc53ddf98)
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L84) `DxLightMan* GetLightMan ()` → [`GetLightMan`](../../../symbols/a7.md#sym-a7dadbf6c99e28dc2f62dcdacb9d71a0997daba7)
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L85) `DxWeatherMan* GetWeatherMan ()` → [`GetWeatherMan`](../../../symbols/46.md#sym-4665b743e49e297c1b1bd3186735e7ec8078eea8)
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L86) `DxCamAniMan* GetCameraAniMan ()` → [`GetCameraAniMan`](../../../symbols/98.md#sym-9897e212de5f6256e60d6503fa7d71695745fcd2)
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L87) `DxLandGateMan* GetLandGateMan ()` → [`GetLandGateMan`](../../../symbols/fd.md#sym-fdd6e703bb6e93734c3241321b2a0a29b6493187)
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L88) `NavigationMesh* GetNaviMesh ()` → [`GetNaviMesh`](../../../symbols/6a.md#sym-6a09ce53345c36262de464c385f9d96d87fe597b)
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L89) `CCollisionMap* GetCollisionMap ()` → [`GetCollisionMap`](../../../symbols/2e.md#sym-2e929e5fbc29767dcf0bbb49796239cf985bb075)
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L90) `SBGMDATA* GetBGMDATA ()` → [`GetBGMDATA`](../../../symbols/dc.md#sym-dc4196d5c3e1e4ef1e8df5f8acd1c7b67f4561ef)
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L91) `DxPieceManager* GetPieceManager()` → [`GetPieceManager`](../../../symbols/c4.md#sym-c4c4d91bd583096537695750819889890af5f917)
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L94) `void SetMapID ( SNATIVEID &MapID )` → [`SetMapID`](../../../symbols/45.md#sym-45420af4f54c74ecf15caae7da586570241b3858)
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L97) `DWORD GetNumLandEff ()` → [`GetNumLandEff`](../../../symbols/1f.md#sym-1f5f168ad056536f7c15d5eb0815dd59e158a850)
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L98) `PLANDEFF GetLandEffList ()` → [`GetLandEffList`](../../../symbols/81.md#sym-811eb2cc42350b667620ca3bf9aa71329ac1a357)
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L109) `DWORD GetNumSkinObj ()` → [`GetNumSkinObj`](../../../symbols/7a.md#sym-7a97da179d435104c3cb8fb43b33a3383b471178)
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L110) `PLANDSKINOBJ GetLandSkinObjList ()` → [`GetLandSkinObjList`](../../../symbols/b3.md#sym-b39c1d522202e3ad895acab896dfdb16740679c4)
- [L129–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L129-L138) `virtual HRESULT CleanUp( LPDIRECT3DDEVICEQ pd3dDevice )` → [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059)

### GetFogProperty — [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L64)

`FOG_PROPERTY& GetFogProperty ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L64) **return_statement** `return m_FOG_PROPERTY;`

### GetSkyProperty — [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L67)

`SKY_PROPERTY& GetSkyProperty ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L67) **return_statement** `return m_SKY_PROPERTY;`

### GetNaviFrame — [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L71)

`void GetNaviFrame ( DxFrame **pNaviMesh )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L71) **assignment_expression** `*pNaviMesh = m_pNaviFrame`

### GetMapID — [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L80)

`SNATIVEID GetMapID ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L80) **return_statement** `return m_MapID;`

### GetMapName — [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L81)

`char* GetMapName ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L81) **return_statement** `return m_szMapName;`

### GetFrameMesh — [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L82)

`DxFrameMesh* GetFrameMesh ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L82) **return_statement** `return &m_FrameMesh;`

### GetStaticSoundMan — [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L83)

`CStaticSoundMan* GetStaticSoundMan()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L83) **return_statement** `return &m_StaticSoundMan;`

### GetLightMan — [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L84)

`DxLightMan* GetLightMan ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L84) **return_statement** `return &m_LightMan;`

### GetWeatherMan — [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L85)

`DxWeatherMan* GetWeatherMan ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L85) **return_statement** `return &m_WeatherMan;`

### GetCameraAniMan — [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L86)

`DxCamAniMan* GetCameraAniMan ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L86) **return_statement** `return &m_CameraAniMan;`

### GetLandGateMan — [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L87)

`DxLandGateMan* GetLandGateMan ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L87) **return_statement** `return &m_LandGateMan;`

### GetNaviMesh — [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L88)

`NavigationMesh* GetNaviMesh ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L88) **return_statement** `return &m_NaviMesh;`

### GetCollisionMap — [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L89)

`CCollisionMap* GetCollisionMap ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L89) **return_statement** `return &m_CollisionMap;`

### GetBGMDATA — [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L90)

`SBGMDATA* GetBGMDATA ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L90) **return_statement** `return &m_BGMDATA;`

### GetPieceManager — [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L91)

`DxPieceManager* GetPieceManager()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L91) **return_statement** `return &m_PieceManager;`

### SetMapID — [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L94)

`void SetMapID ( SNATIVEID &MapID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L94) **assignment_expression** `m_MapID = MapID`

### GetNumLandEff — [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L97)

`DWORD GetNumLandEff ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L97) **return_statement** `return m_dwNumLandEff;`

### GetLandEffList — [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L98)

`PLANDEFF GetLandEffList ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L98) **return_statement** `return m_pLandEffList;`

### GetNumSkinObj — [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L109)

`DWORD GetNumSkinObj ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L109) **return_statement** `return m_dwNumLandSkinObj;`

### GetLandSkinObjList — [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L110)

`PLANDSKINOBJ GetLandSkinObjList ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L110) **return_statement** `return m_pLandSkinObjList;`

### CleanUp — [L129–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L129-L138)

`virtual HRESULT CleanUp( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L131) **call_expression** `InvalidateDeviceObjects( pd3dDevice )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L133) **call_expression** `DeleteDeviceObjects()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L135) **call_expression** `FinalCleanup()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L137) **return_statement** `return S_OK;`

## Global, member initializer and inline expression evidence
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L4) **binary_expression** `_MSC_VER > 1000`

## Call-name cross-reference candidates
- [`DeleteDeviceObjects`](../../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3): [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L133)
- [`FinalCleanup`](../../../symbols/a7.md#sym-a70186f56dd80771bc3b0d935330ea616b994003): [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L135)
- [`InvalidateDeviceObjects`](../../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb): [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L131)

## Lexical fallback (review macro or parser coverage)
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L43) `OBJAABBNode* m_pLandEffTree;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L47) `OBJAABBNode* m_pLandSkinObjTree;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L70) `void SetNaviFrame ( DxFrame *pNaviMesh );`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L102) `PLANDEFF FindLandEff( char* szName );`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L114) `PLANDSKINOBJ FindLandSkinObj ( char* szName );`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L146) `void LoadSet ( LPDIRECT3DDEVICEQ pd3dDevice, const char *pFileName );`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h#L147) `void SaveSet ( LPDIRECT3DDEVICEQ pd3dDevice, const char *pFileName );`
