# RanSource/Lib_Engine/GUInterface/UIControl.h

Source: [RanSource/Lib_Engine/GUInterface/UIControl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h)

- Encoding: `utf-8-sig`; lines: 235
- Parsed function definitions: 48; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L2) `UIDataType.h` — relative-exact: [RanSource/Lib_Engine/GUInterface/UIDataType.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L4) `UIControlDefine.h` — relative-exact: [RanSource/Lib_Engine/GUInterface/UIControlDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L5) `UIControlMessage.h` — relative-exact: [RanSource/Lib_Engine/GUInterface/UIControlMessage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L6) `UIDebugSet.h` — relative-exact: [RanSource/Lib_Engine/GUInterface/UIDebugSet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDebugSet.h)

## Types, fields, declarations, enumerators and macros
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L8) **declaration** `const int VERTEX_SIZE = 4;`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L9) **declaration** `const int INDEX_SIZE = 6;`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L10) **declaration** `const int TEXTURE_NAME_SIZE = 64;`
- [L12–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L12-L24) **struct_specifier** `INTERFACE_CFG`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L14) **field_declaration** `CString strTextureName;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L15) **field_declaration** `UIRECT rcControlPos;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L16) **field_declaration** `UIRECT rcTexturePos;`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L18) **field_declaration** `WORD dwAlignFlag;`
- [L26–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L26-L235) **class_specifier** `CUIControl`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L30) **field_declaration** `std::string m_strControlName;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L44) **enumerator** `INVISIBLE_MODE = 0`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L45) **enumerator** `FADEIN_MODE = 1`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L46) **enumerator** `FADEOUT_MODE = 2`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L47) **enumerator** `VISIBLE_MODE = 3`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L51) **declaration** `CUIControl ();`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L52) **declaration** `virtual ~CUIControl();`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L55) **field_declaration** `void Create ( UIGUID WndID, const char* szControlKeyword, WORD wAlignFlag = UI_FLAG_DEFAULT );`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L56) **field_declaration** `void CreateSub ( CUIControl* pParent, const char* szControlKeyword, WORD wAlignFlag = UI_FLAG_DEFAULT, UIGUID WndID = NO_ID );`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L58) **field_declaration** `void CreateEx ( UIGUID WndID, const char* szControlKeyword );`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L59) **field_declaration** `void CreateSubEx ( CUIControl* pParent, const char* szControlKeyword, UIGUID WndID = NO_ID );`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L62) **field_declaration** `UIRECT AlignMainControl( const UIRECT& rcPos );`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L63) **field_declaration** `virtual void AlignSubControl( const UIRECT& rcParentOldPos, const UIRECT& rcParentNewPos );`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L64) **field_declaration** `virtual void ReSizeControl( const UIRECT& rcParentOldPos, const UIRECT& rcParentNewPos );`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L67) **field_declaration** `void SetTexturePos( const UIRECT& rcTexPos );`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L68) **field_declaration** `void SetTexturePos( int wIndex, const D3DXVECTOR2& vPos );`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L81) **field_declaration** `virtual void SetGlobalPos( const UIRECT& rcPos );`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L82) **field_declaration** `virtual void SetGlobalPos( const D3DXVECTOR2& vPos );`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L85) **field_declaration** `void SetLocalPos( const D3DXVECTOR2& vPos );`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L91) **field_declaration** `void SetProtectSizePoint ();`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L92) **field_declaration** `void SetProtectSizePoint ( const D3DXVECTOR2 vSIZE );`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L96) **field_declaration** `void CheckProtectSize ();`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L97) **field_declaration** `void CheckBoundary ();`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L101) **field_declaration** `virtual void SetDiffuse(D3DCOLOR _diffuse);`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L104) **field_declaration** `virtual void SetTransparentOption ( BOOL bTransparency );`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L108) **field_declaration** `void SetTextureName( const CString& strTextureName );`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L114) **field_declaration** `CUIControl* GetTopParent();`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L117) **field_declaration** `HRESULT LoadTexture ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L118) **field_declaration** `HRESULT UnLoadTexture ();`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L128) **field_declaration** `virtual void SetVisibleSingle ( BOOL bVisible );`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L131) **field_declaration** `virtual BOOL SetFadeIn ();`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L132) **field_declaration** `virtual BOOL SetFadeOut();`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L133) **field_declaration** `virtual BOOL SetFade ( BOOL bFadeIn );`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L135) **field_declaration** `BOOL IsFading();`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L138) **field_declaration** `virtual void Reset();`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L139) **field_declaration** `virtual void Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl );`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L144) **field_declaration** `virtual HRESULT InitDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L146) **field_declaration** `virtual HRESULT RestoreDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L147) **field_declaration** `virtual HRESULT DeleteDeviceObjects();`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L148) **field_declaration** `virtual HRESULT Render( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L153) **field_declaration** `inline BOOL MouseUpdate( int PosX, int PosY );`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L156) **field_declaration** `void FadeUpdate(float fElapsedTime);`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L159) **field_declaration** `void SetVertexPos();`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L160) **field_declaration** `UIRECT GetAlignPos ( UIRECT Pos );`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L163) **field_declaration** `void SetDiffuseAlpha ( WORD wAlpha );`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L164) **field_declaration** `void SetVertexPos( float z );`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L182) **field_declaration** `UIRECT m_rcGlobalPos;`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L183) **field_declaration** `UIRECT m_rcLocalPos;`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L184) **field_declaration** `D3DXVECTOR2 m_vProtectSize;`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L185) **field_declaration** `UIRECT m_rcTexurePos;`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L187) **field_declaration** `UIVERTEX m_UIVertex[VERTEX_SIZE];`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L189) **field_declaration** `LPDIRECT3DTEXTUREQ m_pTexture;`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L190) **field_declaration** `CString m_strTextureName;`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L192) **field_declaration** `float m_fFadeLimitTime;`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L193) **field_declaration** `float m_fFadeElapsedTime;`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L195) **field_declaration** `BOOL m_bTransparency;`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L196) **field_declaration** `float m_fVisibleRate;`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L198) **field_declaration** `BOOL m_bUseRender;`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L199) **field_declaration** `BOOL m_bCheckProtectSize;`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L201) **field_declaration** `DWORD m_dwMsg;`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L202) **field_declaration** `BOOL m_bNO_UPDATE;`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L205) **field_declaration** `UIGUID m_WndID;`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L206) **field_declaration** `CUIControl* m_pParent;`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L207) **field_declaration** `WORD m_wAlignFlag;`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L208) **field_declaration** `BOOL m_bVisible;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L209) **field_declaration** `int m_VisibleState;`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L210) **field_declaration** `DWORD m_dwBeginAlpha;`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L213) **field_declaration** `BOOL m_bExclusiveControl;`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L222) **field_declaration** `BOOL m_bFocusControl;`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L230) **field_declaration** `INT m_nFoldID;`

## Conditional compilation and directives
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L28) `#ifdef __UI_DEGUG__`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L34) `#endif`

## Function list
- [L20–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L20-L23) `INTERFACE_CFG() : dwAlignFlag(0)` → [`INTERFACE_CFG`](../../../symbols/73.md#sym-7350c79a222011b9ea9f7bb09991f9aabbc56a0a)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L33) `void SetControlNameEx( const char* strControlName )` → [`SetControlNameEx`](../../../symbols/ce.md#sym-cee1e6a088023f7a5383b3d652b06cbe9617491c)
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L37) `void SetUseRender( BOOL bUseRender )` → [`SetUseRender`](../../../symbols/d4.md#sym-d444fa31b822778a518a299f8d1dda77bb0e6893)
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L38) `BOOL IsUseRender()` → [`IsUseRender`](../../../symbols/40.md#sym-404f876677cd4ed86508e408b5ea6e24024f87df)
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L39) `BOOL IsNoRender()` → [`IsNoRender`](../../../symbols/a9.md#sym-a965333ea55e92466e8b6d534edffa89ef63db6c)
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L69) `void SetTexture( LPDIRECT3DTEXTUREQ pTexture )` → [`SetTexture`](../../../symbols/96.md#sym-965f6c9ad8b9de1a8fdfda44d9fc75bc6ecd7be0)
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L71) `const UIRECT& GetTexturePos() const` → [`GetTexturePos`](../../../symbols/fc.md#sym-fc216e479329d95ea7fbbe7c061c8d15b2c8a4a6)
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L73) `void SetFadeTime( float fFadeLimitTime )` → [`SetFadeTime`](../../../symbols/76.md#sym-761469f6a6497b6018eb91496087f57cdf1912e0)
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L74) `float GetFadeElapsedTime()` → [`GetFadeElapsedTime`](../../../symbols/6d.md#sym-6d24a62c438f07ea915e39ae8deb64a464e308d8)
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L77) `void SetBeginAlpha ( DWORD dwAlpha )` → [`SetBeginAlpha`](../../../symbols/c3.md#sym-c36519015d1ac9839b7f2d71f4fa8fefe4d57120)
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L80) `void SetGlobalPos( int wIndex, const D3DXVECTOR2& vPos )` → [`SetGlobalPos`](../../../symbols/e5.md#sym-e5de93b0d2cdba0758ec400b5c032b3562c1c421)
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L84) `void SetLocalPos( const UIRECT& rcLocalPosNew )` → [`SetLocalPos`](../../../symbols/37.md#sym-37d2549b9a5b23757e6ba1d9996c98a114940b92)
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L87) `const UIRECT& GetGlobalPos() const` → [`GetGlobalPos`](../../../symbols/e6.md#sym-e69849f3bb7486854069bac6d85de2066fef2209)
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L88) `const UIRECT& GetLocalPos () const` → [`GetLocalPos`](../../../symbols/61.md#sym-61186715fab1ff55f073dfc28e3497341bfea5e3)
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L93) `const D3DXVECTOR2& GetProtectSize() const` → [`GetProtectSize`](../../../symbols/6b.md#sym-6b14e34161186eee0ac537f3c0a1939bec1eafbe)
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L100) `const D3DCOLOR& GetDiffuse() const` → [`GetDiffuse`](../../../symbols/2f.md#sym-2f5e00f452b4886fc496617c8251380b44cb0108)
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L105) `BOOL GetTransparentOption()` → [`GetTransparentOption`](../../../symbols/f9.md#sym-f970282e9b1f30ba0663ba872740039fd9257e57)
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L109) `const CString& GetTextureName() const` → [`GetTextureName`](../../../symbols/41.md#sym-4188ab561bd273e6837d969b7308db90a729c442)
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L112) `void SetParent( CUIControl* pParent )` → [`SetParent`](../../../symbols/cd.md#sym-cdaed87a39dd1ad8b4799a77a7239c4cde8b809e)
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L113) `CUIControl* GetParent()` → [`GetParent`](../../../symbols/7f.md#sym-7f3ad117787a4da60ab94bbb28a9a48439a095cf)
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L122) `DWORD GetMessageEx ()` → [`GetMessageEx`](../../../symbols/04.md#sym-04ca7a0b42e009b589b0976a606896a80b4784a5)
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L123) `void AddMessageEx ( DWORD dwMsg )` → [`AddMessageEx`](../../../symbols/91.md#sym-918ca95ff8faf0a4d63daf282e629e388e113862)
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L124) `void SetMessageEx ( DWORD dwMsg )` → [`SetMessageEx`](../../../symbols/fe.md#sym-fe7990dfd6389edc966617f5d6af8989f9754d87)
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L125) `virtual void ResetMessageEx ()` → [`ResetMessageEx`](../../../symbols/0d.md#sym-0d701945401c3d05cc2bc8f738ae1b284159f46b)
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L129) `BOOL IsVisible()` → [`IsVisible`](../../../symbols/bd.md#sym-bd72e7529f7c0c0d21132ca0b4ab87b2920e4236)
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L136) `float GetVisibleRate()` → [`GetVisibleRate`](../../../symbols/42.md#sym-42aa237d27cdeca9643d38ec7e18ec754fcc5625)
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L140) `virtual void TranslateUIMessage( UIGUID ControlID, DWORD dwMsg )` → [`TranslateUIMessage`](../../../symbols/22.md#sym-2278064f72fe141298bd46e24104ff55f181c2b4)
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L143) `virtual HRESULT OneTimeSceneInit()` → [`OneTimeSceneInit`](../../../symbols/f1.md#sym-f1c926dcf91ad3760c0bd2ee90dbcf7dbc0aafbb)
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L145) `virtual HRESULT InvalidateDeviceObjects()` → [`InvalidateDeviceObjects`](../../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb)
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L149) `virtual HRESULT FrameMove(LPDIRECT3DDEVICEQ pd3dDevice, float fTime,float fElapsedTime)` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L150) `virtual HRESULT FinalCleanup()` → [`FinalCleanup`](../../../symbols/a7.md#sym-a70186f56dd80771bc3b0d935330ea616b994003)
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L167) `void SetAlignFlag( WORD wFlag )` → [`SetAlignFlag`](../../../symbols/79.md#sym-791418f9ed464a6e296c499772ffcb7570fbf25b)
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L168) `void AddAlignFlag( WORD wFlag )` → [`AddAlignFlag`](../../../symbols/07.md#sym-07ff1d0e4f3517250757984fa4261bfc852f0f02)
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L169) `void ResetAlignFlag()` → [`ResetAlignFlag`](../../../symbols/21.md#sym-21034b8ae14990c35d0fa581d9b2e0b757a75e9b)
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L170) `WORD GetAlignFlag()` → [`GetAlignFlag`](../../../symbols/05.md#sym-0564a262c19f7cbb2a0df6fb984bf00c6e6a4526)
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L174) `void SetNoUpdate( BOOL bNoUpdate )` → [`SetNoUpdate`](../../../symbols/ed.md#sym-edc294cadb04f3e886d4ebca990f5aff653ff034)
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L175) `BOOL IsNoUpdate()` → [`IsNoUpdate`](../../../symbols/14.md#sym-146dec90835f5a83e69fe3f083b62490b0f8b907)
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L178) `void SetWndID( UIGUID WndID )` → [`SetWndID`](../../../symbols/17.md#sym-17c1f7e2c203e4976d2f4b960e73844f44ad1bfd)
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L179) `UIGUID GetWndID()` → [`GetWndID`](../../../symbols/14.md#sym-149fbbecef691cd96ac569ba3cc48414784363d4)
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L216) `virtual void SetExclusiveControl()` → [`SetExclusiveControl`](../../../symbols/ae.md#sym-ae4f2af15b0f7f16ab80f7ebf6ee1ef5fbdd506f)
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L217) `virtual void ResetExclusiveControl()` → [`ResetExclusiveControl`](../../../symbols/9b.md#sym-9b965295e540f4f579efecf840e5991aadb1b596)
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L218) `BOOL IsExclusiveSelfControl()` → [`IsExclusiveSelfControl`](../../../symbols/9c.md#sym-9c20789dd27eee298d8dd34719d940f741295184)
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L219) `virtual BOOL IsExclusiveControl()` → [`IsExclusiveControl`](../../../symbols/e7.md#sym-e7fcdad963e2efb3b23f7de400965ef93d93339d)
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L225) `virtual void SetFocusControl()` → [`SetFocusControl`](../../../symbols/4f.md#sym-4f37d1937dcf6b4b220e06994fd7e421ecfe617a)
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L226) `virtual void ResetFocusControl()` → [`ResetFocusControl`](../../../symbols/af.md#sym-afffc2fa8cff73d5b68e86030489519256a37b1f)
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L227) `virtual BOOL IsFocusControl()` → [`IsFocusControl`](../../../symbols/1f.md#sym-1f7ba886e00707b52d17528ba7dfd332454a4d35)
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L233) `VOID SetFoldID( INT nID )` → [`SetFoldID`](../../../symbols/fb.md#sym-fb134f6885f743796d533e189fd257cb82031dbe)
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L234) `INT GetFoldID()` → [`GetFoldID`](../../../symbols/5d.md#sym-5d0fc8eff2f0cd3ff80718940f983e18843f019d)

### INTERFACE_CFG — [L20–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L20-L23)

`INTERFACE_CFG() : dwAlignFlag(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SetControlNameEx — [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L33)

`void SetControlNameEx( const char* strControlName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L33) **assignment_expression** `m_strControlName = strControlName`

### SetUseRender — [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L37)

`void SetUseRender( BOOL bUseRender )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L37) **assignment_expression** `m_bUseRender = bUseRender`

### IsUseRender — [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L38)

`BOOL IsUseRender()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L38) **return_statement** `return m_bUseRender;`

### IsNoRender — [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L39)

`BOOL IsNoRender()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L39) **binary_expression** `!m_bVisible \|\| !m_bUseRender`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L39) **return_statement** `return !m_bVisible \|\| !m_bUseRender;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L39) **unary_expression** `!m_bUseRender`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L39) **unary_expression** `!m_bVisible`

### SetTexture — [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L69)

`void SetTexture( LPDIRECT3DTEXTUREQ pTexture )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L69) **assignment_expression** `m_pTexture = pTexture`

### GetTexturePos — [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L71)

`const UIRECT& GetTexturePos() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L71) **return_statement** `return m_rcTexurePos;`

### SetFadeTime — [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L73)

`void SetFadeTime( float fFadeLimitTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L73) **assignment_expression** `m_fFadeLimitTime = fFadeLimitTime`

### GetFadeElapsedTime — [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L74)

`float GetFadeElapsedTime()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L74) **return_statement** `return m_fFadeElapsedTime;`

### SetBeginAlpha — [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L77)

`void SetBeginAlpha ( DWORD dwAlpha )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L77) **assignment_expression** `m_dwBeginAlpha = dwAlpha`

### SetGlobalPos — [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L80)

`void SetGlobalPos( int wIndex, const D3DXVECTOR2& vPos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L80) **assignment_expression** `m_UIVertex[wIndex] = vPos`

### SetLocalPos — [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L84)

`void SetLocalPos( const UIRECT& rcLocalPosNew )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L84) **assignment_expression** `m_rcLocalPos = rcLocalPosNew`

### GetGlobalPos — [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L87)

`const UIRECT& GetGlobalPos() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L87) **return_statement** `return m_rcGlobalPos;`

### GetLocalPos — [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L88)

`const UIRECT& GetLocalPos () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L88) **return_statement** `return m_rcLocalPos;`

### GetProtectSize — [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L93)

`const D3DXVECTOR2& GetProtectSize() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L93) **return_statement** `return m_vProtectSize;`

### GetDiffuse — [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L100)

`const D3DCOLOR& GetDiffuse() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L100) **call_expression** `m_UIVertex[0].GetDiffuse()`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L100) **return_statement** `return m_UIVertex[0].GetDiffuse();`

### GetTransparentOption — [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L105)

`BOOL GetTransparentOption()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L105) **return_statement** `return m_bTransparency;`

### GetTextureName — [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L109)

`const CString& GetTextureName() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L109) **return_statement** `return m_strTextureName;`

### SetParent — [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L112)

`void SetParent( CUIControl* pParent )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L112) **assignment_expression** `m_pParent = pParent`

### GetParent — [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L113)

`CUIControl* GetParent()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L113) **return_statement** `return m_pParent;`

### GetMessageEx — [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L122)

`DWORD GetMessageEx ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L122) **return_statement** `return m_dwMsg;`

### AddMessageEx — [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L123)

`void AddMessageEx ( DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L123) **assignment_expression** `m_dwMsg \|= dwMsg`

### SetMessageEx — [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L124)

`void SetMessageEx ( DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L124) **assignment_expression** `m_dwMsg = dwMsg`

### ResetMessageEx — [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L125)

`virtual void ResetMessageEx ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L125) **assignment_expression** `m_dwMsg = 0`

### IsVisible — [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L129)

`BOOL IsVisible()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L129) **return_statement** `return m_bVisible;`

### GetVisibleRate — [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L136)

`float GetVisibleRate()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L136) **return_statement** `return m_fVisibleRate;`

### TranslateUIMessage — [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L140)

`virtual void TranslateUIMessage( UIGUID ControlID, DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### OneTimeSceneInit — [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L143)

`virtual HRESULT OneTimeSceneInit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L143) **return_statement** `return S_OK;`

### InvalidateDeviceObjects — [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L145)

`virtual HRESULT InvalidateDeviceObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L145) **return_statement** `return S_OK;`

### FrameMove — [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L149)

`virtual HRESULT FrameMove(LPDIRECT3DDEVICEQ pd3dDevice, float fTime,float fElapsedTime)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L149) **return_statement** `return S_OK;`

### FinalCleanup — [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L150)

`virtual HRESULT FinalCleanup()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L150) **return_statement** `return S_OK;`

### SetAlignFlag — [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L167)

`void SetAlignFlag( WORD wFlag )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L167) **assignment_expression** `m_wAlignFlag = wFlag`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L167) **call_expression** `CHECK_ALIGN_FLAG( m_wAlignFlag )`

### AddAlignFlag — [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L168)

`void AddAlignFlag( WORD wFlag )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L168) **assignment_expression** `m_wAlignFlag \|= wFlag`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L168) **call_expression** `CHECK_ALIGN_FLAG( m_wAlignFlag )`

### ResetAlignFlag — [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L169)

`void ResetAlignFlag()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L169) **assignment_expression** `m_wAlignFlag = UI_FLAG_DEFAULT`

### GetAlignFlag — [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L170)

`WORD GetAlignFlag()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L170) **return_statement** `return m_wAlignFlag;`

### SetNoUpdate — [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L174)

`void SetNoUpdate( BOOL bNoUpdate )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L174) **assignment_expression** `m_bNO_UPDATE = bNoUpdate`

### IsNoUpdate — [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L175)

`BOOL IsNoUpdate()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L175) **binary_expression** `!m_bVisible \|\| m_bNO_UPDATE`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L175) **return_statement** `return !m_bVisible \|\| m_bNO_UPDATE;`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L175) **unary_expression** `!m_bVisible`

### SetWndID — [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L178)

`void SetWndID( UIGUID WndID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L178) **assignment_expression** `m_WndID = WndID`

### GetWndID — [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L179)

`UIGUID GetWndID()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L179) **return_statement** `return m_WndID;`

### SetExclusiveControl — [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L216)

`virtual void SetExclusiveControl()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L216) **assignment_expression** `m_bExclusiveControl = TRUE`

### ResetExclusiveControl — [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L217)

`virtual void ResetExclusiveControl()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L217) **assignment_expression** `m_bExclusiveControl = FALSE`

### IsExclusiveSelfControl — [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L218)

`BOOL IsExclusiveSelfControl()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L218) **return_statement** `return m_bExclusiveControl;`

### IsExclusiveControl — [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L219)

`virtual BOOL IsExclusiveControl()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L219) **return_statement** `return m_bExclusiveControl;`

### SetFocusControl — [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L225)

`virtual void SetFocusControl()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L225) **assignment_expression** `m_bFocusControl = TRUE`

### ResetFocusControl — [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L226)

`virtual void ResetFocusControl()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L226) **assignment_expression** `m_bFocusControl = FALSE`

### IsFocusControl — [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L227)

`virtual BOOL IsFocusControl()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L227) **return_statement** `return m_bFocusControl;`

### SetFoldID — [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L233)

`VOID SetFoldID( INT nID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L233) **assignment_expression** `m_nFoldID = nID`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L233) **binary_expression** `nID > 0`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L233) **call_expression** `GASSERT( nID > 0 )`

### GetFoldID — [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L234)

`INT GetFoldID()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L234) **return_statement** `return m_nFoldID;`

## Global, member initializer and inline expression evidence
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L8) **init_declarator** `VERTEX_SIZE = 4`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L9) **init_declarator** `INDEX_SIZE = 6`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L10) **init_declarator** `TEXTURE_NAME_SIZE = 64`

## Call-name cross-reference candidates
- [`CHECK_ALIGN_FLAG`](../../../symbols/2b.md#sym-2b299334120167a3fa23b08d4e5eaef87a27705c): [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L167), [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L168)
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L233)
- [`GetDiffuse`](../../../symbols/2f.md#sym-2f5e00f452b4886fc496617c8251380b44cb0108): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L100)

## Lexical fallback (review macro or parser coverage)
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L44) `INVISIBLE_MODE = 0,`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L45) `FADEIN_MODE = 1,`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L46) `FADEOUT_MODE = 2,`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L47) `VISIBLE_MODE = 3`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L55) `void Create ( UIGUID WndID, const char* szControlKeyword, WORD wAlignFlag = UI_FLAG_DEFAULT );`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L56) `void CreateSub ( CUIControl* pParent, const char* szControlKeyword, WORD wAlignFlag = UI_FLAG_DEFAULT, UIGUID WndID = NO_ID );`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L58) `void CreateEx ( UIGUID WndID, const char* szControlKeyword );`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L59) `void CreateSubEx ( CUIControl* pParent, const char* szControlKeyword, UIGUID WndID = NO_ID );`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L114) `CUIControl* GetTopParent();`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h#L206) `CUIControl* m_pParent;`
