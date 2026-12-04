# RanSource/Lib_ClientUI/Interface/LargeMapWindow.h

Source: [RanSource/Lib_ClientUI/Interface/LargeMapWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h)

- Encoding: `utf-8-sig`; lines: 159
- Parsed function definitions: 1; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L2) `UIWindowEx.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/UIWindowEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIWindowEx.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L4) `GLParty.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLParty.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLParty.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L5) `GLCrowRenList.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLCrowRenList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowRenList.h)

## Types, fields, declarations, enumerators and macros
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L7) **class_specifier** `CBasicScrollBarEx`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L8) **class_specifier** `GLMapAxisInfo`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L9) **struct_specifier** `GLPARTY_CLIENT`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L10) **class_specifier** `CBasicTextBox`
- [L12–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L12-L159) **class_specifier** `CLargeMapWindow`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L17) **enumerator** `LARGEMAP_SCROLLBAR_H = ET_CONTROL_NEXT`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L18) **enumerator** `LARGEMAP_SCROLLBAR_V`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L19) **enumerator** `LARGEMAP_IMAGE`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L20) **enumerator** `LARGEMAP_RESIZE_THUMB`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L21) **enumerator** `PLAYER_MARK`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L22) **enumerator** `LARGEMAP_DIRECTION`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L23) **enumerator** `LARGEMAP_RB_THUMB`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L24) **enumerator** `LARGEMAP_LB_THUMB`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L25) **enumerator** `BASE_CONTROLID`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L26) **enumerator** `BASE_CONTROLID_END = BASE_CONTROLID + 1000`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L33) **type_definition** `typedef std::vector<CUIControl*> GUILD_POS_VECTOR;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L34) **type_definition** `typedef GUILD_POS_VECTOR::iterator GUILD_POS_VECTOR_ITER;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L37) **declaration** `CLargeMapWindow ();`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L38) **declaration** `virtual ~CLargeMapWindow ();`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L41) **field_declaration** `void Initialize();`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L42) **field_declaration** `void ConvIntDataFloatData();`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L43) **field_declaration** `void CreateSubControl();`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L44) **field_declaration** `void UPDATE_CHARDIR();`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L48) **field_declaration** `void TranslateMeg( UIGUID cID, DWORD dwMsg, CUIControl * pUIControl );`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L49) **field_declaration** `void TranslateMegThumb( UIGUID cID, DWORD dwMsg, CUIControl * pUIControl );`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L52) **field_declaration** `virtual HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L53) **field_declaration** `virtual void Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl );`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L54) **field_declaration** `virtual void TranslateUIMessage ( UIGUID cID, DWORD dwMsg );`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L55) **field_declaration** `virtual HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L56) **field_declaration** `virtual void SetVisibleSingle ( BOOL bVisible );`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L59) **field_declaration** `void SetMapAxisInfo ( GLMapAxisInfo &sInfo, const CString& strMapName );`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L60) **field_declaration** `void OnLButtonUp();`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L62) **field_declaration** `void UPDATE_TARGET_POS( int iX, int iY );`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L63) **field_declaration** `void VISIBLE_TARGET_POS( BOOL bVisible = FALSE );`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L65) **field_declaration** `void SetDefaultPosition();`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L68) **field_declaration** `void UPDATE_CHAR_POS ( CUIControl * pControl, const D3DXVECTOR3& vPlayerPos );`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L69) **field_declaration** `void UPDATE_CHAR_ROTATE ( const D3DXVECTOR3& vCharDir );`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L71) **field_declaration** `void UPDATE_MOUSE_POS ( const int nMouseX, const int nMouseY );`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L73) **field_declaration** `void UPDATE_PARTY();`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L74) **field_declaration** `void UPDATE_PARTY_DEL();`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L75) **field_declaration** `void UPDATE_PARTY_INS( GLPARTY_CLIENT * pSelfClient );`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L77) **field_declaration** `void UPDATE_GUILD();`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L78) **field_declaration** `void RESET_GUILD();`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L79) **field_declaration** `bool IS_GUILD_UPDATE();`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L80) **field_declaration** `void UPDATE_GUILD_INFO( bool bVisible );`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L85) **field_declaration** `GLPARTY_CLIENT* FindSelfClient ();`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L86) **field_declaration** `BOOL IsSameMap ( GLPARTY_CLIENT *pSelf, GLPARTY_CLIENT *pMember );`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L91) **field_declaration** `void CONVERT_WORLD2MAP ( const D3DXVECTOR3& vPos, int& nPosX, int& nPosY );`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L92) **field_declaration** `void CONVERT_MOUSE2MAP ( const int nMousePosX, const int nMousePosY, int& nPosX, int& nPosY );`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L93) **field_declaration** `void CONVERT_MAP2WORLD ( const int nPosX, const int nPosY, D3DXVECTOR3& vPos );`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L94) **field_declaration** `void DoCHARPOS_OnCENTER_InVIEW ( int nMapPosX, int nMapPosY );`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L97) **field_declaration** `LPDIRECT3DDEVICEQ m_pd3dDevice;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L99) **field_declaration** `float m_fPercentH_BACK;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L100) **field_declaration** `float m_fPercentV_BACK;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L102) **field_declaration** `D3DXVECTOR2 m_vScrollGap;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L104) **field_declaration** `D3DXVECTOR2 m_vRenderSize;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L105) **field_declaration** `D3DXVECTOR2 m_vRenderPos;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L108) **field_declaration** `int m_nWORLD_START_X;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L109) **field_declaration** `int m_nWORLD_START_Y;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L110) **field_declaration** `int m_nWORLD_SIZE_X;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L111) **field_declaration** `int m_nWORLD_SIZE_Y;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L113) **field_declaration** `int m_nMAP_TEXSIZE_X;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L114) **field_declaration** `int m_nMAP_TEXSIZE_Y;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L116) **field_declaration** `int m_nVIEW_START_X;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L117) **field_declaration** `int m_nVIEW_START_Y;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L118) **field_declaration** `int m_nVIEW_SIZE_X;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L119) **field_declaration** `int m_nVIEW_SIZE_Y;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L121) **field_declaration** `D3DXVECTOR2 m_vWORLD_START;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L122) **field_declaration** `D3DXVECTOR2 m_vWORLD_SIZE;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L123) **field_declaration** `D3DXVECTOR2 m_vMAP_TEXSIZE;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L126) **field_declaration** `BOOL m_bFirstGap;`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L127) **field_declaration** `D3DXVECTOR2 m_vGap;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L129) **field_declaration** `int m_PosX;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L130) **field_declaration** `int m_PosY;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L132) **field_declaration** `D3DXVECTOR2 m_vMOUSE_BACK;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L135) **field_declaration** `CBasicScrollBarEx* m_pScrollBarH;`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L136) **field_declaration** `CBasicScrollBarEx* m_pScrollBarV;`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L138) **field_declaration** `CUIControl* m_pMap;`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L139) **field_declaration** `CUIControl* m_pPlayerMark;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L141) **field_declaration** `CUIControl* m_pMousePosBack;`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L142) **field_declaration** `CBasicTextBox* m_pMousePosText;`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L144) **field_declaration** `CBasicButton* m_pLBThumb;`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L145) **field_declaration** `CBasicButton* m_pRBThumb;`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L147) **field_declaration** `CUIControl* m_pMark[MAXPARTY];`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L152) **field_declaration** `GUILD_POS_VECTOR m_vecGuild;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L153) **field_declaration** `bool m_bAUTO_MOVE;`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L156) **field_declaration** `CUIControl* m_pTargetMark;`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L157) **field_declaration** `int m_iTargetX;`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L158) **field_declaration** `int m_iTargetY;`

## Function list
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L47) `void SetAutoMove( bool bAutoMove )` → [`SetAutoMove`](../../../symbols/b3.md#sym-b3ee01cdce934e205707931c0dd44616d4276852)

### SetAutoMove — [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L47)

`void SetAutoMove( bool bAutoMove )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L47) **assignment_expression** `m_bAUTO_MOVE = bAutoMove`

## Global, member initializer and inline expression evidence
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L26) **binary_expression** `BASE_CONTROLID + 1000`

## Lexical fallback (review macro or parser coverage)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L17) `LARGEMAP_SCROLLBAR_H = ET_CONTROL_NEXT,`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L33) `typedef std::vector<CUIControl*> GUILD_POS_VECTOR;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L48) `void TranslateMeg( UIGUID cID, DWORD dwMsg, CUIControl * pUIControl );`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L49) `void TranslateMegThumb( UIGUID cID, DWORD dwMsg, CUIControl * pUIControl );`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L63) `void VISIBLE_TARGET_POS( BOOL bVisible = FALSE );`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L68) `void UPDATE_CHAR_POS ( CUIControl * pControl, const D3DXVECTOR3& vPlayerPos );`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L75) `void UPDATE_PARTY_INS( GLPARTY_CLIENT * pSelfClient );`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L85) `GLPARTY_CLIENT* FindSelfClient ();`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L86) `BOOL IsSameMap ( GLPARTY_CLIENT *pSelf, GLPARTY_CLIENT *pMember );`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L135) `CBasicScrollBarEx* m_pScrollBarH;`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L136) `CBasicScrollBarEx* m_pScrollBarV;`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L138) `CUIControl* m_pMap;`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L139) `CUIControl* m_pPlayerMark;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L141) `CUIControl* m_pMousePosBack;`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L142) `CBasicTextBox* m_pMousePosText;`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L144) `CBasicButton* m_pLBThumb;`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L145) `CBasicButton* m_pRBThumb;`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L147) `CUIControl* m_pMark[MAXPARTY];`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LargeMapWindow.h#L156) `CUIControl* m_pTargetMark;`
