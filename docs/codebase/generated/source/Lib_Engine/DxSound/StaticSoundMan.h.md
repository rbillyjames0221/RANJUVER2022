# RanSource/Lib_Engine/DxSound/StaticSoundMan.h

Source: [RanSource/Lib_Engine/DxSound/StaticSoundMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h)

- Encoding: `cp949`; lines: 147
- Parsed function definitions: 5; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L23) `SuperSound.h` — relative-exact: [RanSource/Lib_Engine/DxSound/SuperSound.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/SuperSound.h)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L25) `Collision.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/Collision.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/Collision.h)

## Types, fields, declarations, enumerators and macros
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L22-L23) **preproc_def** `#define __C_STATICSOUNDMAN__`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L30) **class_specifier** `CSerialFile`
- [L36–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L36-L70) **struct_specifier** `SVecSound`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L38) **field_declaration** `static WORD m_VecSoundVER;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L39) **field_declaration** `WORD m_FramePos;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L41) **field_declaration** `char m_szSoundName[256];`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L43) **field_declaration** `D3DXMATRIX m_matWorld;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L44) **field_declaration** `float m_MinRange;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L45) **field_declaration** `float m_MaxRange;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L46) **field_declaration** `float m_CurrentTime;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L47) **field_declaration** `float m_LoopTime;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L49) **field_declaration** `float m_FadeOutRange;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L51) **field_declaration** `SVecSound *m_pNext;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L54) **declaration** `SVecSound();`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L55) **declaration** `SVecSound(const SVecSound& rValue);`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L56) **declaration** `virtual ~SVecSound();`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L58) **field_declaration** `SVecSound& operator= ( const SVecSound& rValue );`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L61) **field_declaration** `virtual void GetAABBSize ( D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin );`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L62) **field_declaration** `virtual BOOL IsDetectDivision ( D3DXVECTOR3 &vDivMax, D3DXVECTOR3 &vDivMin );`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L63) **field_declaration** `virtual OBJAABB* GetNext ();`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L65) **field_declaration** `virtual bool Play ();`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L68) **field_declaration** `BOOL SaveSet ( CSerialFile &SFile );`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L69) **field_declaration** `BOOL LoadSet ( CSerialFile &SFile, WORD VecSoundVer, WORD SoundVer );`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L71) **type_definition** `typedef SVecSound *PSVECSOUND;`
- [L74–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L74-L145) **class_specifier** `CStaticSoundMan`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L77) **type_definition** `typedef CStaticSoundMan *LPCSTATICSOUNDMAN;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L80) **field_declaration** `static WORD m_StaticSoundManVER;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L83) **field_declaration** `SVecSound* m_pVecSoundHead;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L84) **field_declaration** `OBJAABBNode*m_pVecSoundTree;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L85) **field_declaration** `WORD m_VecSoundCount;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L87) **field_declaration** `SVecSound* m_pVecSoundNew[256];`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L88) **field_declaration** `WORD m_VecSoundNewCount;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L89) **field_declaration** `SVecSound* m_pVecSoundOld[256];`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L90) **field_declaration** `WORD m_VecSoundOldCount;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L92) **field_declaration** `WORD m_FramePos;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L95) **field_declaration** `BOOL m_bRenderRange;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L96) **field_declaration** `BOOL m_bEnableSound;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L99) **field_declaration** `float m_fFadeRatio;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L100) **field_declaration** `BOOL m_bDSPName;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L103) **declaration** `CStaticSoundMan ();`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L104) **declaration** `virtual ~CStaticSoundMan();`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L107) **field_declaration** `HRESULT OneTimeSceneInit();`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L108) **field_declaration** `HRESULT FinalCleanup();`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L110) **field_declaration** `void FrameMove ( D3DXVECTOR3 ListenerPos, float fElapsedTime );`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L111) **field_declaration** `void Render ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L113) **field_declaration** `BOOL Import ( LPCSTATICSOUNDMAN& rpStaticSoundMan );`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L116) **field_declaration** `void FindSoundToPlay ( POBJAABBNODE pTreeRoot, D3DXVECTOR3 &ListenerPos, float &fElapsedTime );`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L117) **field_declaration** `void PlaySound ( SVecSound* pVecSound, D3DXVECTOR3& ListenerPos, float& fElapsedTime );`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L118) **field_declaration** `void PlayLoopSound ( SVecSound* pVecSound, D3DXVECTOR3& ListenerPos );`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L119) **field_declaration** `void PlayTimeSound ( SVecSound* pVecSound, D3DXVECTOR3& ListenerPos, float& fElapsedTime );`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L120) **field_declaration** `void CtrlDSBuffer ( SVecSound* pVecSound, D3DXVECTOR3& ListenerPos );`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L121) **field_declaration** `void CtrlDSFade ( SVecSound* pVecSound, D3DXVECTOR3& ListenerPos );`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L123) **field_declaration** `void FindSoundToStop ();`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L127) **field_declaration** `void EnableSound ( BOOL bEnableSound );`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L128) **field_declaration** `void Clone_MouseShift( LPD3DXMATRIX& pMatrix );`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L129) **field_declaration** `void SetObjRotate90();`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L132) **field_declaration** `BOOL AddVecSound ( SVecSound *pVecSound );`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L133) **field_declaration** `BOOL DelVecSound ( char *szSoundName );`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L134) **field_declaration** `SVecSound* GetVecSound ( const char *szSoundName );`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L143) **field_declaration** `BOOL SaveSet ( CSerialFile &SFile );`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L144) **field_declaration** `BOOL LoadSet ( CSerialFile &SFile );`

## Conditional compilation and directives
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L21) `#ifndef __C_STATICSOUNDMAN__`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L22) `#define __C_STATICSOUNDMAN__`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L147) `#endif`

## Function list
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L126) `void EnableRenderRange ( BOOL bRenderRange )` → [`EnableRenderRange`](../../../symbols/0d.md#sym-0db3bb7ed7a8f2c14bc20ac9c43317a050195af6)
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L136) `POBJAABBNODE &GetOBJAABBNode()` → [`GetOBJAABBNode`](../../../symbols/c2.md#sym-c2a0f9b96b97982435d051852d7d5f62973d239a)
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L137) `SVecSound *GetVecSoundHead()` → [`GetVecSoundHead`](../../../symbols/8d.md#sym-8df7b90fc3bb8ca61eec14fff9e1044204dca3d1)
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L138) `WORD GetCount()` → [`GetCount`](../../../symbols/81.md#sym-815299f7f5ebb4caa67d646212dcf8f0612c1862)
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L140) `void SetDSPName( BOOL bUse )` → [`SetDSPName`](../../../symbols/db.md#sym-dbf96107dabb2a356f3606d296ddb6e5fa19669b)

### EnableRenderRange — [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L126)

`void EnableRenderRange ( BOOL bRenderRange )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L126) **assignment_expression** `m_bRenderRange = bRenderRange`

### GetOBJAABBNode — [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L136)

`POBJAABBNODE &GetOBJAABBNode()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L136) **return_statement** `return m_pVecSoundTree;`

### GetVecSoundHead — [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L137)

`SVecSound *GetVecSoundHead()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L137) **return_statement** `return m_pVecSoundHead;`

### GetCount — [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L138)

`WORD GetCount()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L138) **return_statement** `return m_VecSoundCount;`

### SetDSPName — [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L140)

`void SetDSPName( BOOL bUse )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L140) **assignment_expression** `m_bDSPName = bUse`

## Lexical fallback (review macro or parser coverage)
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L51) `SVecSound *m_pNext;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L63) `virtual OBJAABB* GetNext ();`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L71) `typedef SVecSound *PSVECSOUND;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L77) `typedef CStaticSoundMan *LPCSTATICSOUNDMAN;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L83) `SVecSound* m_pVecSoundHead;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L84) `OBJAABBNode*m_pVecSoundTree;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L87) `SVecSound* m_pVecSoundNew[256];`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L89) `SVecSound* m_pVecSoundOld[256];`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L117) `void PlaySound ( SVecSound* pVecSound, D3DXVECTOR3& ListenerPos, float& fElapsedTime );`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L118) `void PlayLoopSound ( SVecSound* pVecSound, D3DXVECTOR3& ListenerPos );`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L119) `void PlayTimeSound ( SVecSound* pVecSound, D3DXVECTOR3& ListenerPos, float& fElapsedTime );`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L120) `void CtrlDSBuffer ( SVecSound* pVecSound, D3DXVECTOR3& ListenerPos );`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L121) `void CtrlDSFade ( SVecSound* pVecSound, D3DXVECTOR3& ListenerPos );`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L132) `BOOL AddVecSound ( SVecSound *pVecSound );`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L133) `BOOL DelVecSound ( char *szSoundName );`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h#L134) `SVecSound* GetVecSound ( const char *szSoundName );`
