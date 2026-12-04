# RanSource/Lib_Client/DxLobyStage.h

Source: [RanSource/Lib_Client/DxLobyStage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h)

- Encoding: `cp949`; lines: 178
- Parsed function definitions: 19; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L2) `./G-Logic/GLogicData.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLogicData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L4) `DxCharSham.h` — relative-exact: [RanSource/Lib_Client/DxCharSham.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxCharSham.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L5) `../Lib_Engine/GUInterface/UIDataType.h` — relative-exact: [RanSource/Lib_Engine/GUInterface/UIDataType.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L6) `DxLandMan.h` — basename-candidate: [RanSource/Lib_Engine/DxOctree/DxLandMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxLandMan.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L8) `DxStage.h` — relative-exact: [RanSource/Lib_Client/DxStage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxStage.h)

## Types, fields, declarations, enumerators and macros
- [L11–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L11-L52) **struct_specifier** `GLCHAR_NEWINFO`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L13) **field_declaration** `char m_szName[CHAR_SZNAME];`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L15) **field_declaration** `EMCHARINDEX m_emIndex;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L16) **field_declaration** `WORD m_wSchool;`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L17) **field_declaration** `WORD m_wHair;`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L18) **field_declaration** `WORD m_wHairColor;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L19) **field_declaration** `WORD m_wFace;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L20) **field_declaration** `WORD m_wSex;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L21) **field_declaration** `float m_fScaleRange;`
- [L54–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L54-L178) **class_specifier** `DxLobyStage`
- [L57–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L57-L62) **enum_specifier** `EMSHIFT`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L59) **enumerator** `EM_BEGIN`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L60) **enumerator** `EM_PREV`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L61) **enumerator** `EM_NEXT`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L65) **field_declaration** `D3DCAPSQ m_d3dCaps;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L66) **field_declaration** `D3DSURFACE_DESC m_d3dsdBackBuffer;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L68) **field_declaration** `DxLandMan m_LandCharSlt;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L69) **field_declaration** `DxLandMan m_LandLogin;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L70) **field_declaration** `DxLandMan m_LandCreate;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L72) **field_declaration** `int m_nStartCharNum;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L73) **field_declaration** `int m_nStartCharLoad;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L75) **field_declaration** `int m_nChaSNum;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L76) **field_declaration** `int m_nChaIDs[MAX_SERVERCHAR];`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L78) **field_declaration** `DWORD m_dwCharSelect;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L79) **field_declaration** `SCHARINFO_LOBBY m_CharInfo[MAX_SERVERCHAR];`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L81) **field_declaration** `int m_nCharStart;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L82) **field_declaration** `DxCharSham m_CharSham[MAX_SELECTCHAR];`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L83) **field_declaration** `DxCharSham m_NewCharSham;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L85) **field_declaration** `GLCHAR_NEWINFO m_sCharNewInfo;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L87) **field_declaration** `float m_fShiftTime;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L88) **field_declaration** `BOOL m_bShiftButton;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L89) **field_declaration** `BOOL m_bShiftLBDown;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L90) **field_declaration** `BOOL m_bShiftRBDown;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L92) **field_declaration** `BOOL m_bUseInterface;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L93) **field_declaration** `BOOL m_bRenderSkip;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L94) **field_declaration** `float m_fRenderSkipTime;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L96) **field_declaration** `bool m_bStyle;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L97) **field_declaration** `D3DXVECTOR3 m_vDir;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L100) **field_declaration** `BOOL m_bGameJoin;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L110) **field_declaration** `void SetStyleStep( bool bStyle );`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L111) **field_declaration** `void RotateChar( bool bLeft );`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L114) **field_declaration** `void ShiftChar( float fElapsedTime );`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L115) **field_declaration** `BOOL ShiftRightChar();`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L116) **field_declaration** `BOOL ShiftLeftChar();`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L117) **field_declaration** `void ShiftCharInfo();`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L119) **field_declaration** `void InitRenderSkip();`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L124) **field_declaration** `void SelCharClass ( WORD nIndex );`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L125) **field_declaration** `void SelCharSchool ( WORD nIndex );`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L132) **field_declaration** `WORD ShiftCharClass ( EMSHIFT emShift, WORD wClassMax );`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L133) **field_declaration** `void ShiftCharSchool ( EMSHIFT emShift );`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L134) **field_declaration** `void ShiftCharFace ( EMSHIFT emShift );`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L135) **field_declaration** `void ShiftCharHair ( EMSHIFT emShift );`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L138) **field_declaration** `void DelChar ( int nCharID );`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L144) **field_declaration** `void SelectChar( DWORD dwCharID );`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L147) **field_declaration** `SCHARINFO_LOBBY* GetSelectCharInfo();`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L148) **field_declaration** `SCHARINFO_LOBBY* GetCharInfo( int nSelect );`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L154) **field_declaration** `void OnInitLogin ();`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L157) **field_declaration** `virtual HRESULT OneTimeSceneInit ( HWND hWnd, WORD wWidth, WORD wHeight, const char* szAppPath );`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L158) **field_declaration** `virtual HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L159) **field_declaration** `virtual HRESULT RestoreDeviceObjects ();`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L160) **field_declaration** `virtual HRESULT InvalidateDeviceObjects ();`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L161) **field_declaration** `virtual HRESULT DeleteDeviceObjects ();`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L162) **field_declaration** `virtual HRESULT FinalCleanup();`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L165) **field_declaration** `void UpdateSelSkinChar ( DxSkinChar* pSkinObj, EMCHARINDEX emIndex, WORD wFace, WORD wHair, WORD wHairColor );`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L168) **field_declaration** `virtual HRESULT FrameMove ( float fTime, float fElapsedTime );`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L169) **field_declaration** `virtual HRESULT Render ();`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L172) **field_declaration** `virtual void MsgProcess ( NET_MSG_GENERIC* nmg );`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L173) **field_declaration** `virtual HRESULT ReSizeWindow ( WORD wWidth, WORD wHeight );`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L176) **declaration** `DxLobyStage(void);`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L177) **declaration** `~DxLobyStage(void);`

## Function list
- [L23–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L23-L32) `GLCHAR_NEWINFO () : m_emIndex(GLCI_NUM_8CLASS), m_wSchool(0), m_wHair(0), m_wHairColor(0), m_wSex(0), m_wFace(0), m_fScaleRange(1.0f)` → [`GLCHAR_NEWINFO`](../../symbols/46.md#sym-46adbff5819e36ac1d356224dc0b612ab301c227)
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L34) `EMCHARCLASS GetClass ()` → [`GetClass`](../../symbols/5b.md#sym-5b718be28b051d0cae6cb5d3f71dbe0954205b54)
- [L36–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L36-L40) `bool CHECKVALID () const` → [`CHECKVALID`](../../symbols/c3.md#sym-c3e8ca7fc7a9c4a0cbe1bb391f670fb584f7a025)
- [L42–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L42-L51) `void RESET ()` → [`RESET`](../../symbols/99.md#sym-995f2d9ddfbe7ab63a2a7ddd59856b61ae272710)
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L104) `EMCHARINDEX GetCreateClass ()` → [`GetCreateClass`](../../symbols/c9.md#sym-c90b13ed60a71c04d60cc7eddd48a7c7cc2ff5ce)
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L105) `WORD GetCreateSchool ()` → [`GetCreateSchool`](../../symbols/2e.md#sym-2ee5c2ec871e0ba0008659ba2e017245b00c0252)
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L107) `const GLCHAR_NEWINFO& GetNewCharInfo ()` → [`GetNewCharInfo`](../../symbols/fe.md#sym-fea6a715365a79d4075e285dc54d2714f03bba7d)
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L108) `const int GetChaSNum () const` → [`GetChaSNum`](../../symbols/84.md#sym-84a01a57ed7e1ba80e27bf4ca0771e3e4ea8ec9c)
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L127) `void SelCharFace ( WORD nIndex )` → [`SelCharFace`](../../symbols/b9.md#sym-b932acde83fddd4eff0b6c2a57f20d22dcb3f3f3)
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L128) `void SelCharHair ( WORD nIndex )` → [`SelCharHair`](../../symbols/2b.md#sym-2b116b180b99afb4df445003e420b8bd5b0e7480)
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L129) `void SelCharHairColor ( WORD wColor )` → [`SelCharHairColor`](../../symbols/55.md#sym-55fda8ec8cf941c15a5882938754258a04f85dd5)
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L130) `void SelCharScaleRange( float fScale )` → [`SelCharScaleRange`](../../symbols/87.md#sym-8712db7f491e66a1cdf627f672fc22ba39ed8ea9)
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L139) `void ShiftLBDown()` → [`ShiftLBDown`](../../symbols/56.md#sym-56c49283d6b375251cfc3359c6016e9bc641db97)
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L140) `void ShiftRBDown()` → [`ShiftRBDown`](../../symbols/66.md#sym-664ad7f60569ae36acd09e7ab398cbf038250338)
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L141) `BOOL IsShiftLeft()` → [`IsShiftLeft`](../../symbols/b4.md#sym-b473de763da1f07236953e82e3d6b569812e2826)
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L142) `BOOL IsShiftRight()` → [`IsShiftRight`](../../symbols/33.md#sym-33e7aaa3e87438d12c75774f1c8046d06034c8fd)
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L143) `INT GetPageNum()` → [`GetPageNum`](../../symbols/5d.md#sym-5da03741cd945c9369745b249f7c64604842ef93)
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L149) `DWORD IsCharSelect()` → [`IsCharSelect`](../../symbols/6f.md#sym-6f728ddcbf4217d9e3ca4d08391831d9579f7513)
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L150) `BOOL IsStartReady ()` → [`IsStartReady`](../../symbols/39.md#sym-39568685d254f054672a75fa231537f4c264454e)

### GLCHAR_NEWINFO — [L23–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L23-L32)

`GLCHAR_NEWINFO () : m_emIndex(GLCI_NUM_8CLASS), m_wSchool(0), m_wHair(0), m_wHairColor(0), m_wSex(0), m_wFace(0), m_fScaleRange(1.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GetClass — [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L34)

`EMCHARCLASS GetClass ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L34) **call_expression** `CharIndexToClass(m_emIndex)`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L34) **return_statement** `return CharIndexToClass(m_emIndex);`

### CHECKVALID — [L36–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L36-L40)

`bool CHECKVALID () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L38) **binary_expression** `m_emIndex>=GLCI_NUM_8CLASS`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L38) **if_statement** `if ( m_emIndex>=GLCI_NUM_8CLASS )`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L38) **return_statement** `return false;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L39) **return_statement** `return true;`

### RESET — [L42–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L42-L51)

`void RESET ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L44) **assignment_expression** `m_emIndex = (GLCI_NUM_8CLASS)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L45) **assignment_expression** `m_wSchool = (0)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L46) **assignment_expression** `m_wHair = (0)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L47) **assignment_expression** `m_wFace = (0)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L48) **assignment_expression** `m_wHairColor = 0`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L49) **assignment_expression** `m_wSex = 0`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L50) **assignment_expression** `m_fScaleRange = 1.0f`

### GetCreateClass — [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L104)

`EMCHARINDEX GetCreateClass ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L104) **return_statement** `return m_sCharNewInfo.m_emIndex;`

### GetCreateSchool — [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L105)

`WORD GetCreateSchool ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L105) **return_statement** `return m_sCharNewInfo.m_wSchool;`

### GetNewCharInfo — [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L107)

`const GLCHAR_NEWINFO& GetNewCharInfo ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L107) **return_statement** `return m_sCharNewInfo;`

### GetChaSNum — [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L108)

`const int GetChaSNum () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L108) **return_statement** `return m_nChaSNum;`

### SelCharFace — [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L127)

`void SelCharFace ( WORD nIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L127) **assignment_expression** `m_sCharNewInfo.m_wFace = nIndex`

### SelCharHair — [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L128)

`void SelCharHair ( WORD nIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L128) **assignment_expression** `m_sCharNewInfo.m_wHair = nIndex`

### SelCharHairColor — [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L129)

`void SelCharHairColor ( WORD wColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L129) **assignment_expression** `m_sCharNewInfo.m_wHairColor = wColor`

### SelCharScaleRange — [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L130)

`void SelCharScaleRange( float fScale )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L130) **assignment_expression** `m_sCharNewInfo.m_fScaleRange = fScale`

### ShiftLBDown — [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L139)

`void ShiftLBDown()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L139) **assignment_expression** `m_bShiftLBDown = TRUE`

### ShiftRBDown — [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L140)

`void ShiftRBDown()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L140) **assignment_expression** `m_bShiftRBDown = TRUE`

### IsShiftLeft — [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L141)

`BOOL IsShiftLeft()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L141) **binary_expression** `(m_nCharStart-MAX_SELECTCHAR)>=0`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L141) **binary_expression** `m_nCharStart-MAX_SELECTCHAR`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L141) **return_statement** `return (m_nCharStart-MAX_SELECTCHAR)>=0;`

### IsShiftRight — [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L142)

`BOOL IsShiftRight()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L142) **binary_expression** `(m_nCharStart+MAX_SELECTCHAR)<m_nChaSNum`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L142) **binary_expression** `m_nCharStart+MAX_SELECTCHAR`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L142) **return_statement** `return (m_nCharStart+MAX_SELECTCHAR)<m_nChaSNum;`

### GetPageNum — [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L143)

`INT GetPageNum()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L143) **binary_expression** `(m_nCharStart/MAX_SELECTCHAR)+1`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L143) **binary_expression** `m_nCharStart/MAX_SELECTCHAR`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L143) **return_statement** `return (m_nCharStart/MAX_SELECTCHAR)+1;`

### IsCharSelect — [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L149)

`DWORD IsCharSelect()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L149) **binary_expression** `m_dwCharSelect!=MAX_SELECTCHAR`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L149) **return_statement** `return (m_dwCharSelect!=MAX_SELECTCHAR);`

### IsStartReady — [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L150)

`BOOL IsStartReady ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L150) **binary_expression** `m_nStartCharNum==m_nStartCharLoad`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L150) **return_statement** `return m_nStartCharNum==m_nStartCharLoad;`

## Call-name cross-reference candidates
- [`CharIndexToClass`](../../symbols/7a.md#sym-7a4e887d5d9c39e6a2207880420fb24ae4176305): [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L34)

## Lexical fallback (review macro or parser coverage)
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L147) `SCHARINFO_LOBBY* GetSelectCharInfo();`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L148) `SCHARINFO_LOBBY* GetCharInfo( int nSelect );`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L157) `virtual HRESULT OneTimeSceneInit ( HWND hWnd, WORD wWidth, WORD wHeight, const char* szAppPath );`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L165) `void UpdateSelSkinChar ( DxSkinChar* pSkinObj, EMCHARINDEX emIndex, WORD wFace, WORD wHair, WORD wHairColor );`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h#L172) `virtual void MsgProcess ( NET_MSG_GENERIC* nmg );`
