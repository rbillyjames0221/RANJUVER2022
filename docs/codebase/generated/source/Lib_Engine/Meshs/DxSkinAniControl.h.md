# RanSource/Lib_Engine/Meshs/DxSkinAniControl.h

Source: [RanSource/Lib_Engine/Meshs/DxSkinAniControl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h)

- Encoding: `cp949`; lines: 325
- Parsed function definitions: 25; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L3) `map` — external/unresolved
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L5) `list` — external/unresolved
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L6) `string` — external/unresolved
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L7) `vector` — external/unresolved
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L8) `DxAniKeys.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxAniKeys.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniKeys.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L10) `DxBoneCollector.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxBoneCollector.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxBoneCollector.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L11) `CharacterSound.h` — basename-candidate: [RanSource/Lib_Engine/DxSound/CharacterSound.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/CharacterSound.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L12) `../Common/CList.h` — relative-exact: [RanSource/Lib_Engine/Common/CList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/CList.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L13) `DxPieceDefine.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxPieceDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxPieceDefine.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L14) `SAnimation.h` — relative-exact: [RanSource/Lib_Engine/Meshs/SAnimation.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.h)

## Types, fields, declarations, enumerators and macros
- [L17–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L17-L44) **struct_specifier** `ANIMCONTNODE`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L19) **field_declaration** `PSANIMCONTAINER pAnimCont;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L21) **field_declaration** `SChaSound ChaSound;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L22) **field_declaration** `D3DXVECTOR3 vPos;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L24) **field_declaration** `WORD wBackFrame;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L32) **declaration** `~ANIMCONTNODE();`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L35) **field_declaration** `void StartAnim ();`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L43) **field_declaration** `BOOL FrameMove ( float &fCurTime, BOOL bContinue, BOOL bEndFreeze );`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L45) **type_definition** `typedef ANIMCONTNODE* PANIMCONTNODE;`
- [L47–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L47-L50) **enum_specifier** `EMANI_FLAGS`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L49) **enumerator** `EMANI_ENDFREEZE = 0x0001`
- [L52–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L52-L63) **struct_specifier** `SANIATTACK_100`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L54) **field_declaration** `DWORD m_dwSTime;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L55) **field_declaration** `DWORD m_dwETime;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L56) **field_declaration** `DWORD m_UNITTIME;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L58) **field_declaration** `EMANI_MAINTYPE m_MainType;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L59) **field_declaration** `EMANI_SUBTYPE m_SubType;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L61) **field_declaration** `WORD m_wDivCount;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L62) **field_declaration** `WORD m_wDivFrame[ACF_DIV];`
- [L65–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L65-L123) **struct_specifier** `SANIATTACK`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L67) **field_declaration** `DWORD m_dwSTime;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L68) **field_declaration** `DWORD m_dwETime;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L69) **field_declaration** `DWORD m_UNITTIME;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L70) **field_declaration** `DWORD m_dwFlags;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L72) **field_declaration** `EMANI_MAINTYPE m_MainType;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L73) **field_declaration** `EMANI_SUBTYPE m_SubType;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L75) **field_declaration** `WORD m_wDivCount;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L76) **field_declaration** `WORD m_wDivFrame[ACF_DIV];`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L125) **type_definition** `typedef std::vector<SANIATTACK> VECANIATTACK;`
- [L127–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L127-L153) **struct_specifier** `DxAniControl`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L129) **field_declaration** `BOOL m_bEndAnim;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L130) **field_declaration** `int m_nPrevKeyTime;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L131) **field_declaration** `PANIMCONTNODE m_rAnimNode;`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L133) **field_declaration** `PANIMCONTNODE m_rAnimThreadLoad;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L134) **field_declaration** `float m_fTime;`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L136) **field_declaration** `void FrameMove( float fElapsedTime, BOOL bContinue, DWORD dwFlags, DxAniControl& sAniControlBACKUP );`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L137) **field_declaration** `void FrameMoveLayer( float fElapsedTime, BOOL bContinue, DWORD dwFlags );`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L138) **field_declaration** `void FrameMoveMIX( float fElapsedTime );`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L139) **field_declaration** `BOOL UpdateTime( float fWeight=1.f, BOOL bFirst=TRUE, EMBODY emBody=EMBODY_DEFAULT );`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L140) **field_declaration** `void UpdateMix();`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L141) **field_declaration** `void UpdateBoneScale( float fWeight, BOOL bFirst );`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L143) **field_declaration** `void ToStartTime( float fCurTime );`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L144) **field_declaration** `void ToEndTime( float fCurTime );`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L145) **field_declaration** `BOOL SetAnimation( ANIMCONTNODE* pNode, DxAniControl& sAniControlBACKUP, bool bResetSkillAni = FALSE );`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L146) **field_declaration** `void SetMixAni( ANIMCONTNODE* pNode );`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L148) **field_declaration** `void Validate();`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L150) **field_declaration** `void CleanUp();`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L152) **declaration** `DxAniControl();`
- [L155–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L155-L174) **struct_specifier** `DxAniControlCORE`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L157) **field_declaration** `DxAniControl m_sUpBodyAC;`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L158) **field_declaration** `DxAniControl m_sDownBodyAC;`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L160) **field_declaration** `DxAniControl m_sUpBodyAC_Layer;`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L161) **field_declaration** `DxAniControl m_sDownBodyAC_Layer;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L163) **field_declaration** `DxAniControl m_sMixAC;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L165) **field_declaration** `void FrameMove( float fElapsedTime, BOOL bContinue, DWORD dwFlags, float fWeight );`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L166) **field_declaration** `void UpdateTime( float fWeight, ANIMCONTNODE* pNodeDEFAULT );`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L167) **field_declaration** `void UpdateMix();`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L169) **field_declaration** `BOOL SetAnimation( ANIMCONTNODE* pNode, bool bResetSkillAni = FALSE );`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L170) **field_declaration** `BOOL SetAnimationEDIT( ANIMCONTNODE* pNode );`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L171) **field_declaration** `void SetMixAni( ANIMCONTNODE* pNode );`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L173) **field_declaration** `void CleanUp();`
- [L176–317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L176-L317) **class_specifier** `DxSkinAniControl`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L179) **enumerator** `ANI_MAX = 6`
- [L180–204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L180-L204) **struct_specifier** `SVEC`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L182) **field_declaration** `DWORD m_dwSize;`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L183) **field_declaration** `PANIMCONTNODE m_pANI[ANI_MAX];`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L196) **field_declaration** `void insert ( PANIMCONTNODE pValue );`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L206) **type_definition** `typedef std::vector<PANIMCONTNODE> VECNODE;`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L207) **type_definition** `typedef VECNODE::iterator VECNODE_ITER;`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L210) **field_declaration** `TSTRING m_strSkeleton;`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L211) **field_declaration** `DxSkeleton* m_pSkeleton;`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L213) **field_declaration** `DWORD m_dwFlags;`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L214) **field_declaration** `float m_fWeight;`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L216) **field_declaration** `DxAniControlCORE m_sAniControlCORE;`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L218) **field_declaration** `VECNODE m_vecAnim;`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L219) **field_declaration** `SVEC m_vecAniType[AN_TYPE_SIZE][AN_SUB_00_SIZE];`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L222) **field_declaration** `static bool m_bBIGHEAD;`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L223) **field_declaration** `static bool m_bBIGHAND;`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L224) **field_declaration** `static float m_fBIGHEAD;`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L225) **field_declaration** `bool m_bResetSkillAni;`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L228) **field_declaration** `BOOL ISENDANIM ();`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L229) **field_declaration** `BOOL ISENDANIM( EMANICONINFO emBody );`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L230) **field_declaration** `DWORD GETUNITTIME ();`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L231) **field_declaration** `float GETSTARTTIME ();`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L232) **field_declaration** `float GETENDTIME ();`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L234) **field_declaration** `void ResetAnimationCore();`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L237) **field_declaration** `void SETCURTIME_ALL ( float fCurTime );`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L239) **field_declaration** `void TOSTARTTIME ();`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L240) **field_declaration** `void TOENDTIME ();`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L243) **field_declaration** `void DOSHOCKMIX ();`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L250) **field_declaration** `EMANI_MAINTYPE GETCURMTYPE ();`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L251) **field_declaration** `EMANI_SUBTYPE GETCURSTYPE ();`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L253) **field_declaration** `float GETCURANITIME ();`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L254) **field_declaration** `DWORD GETCURKEYTIME ();`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L258) **field_declaration** `void SETCURKEYTIME ( DWORD dwCurKeyTime );`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L261) **field_declaration** `ANIMCONTNODE* findanicontnode ( const TCHAR* szAnimNode );`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L262) **field_declaration** `PSANIMCONTAINER findanicont ( const TCHAR* szAnimNode );`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L265) **field_declaration** `BOOL SELECTANI ( const TCHAR* szAnim, DWORD dwFlags=NULL );`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L266) **field_declaration** `void SELECTANI_EDIT( const TCHAR* szAnim );`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L267) **field_declaration** `void DEFAULTANI ();`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L269) **field_declaration** `DWORD GETANIAMOUNT ();`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L270) **field_declaration** `DWORD GETANIAMOUNT ( EMANI_MAINTYPE MType, EMANI_SUBTYPE SType );`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L271) **field_declaration** `BOOL SELECTANI ( EMANI_MAINTYPE MType, EMANI_SUBTYPE SType=AN_SUB_NONE, DWORD dwFlags=NULL, DWORD dwSelect=0 );`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L272) **field_declaration** `BOOL SELECTSKILLANI ( EMANI_MAINTYPE MType, EMANI_SUBTYPE SType=AN_SUB_NONE, DWORD dwFlags=NULL, DWORD dwSelect=0 );`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L274) **field_declaration** `void SETANIUPBODY( const TCHAR* szAnim );`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L275) **field_declaration** `void SETANIUPBODY( EMANI_MAINTYPE MType, EMANI_SUBTYPE SType );`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L278) **field_declaration** `PANIMCONTNODE GETANI ( EMANI_MAINTYPE MType, EMANI_SUBTYPE SType=AN_SUB_NONE );`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L279) **field_declaration** `PANIMCONTNODE GETANI ( EMANI_MAINTYPE MType, EMANI_SUBTYPE SType, DWORD dwCount );`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L287) **field_declaration** `void ClassifyAnimation ();`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L290) **field_declaration** `BOOL LoadSkeleton ( const TCHAR* szSkeleton, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L291) **field_declaration** `BOOL LoadAnimation ( const TCHAR* szAnim, LPDIRECT3DDEVICEQ pd3dDevice, bool bREPRESH=false );`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L292) **field_declaration** `BOOL ReleaseAnimation ( const TCHAR* szAnim );`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L295) **field_declaration** `const LPD3DXMATRIX GetRHandMatrix();`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L296) **field_declaration** `const LPD3DXMATRIX GetLHandMatrix();`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L303) **field_declaration** `HRESULT FrameMove ( float fElapsedTime, BOOL bContinue=TRUE );`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L304) **field_declaration** `HRESULT Render ( D3DXMATRIX &matRot );`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L307) **field_declaration** `HRESULT Render( D3DXMATRIX &matRot, const TCHAR* pBoneName, const D3DXQUATERNION& qBoneROT );`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L308) **field_declaration** `HRESULT Render( D3DXMATRIX &matRot, const TCHAR* pBoneName, const D3DXMATRIX& matBoneROT );`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L311) **field_declaration** `void Assign ( const DxSkinAniControl& value );`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L312) **field_declaration** `void ClearAll ();`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L315) **declaration** `DxSkinAniControl ();`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L316) **declaration** `~DxSkinAniControl ();`

## Function list
- [L26–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L26-L31) `ANIMCONTNODE () : pAnimCont(NULL), vPos(FLT_MAX,FLT_MAX,FLT_MAX), wBackFrame(0)` → [`ANIMCONTNODE`](../../../symbols/67.md#sym-67d339d76829a7ff3f65b273ceecc8c6db4835ec)
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L38) `EMANI_MAINTYPE GetMType ()` → [`GetMType`](../../../symbols/07.md#sym-0745d0163ddcab68b49e5b41c493acc10db12415)
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L39) `EMANI_SUBTYPE GetSType ()` → [`GetSType`](../../../symbols/81.md#sym-81468b1f4a2f261542905e4ef8ce259854d54f05)
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L40) `DWORD GetTimeLength ()` → [`GetTimeLength`](../../../symbols/55.md#sym-55d2c6fb6071c64c543937fe5757e17f1b776b0c)
- [L78–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L78-L95) `void Assign ( const SANIMCONINFO *pAnimConInfo )` → [`Assign`](../../../symbols/24.md#sym-2444928438f54ef4414cddff39193096c12629aa)
- [L97–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L97-L108) `void Assign ( const SANIATTACK_100 &value )` → [`Assign`](../../../symbols/24.md#sym-2444928438f54ef4414cddff39193096c12629aa)
- [L110–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L110-L120) `SANIATTACK () : m_dwSTime(0), m_dwETime(0), m_UNITTIME(0), m_dwFlags(NULL), m_MainType(AN_GUARD_N), m_SubType(AN_SUB_NONE), m_wDivCount(0)` → [`SANIATTACK`](../../../symbols/0f.md#sym-0f2b63686c01e14b3f9cdfd9f65e2d0048199788)
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L122) `bool IsLOOP () const` → [`IsLOOP`](../../../symbols/56.md#sym-5689c4c0218aff028815d4439c5023dfacf19367)
- [L185–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L185-L188) `SVEC()` → [`SVEC`](../../../symbols/76.md#sym-76107e156e6caecd29f4b7a83f0ed5fe215a1780)
- [L190–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L190-L194) `void clear()` → [`clear`](../../../symbols/16.md#sym-168cbb2ea52b9e34d271accecfa7d7951e948a99)
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L198) `DWORD size ()` → [`size`](../../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3)
- [L200–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L200-L203) `PANIMCONTNODE get ( DWORD i )` → [`get`](../../../symbols/78.md#sym-783923e57ba5e8f1044632c31fd806ee24814bb5)
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L233) `float GETCURTIME ()` → [`GETCURTIME`](../../../symbols/18.md#sym-181db729a104846e856cea906558a62ddfd8c80d)
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L238) `void SETCURTIME ( float fCurTime )` → [`SETCURTIME`](../../../symbols/81.md#sym-810f68a39f7ae4db2c4cb97b5d95e51bda709aaa)
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L244) `BOOL ISSHOCKMIX ()` → [`ISSHOCKMIX`](../../../symbols/78.md#sym-78799df089383d45ffb01c7f351a3e44ff001edc)
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L247) `PSANIMCONTAINER GETCURANIM ()` → [`GETCURANIM`](../../../symbols/ad.md#sym-ad96ae5a25b205ebcabd20bd9f6c7de1fe6b9dbe)
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L248) `PANIMCONTNODE GETCURANIMNODE ()` → [`GETCURANIMNODE`](../../../symbols/fe.md#sym-fe43a8c26d4e236a6bd0e684138d7055d4ad49d8)
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L256) `int GetPrevKeyFrame()` → [`GetPrevKeyFrame`](../../../symbols/4f.md#sym-4fa4272c44ab9daedb925619d61f653318e11c79)
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L257) `void SetPrevKeyFrame()` → [`SetPrevKeyFrame`](../../../symbols/53.md#sym-53510efbf5ae18c1ccb531e9d4ee21a3a9ee4850)
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L282) `VECNODE& GetAniList ()` → [`GetAniList`](../../../symbols/c0.md#sym-c03c56d41eb503c9ef4f869c2125b8abc03c7401)
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L283) `const TCHAR* GetSkeletonName ()` → [`GetSkeletonName`](../../../symbols/5b.md#sym-5b21545accd6ee1a9388b3d948b5517925ab52f5)
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L284) `DxSkeleton* GetSkeleton ()` → [`GetSkeleton`](../../../symbols/7e.md#sym-7ebc53b9bbe6e90161bd1c96dfa6606cc3f300bf)
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L299) `void SetPosition ( D3DXVECTOR3 vPos )` → [`SetPosition`](../../../symbols/b4.md#sym-b4d50563d15bbabecc5a80b480ee8fd0952e3f83)
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L300) `void ResetBone ()` → [`ResetBone`](../../../symbols/82.md#sym-82469450cdc812f1c0c6dbe9f265cca9191a61f6)
- [L319–325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L319-L325) `inline DWORD DxSkinAniControl::GETANIAMOUNT ( EMANI_MAINTYPE MType, EMANI_SUBTYPE SType )` → [`GETANIAMOUNT`](../../../symbols/2b.md#sym-2bd92cf1ee5ea2700381df1cf57fa01a879ab33d)

### ANIMCONTNODE — [L26–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L26-L31)

`ANIMCONTNODE () : pAnimCont(NULL), vPos(FLT_MAX,FLT_MAX,FLT_MAX), wBackFrame(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GetMType — [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L38)

`EMANI_MAINTYPE GetMType ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L38) **return_statement** `return pAnimCont->m_MainType;`

### GetSType — [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L39)

`EMANI_SUBTYPE GetSType ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L39) **return_statement** `return pAnimCont->m_SubType;`

### GetTimeLength — [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L40)

`DWORD GetTimeLength ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L40) **binary_expression** `pAnimCont->m_dwETime-pAnimCont->m_dwSTime`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L40) **return_statement** `return (pAnimCont->m_dwETime-pAnimCont->m_dwSTime);`

### Assign — [L78–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L78-L95)

`void Assign ( const SANIMCONINFO *pAnimConInfo )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L80) **binary_expression** `pAnimConInfo && "<string>"`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L80) **call_expression** `GASSERT ( pAnimConInfo && "<string>" )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L82) **assignment_expression** `m_dwSTime = pAnimConInfo->m_dwSTime`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L83) **assignment_expression** `m_dwETime = pAnimConInfo->m_dwETime`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L84) **assignment_expression** `m_UNITTIME = pAnimConInfo->m_UNITTIME`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L85) **assignment_expression** `m_dwFlags = pAnimConInfo->m_dwFlag`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L87) **assignment_expression** `m_MainType = pAnimConInfo->m_MainType`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L88) **assignment_expression** `m_SubType = pAnimConInfo->m_SubType`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L90) **assignment_expression** `m_wDivCount = pAnimConInfo->m_wStrikeCount`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L91) **binary_expression** `i < ACF_DIV`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L91) **for_statement** `for ( int i = 0; i < ACF_DIV; ++i )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L91) **init_declarator** `i = 0`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L91) **update_expression** `++i`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L93) **assignment_expression** `m_wDivFrame[i] = (WORD)pAnimConInfo->m_sStrikeEff[i].m_dwFrame`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L93) **cast_expression** `(WORD)pAnimConInfo->m_sStrikeEff[i].m_dwFrame`

### Assign — [L97–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L97-L108)

`void Assign ( const SANIATTACK_100 &value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L99) **assignment_expression** `m_dwSTime = value.m_dwSTime`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L100) **assignment_expression** `m_dwETime = value.m_dwETime`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L101) **assignment_expression** `m_UNITTIME = value.m_UNITTIME`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L103) **assignment_expression** `m_MainType = value.m_MainType`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L104) **assignment_expression** `m_SubType = value.m_SubType`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L106) **assignment_expression** `m_wDivCount = value.m_wDivCount`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L107) **binary_expression** `sizeof(WORD)*ACF_DIV`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L107) **call_expression** `memcpy ( m_wDivFrame, value.m_wDivFrame, sizeof(WORD)*ACF_DIV )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L107) **sizeof_expression** `sizeof(WORD)`

### SANIATTACK — [L110–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L110-L120)

`SANIATTACK () : m_dwSTime(0), m_dwETime(0), m_UNITTIME(0), m_dwFlags(NULL), m_MainType(AN_GUARD_N), m_SubType(AN_SUB_NONE), m_wDivCount(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### IsLOOP — [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L122)

`bool IsLOOP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L122) **binary_expression** `(m_dwFlags&ACF_LOOP)!=NULL`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L122) **binary_expression** `m_dwFlags&ACF_LOOP`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L122) **return_statement** `return (m_dwFlags&ACF_LOOP)!=NULL;`

### SVEC — [L185–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L185-L188)

`SVEC()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L187) **call_expression** `clear()`

### clear — [L190–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L190-L194)

`void clear()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L192) **assignment_expression** `m_dwSize = 0`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L193) **binary_expression** `sizeof(PANIMCONTNODE)*ANI_MAX`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L193) **call_expression** `memset ( m_pANI, 0, sizeof(PANIMCONTNODE)*ANI_MAX )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L193) **sizeof_expression** `sizeof(PANIMCONTNODE)`

### size — [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L198)

`DWORD size ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L198) **return_statement** `return m_dwSize;`

### get — [L200–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L200-L203)

`PANIMCONTNODE get ( DWORD i )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L202) **return_statement** `return m_pANI[i];`

### GETCURTIME — [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L233)

`float GETCURTIME ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L233) **return_statement** `return m_sAniControlCORE.m_sDownBodyAC.m_fTime;`

### SETCURTIME — [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L238)

`void SETCURTIME ( float fCurTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L238) **assignment_expression** `m_sAniControlCORE.m_sDownBodyAC.m_fTime = fCurTime`

### ISSHOCKMIX — [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L244)

`BOOL ISSHOCKMIX ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L244) **conditional_expression** `(m_sAniControlCORE.m_sMixAC.m_rAnimNode)?TRUE:FALSE`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L244) **return_statement** `return (m_sAniControlCORE.m_sMixAC.m_rAnimNode)?TRUE:FALSE;`

### GETCURANIM — [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L247)

`PSANIMCONTAINER GETCURANIM ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L247) **conditional_expression** `(m_sAniControlCORE.m_sDownBodyAC.m_rAnimNode)?m_sAniControlCORE.m_sDownBodyAC.m_rAnimNode->pAnimCont:NULL`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L247) **return_statement** `return (m_sAniControlCORE.m_sDownBodyAC.m_rAnimNode)?m_sAniControlCORE.m_sDownBodyAC.m_rAnimNode->pAnimCont:NULL;`

### GETCURANIMNODE — [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L248)

`PANIMCONTNODE GETCURANIMNODE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L248) **return_statement** `return m_sAniControlCORE.m_sDownBodyAC.m_rAnimNode;`

### GetPrevKeyFrame — [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L256)

`int GetPrevKeyFrame()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L256) **return_statement** `return m_sAniControlCORE.m_sDownBodyAC.m_nPrevKeyTime;`

### SetPrevKeyFrame — [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L257)

`void SetPrevKeyFrame()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L257) **assignment_expression** `m_sAniControlCORE.m_sDownBodyAC.m_nPrevKeyTime = GETCURKEYTIME()`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L257) **call_expression** `GETCURKEYTIME()`

### GetAniList — [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L282)

`VECNODE& GetAniList ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L282) **return_statement** `return m_vecAnim;`

### GetSkeletonName — [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L283)

`const TCHAR* GetSkeletonName ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L283) **call_expression** `m_strSkeleton.c_str()`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L283) **return_statement** `return m_strSkeleton.c_str();`

### GetSkeleton — [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L284)

`DxSkeleton* GetSkeleton ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L284) **return_statement** `return m_pSkeleton;`

### SetPosition — [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L299)

`void SetPosition ( D3DXVECTOR3 vPos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L299) **assignment_expression** `m_sAniControlCORE.m_sDownBodyAC.m_rAnimNode->vPos = vPos`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L299) **if_statement** `if ( m_sAniControlCORE.m_sDownBodyAC.m_rAnimNode )`

### ResetBone — [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L300)

`void ResetBone ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L300) **binary_expression** `m_pSkeleton && m_pSkeleton->pBoneRoot`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L300) **call_expression** `m_pSkeleton->pBoneRoot->ResetBone ()`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L300) **if_statement** `if ( m_pSkeleton && m_pSkeleton->pBoneRoot )`

### DxSkinAniControl::GETANIAMOUNT — [L319–325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L319-L325)

`inline DWORD DxSkinAniControl::GETANIAMOUNT ( EMANI_MAINTYPE MType, EMANI_SUBTYPE SType )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L321) **binary_expression** `AN_TYPE_SIZE <= MType`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L321) **if_statement** `if ( AN_TYPE_SIZE <= MType )`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L321) **return_statement** `return 0;`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L322) **binary_expression** `AN_SUB_00_SIZE <= SType`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L322) **if_statement** `if ( AN_SUB_00_SIZE <= SType )`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L322) **return_statement** `return 0;`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L324) **call_expression** `m_vecAniType[MType][SType].size()`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L324) **return_statement** `return m_vecAniType[MType][SType].size();`

## Call-name cross-reference candidates
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L80)
- [`GETCURKEYTIME`](../../../symbols/3e.md#sym-3ed7b8bbba7f9f28d4e4c12a231d7d89790d6c51): [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L257)
- [`ResetBone`](../../../symbols/82.md#sym-82469450cdc812f1c0c6dbe9f265cca9191a61f6): [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L300)
- [`c_str`](../../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L283)
- [`clear`](../../../symbols/16.md#sym-168cbb2ea52b9e34d271accecfa7d7951e948a99): [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L187)
- [`memcpy`](../../../symbols/ff.md#sym-ff9275abd177c4905b017e7c30789c6bd0fddff8): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L107)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L193)
- [`size`](../../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L324)

## Lexical fallback (review macro or parser coverage)
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L45) `typedef ANIMCONTNODE* PANIMCONTNODE;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L49) `EMANI_ENDFREEZE = 0x0001`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L78) `void Assign ( const SANIMCONINFO *pAnimConInfo )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L145) `BOOL SetAnimation( ANIMCONTNODE* pNode, DxAniControl& sAniControlBACKUP, bool bResetSkillAni = FALSE );`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L146) `void SetMixAni( ANIMCONTNODE* pNode );`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L166) `void UpdateTime( float fWeight, ANIMCONTNODE* pNodeDEFAULT );`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L169) `BOOL SetAnimation( ANIMCONTNODE* pNode, bool bResetSkillAni = FALSE );`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L170) `BOOL SetAnimationEDIT( ANIMCONTNODE* pNode );`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L171) `void SetMixAni( ANIMCONTNODE* pNode );`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L179) `enum { ANI_MAX = 6, };`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L211) `DxSkeleton* m_pSkeleton;`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L261) `ANIMCONTNODE* findanicontnode ( const TCHAR* szAnimNode );`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L262) `PSANIMCONTAINER findanicont ( const TCHAR* szAnimNode );`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L265) `BOOL SELECTANI ( const TCHAR* szAnim, DWORD dwFlags=NULL );`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L266) `void SELECTANI_EDIT( const TCHAR* szAnim );`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L274) `void SETANIUPBODY( const TCHAR* szAnim );`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L290) `BOOL LoadSkeleton ( const TCHAR* szSkeleton, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L291) `BOOL LoadAnimation ( const TCHAR* szAnim, LPDIRECT3DDEVICEQ pd3dDevice, bool bREPRESH=false );`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L292) `BOOL ReleaseAnimation ( const TCHAR* szAnim );`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L307) `HRESULT Render( D3DXMATRIX &matRot, const TCHAR* pBoneName, const D3DXQUATERNION& qBoneROT );`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h#L308) `HRESULT Render( D3DXMATRIX &matRot, const TCHAR* pBoneName, const D3DXMATRIX& matBoneROT );`
