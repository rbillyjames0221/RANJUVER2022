# RanSource/Lib_ClientUI/Interface/UIEditBox.h

Source: [RanSource/Lib_ClientUI/Interface/UIEditBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h)

- Encoding: `cp949`; lines: 134
- Parsed function definitions: 24; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L2) `UIGroup.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/UIGroup.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIGroup.h)

## Types, fields, declarations, enumerators and macros
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L5) **class_specifier** `CDCFontPar`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L6) **class_specifier** `CBasicCarrat`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L10) **enumerator** `EDIT_LEFT_ALIGN`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L11) **enumerator** `EDIT_CENTER_ALIGN`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L12) **enumerator** `EDIT_RIGHT_ALIGN`
- [L15–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L15-L134) **class_specifier** `CUIEditBox`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L17) **field_declaration** `static const int nDEFAULT_LIMIT_INPUT;`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L18) **field_declaration** `static const float fLINE_END_GAP;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L19) **field_declaration** `static const int nNOT_USE_MONEY_FORMAT;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L21) **field_declaration** `static UIGUID DEBUG_BEGIN_ID;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L22) **field_declaration** `static UIGUID DEBUG_END_ID;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L25) **field_declaration** `bool m_bModeNative;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L26) **field_declaration** `bool m_bBeginEdit;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L27) **field_declaration** `bool m_bLimited;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L28) **field_declaration** `int m_nLimitInput;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L30) **field_declaration** `CD3DFontPar* m_pFont;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L31) **field_declaration** `CBasicCarrat* m_pCarrat;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L32) **field_declaration** `DWORD m_dwCarratDiffuse;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L34) **field_declaration** `CString m_strText;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L35) **field_declaration** `CString m_strRenderText;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L36) **field_declaration** `CString m_strRenderTextR;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L37) **field_declaration** `D3DXVECTOR2 m_vRenderPos;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L39) **field_declaration** `int m_nTabIndex;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L40) **field_declaration** `BOOL m_bHide;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L41) **field_declaration** `bool m_bUseNumber;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L42) **field_declaration** `int m_nMoneyUNIT;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L43) **field_declaration** `CString m_strUNIT_SYMBOL;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L44) **field_declaration** `int m_nAlign;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L45) **field_declaration** `D3DCOLOR m_dwTextColor;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L46) **field_declaration** `bool m_bVALID_INPUT;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L47) **field_declaration** `bool m_bWideCarret;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L50) **field_declaration** `BOOL m_bMinusSign;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L51) **field_declaration** `BOOL m_bKeyInput;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L54) **field_declaration** `int m_xViewPos;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L55) **field_declaration** `int m_xInsertPos;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L56) **field_declaration** `int m_xInsertPosR;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L57) **field_declaration** `float m_fCarratPos;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L58) **field_declaration** `float m_fCaretSizeX;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L61) **declaration** `CUIEditBox ();`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L62) **declaration** `virtual ~CUIEditBox ();`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L65) **field_declaration** `void CreateCarrat ( char* szCarrat, BOOL bUseRender, DWORD dwDiffuse );`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L66) **field_declaration** `void SetFont ( CD3DFontPar* pFont );`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L68) **field_declaration** `virtual void SetGlobalPos ( const UIRECT& rcPos );`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L69) **field_declaration** `virtual void SetGlobalPos ( const D3DXVECTOR2& vPos );`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L71) **field_declaration** `virtual void Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl );`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L72) **field_declaration** `virtual HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L74) **field_declaration** `void UpdateRenderText();`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L75) **field_declaration** `void UpdatePosition ();`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L77) **field_declaration** `void GetInsertPos();`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L78) **field_declaration** `void SetInsertPos();`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L80) **field_declaration** `int MultiToWidePos( CString* strMulti, int iMultiPos );`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L81) **field_declaration** `int WideToMultiPos( CStringW* strWide, int iWidePos );`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L84) **field_declaration** `void FLUSH_STRING_BUFFER ();`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L85) **field_declaration** `void SET_STRING_BUFFER ( const char* pStr );`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L88) **field_declaration** `bool BeginEdit();`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L90) **field_declaration** `bool EndEdit();`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L91) **field_declaration** `void ClearEdit();`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L101) **field_declaration** `void DoMODE_TOGGLE();`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L108) **field_declaration** `void SetEditString ( const CString& strInput );`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L125) **field_declaration** `bool SET_MONEY_FORMAT( int nMoneyUNIT, const CString& strUNIT_SYMBOL = "<string>" );`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L127) **field_declaration** `CString GET_MONEY_SYMBOL();`

## Function list
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L89) `bool IsBegin()` → [`IsBegin`](../../../symbols/a8.md#sym-a84e14cbb02a8fb8beb83487711b683054f084ef)
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L92) `bool IsLimited()` → [`IsLimited`](../../../symbols/8f.md#sym-8f8819818a41b3c14c0836ae3a8e04c98fb1794b)
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L93) `bool IsEmpty()` → [`IsEmpty`](../../../symbols/00.md#sym-002b9d3672a67b31dde384d5c82b77b20d5c5873)
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L96) `bool IsVALID_INPUT()` → [`IsVALID_INPUT`](../../../symbols/bc.md#sym-bce403f9a7d96ee489ae161d84f01d2912c0dafe)
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L98) `void SetLimitInput( int nLimitInput )` → [`SetLimitInput`](../../../symbols/2c.md#sym-2c1363ec30dea6a83177a0c8b71e3c96d5702446)
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L99) `int GetLimitInput()` → [`GetLimitInput`](../../../symbols/46.md#sym-4638b9bd90ab4768e567c2273423e05032355f60)
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L102) `bool IsMODE_NATIVE()` → [`IsMODE_NATIVE`](../../../symbols/c9.md#sym-c942c858a1456f8c43c962de2390066a3dbd01bd)
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L103) `void SetMODE_NATIVE( bool bNative )` → [`SetMODE_NATIVE`](../../../symbols/d4.md#sym-d408bbff30c8994d0425fbdfb5a43ecb4b02a23f)
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L105) `const CString& GetEditString() const` → [`GetEditString`](../../../symbols/09.md#sym-09079fad6952db96208899bf8a1683395b564c83)
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L106) `int GetEditLength()` → [`GetEditLength`](../../../symbols/91.md#sym-91d03155fe43779e1050f4562a1e21b74311882f)
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L110) `void DisableKeyInput()` → [`DisableKeyInput`](../../../symbols/4e.md#sym-4ea6a666bc78c380919122ed98321fe7d040eace)
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L111) `void UsableKeyInput()` → [`UsableKeyInput`](../../../symbols/13.md#sym-134bffe06f028de93b532c65066095862e39c1c1)
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L114) `void SetMinusSign( BOOL bUse )` → [`SetMinusSign`](../../../symbols/6c.md#sym-6c68cd1aef567d559d478d3f3e1f2673ba693167)
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L116) `void SetTabIndex( int nTabIndex )` → [`SetTabIndex`](../../../symbols/de.md#sym-dea458fe23fe55835464b4011150ee48a39fe34c)
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L117) `int GetTabIndex( void )` → [`GetTabIndex`](../../../symbols/93.md#sym-93743c4459db8786961652d736c8789a3c8d2093)
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L119) `void SetHide( BOOL bHide )` → [`SetHide`](../../../symbols/f7.md#sym-f72f1cdfa30e4d8bd23d5f06ef0d1aa6d61ff007)
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L120) `BOOL IsHide()` → [`IsHide`](../../../symbols/5d.md#sym-5de7250356e492c0417475a54d6ba9a4d06d9f62)
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L122) `void DoUSE_NUMBER( bool bUse )` → [`DoUSE_NUMBER`](../../../symbols/9b.md#sym-9bb82137ade23a8de17f7793602d3dc709ac0afd)
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L123) `bool IsUSE_NUMBER()` → [`IsUSE_NUMBER`](../../../symbols/13.md#sym-1329e7c273c3ebf68b5a0a7296e6af2da388977d)
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L126) `int GET_MONEY_FORMAT()` → [`GET_MONEY_FORMAT`](../../../symbols/07.md#sym-07d988d98f78235837bd9066f97fccbfdd06c0fd)
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L129) `void SetTextColor( const D3DCOLOR& dwTextColor )` → [`SetTextColor`](../../../symbols/5c.md#sym-5cfe04ca3c9cfc2f93b6ed6fe29af49d7e630c53)
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L130) `const D3DCOLOR& GetTextColor () const` → [`GetTextColor`](../../../symbols/0d.md#sym-0d730b5bc5fcc5b7c0da6c4d5eec51d1df1d20a0)
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L132) `void SetAlign( int nAlign )` → [`SetAlign`](../../../symbols/8e.md#sym-8e221858a7303684cac244694cb555315bcb28e6)
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L133) `int GetAlign()` → [`GetAlign`](../../../symbols/de.md#sym-de8274f25a81f1743315d916d563a7f2601e2b1c)

### IsBegin — [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L89)

`bool IsBegin()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L89) **return_statement** `return m_bBeginEdit;`

### IsLimited — [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L92)

`bool IsLimited()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L92) **return_statement** `return m_bLimited;`

### IsEmpty — [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L93)

`bool IsEmpty()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L93) **call_expression** `m_strText.IsEmpty()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L93) **return_statement** `return m_strText.IsEmpty();`

### IsVALID_INPUT — [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L96)

`bool IsVALID_INPUT()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L96) **return_statement** `return m_bVALID_INPUT;`

### SetLimitInput — [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L98)

`void SetLimitInput( int nLimitInput )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L98) **assignment_expression** `m_nLimitInput = nLimitInput`

### GetLimitInput — [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L99)

`int GetLimitInput()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L99) **return_statement** `return m_nLimitInput;`

### IsMODE_NATIVE — [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L102)

`bool IsMODE_NATIVE()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L102) **return_statement** `return m_bModeNative;`

### SetMODE_NATIVE — [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L103)

`void SetMODE_NATIVE( bool bNative )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L103) **assignment_expression** `m_bModeNative = bNative`

### GetEditString — [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L105)

`const CString& GetEditString() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L105) **return_statement** `return m_strText;`

### GetEditLength — [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L106)

`int GetEditLength()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L106) **call_expression** `m_strText.GetLength ()`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L106) **return_statement** `return m_strText.GetLength ();`

### DisableKeyInput — [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L110)

`void DisableKeyInput()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L110) **assignment_expression** `m_bKeyInput = FALSE`

### UsableKeyInput — [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L111)

`void UsableKeyInput()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L111) **assignment_expression** `m_bKeyInput = TRUE`

### SetMinusSign — [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L114)

`void SetMinusSign( BOOL bUse )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L114) **assignment_expression** `m_bMinusSign = bUse`

### SetTabIndex — [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L116)

`void SetTabIndex( int nTabIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L116) **assignment_expression** `m_nTabIndex = nTabIndex`

### GetTabIndex — [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L117)

`int GetTabIndex( void )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L117) **return_statement** `return m_nTabIndex;`

### SetHide — [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L119)

`void SetHide( BOOL bHide )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L119) **assignment_expression** `m_bHide = bHide`

### IsHide — [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L120)

`BOOL IsHide()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L120) **return_statement** `return m_bHide;`

### DoUSE_NUMBER — [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L122)

`void DoUSE_NUMBER( bool bUse )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L122) **assignment_expression** `m_bUseNumber = bUse`

### IsUSE_NUMBER — [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L123)

`bool IsUSE_NUMBER()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L123) **return_statement** `return m_bUseNumber;`

### GET_MONEY_FORMAT — [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L126)

`int GET_MONEY_FORMAT()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L126) **return_statement** `return m_nMoneyUNIT;`

### SetTextColor — [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L129)

`void SetTextColor( const D3DCOLOR& dwTextColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L129) **assignment_expression** `m_dwTextColor = dwTextColor`

### GetTextColor — [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L130)

`const D3DCOLOR& GetTextColor () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L130) **return_statement** `return m_dwTextColor;`

### SetAlign — [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L132)

`void SetAlign( int nAlign )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L132) **assignment_expression** `m_nAlign = nAlign`

### GetAlign — [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L133)

`int GetAlign()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L133) **return_statement** `return m_nAlign;`

## Call-name cross-reference candidates
- [`GetLength`](../../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L106)
- [`IsEmpty`](../../../symbols/00.md#sym-002b9d3672a67b31dde384d5c82b77b20d5c5873): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L93)

## Lexical fallback (review macro or parser coverage)
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L30) `CD3DFontPar* m_pFont;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L31) `CBasicCarrat* m_pCarrat;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L65) `void CreateCarrat ( char* szCarrat, BOOL bUseRender, DWORD dwDiffuse );`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L66) `void SetFont ( CD3DFontPar* pFont );`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L80) `int MultiToWidePos( CString* strMulti, int iMultiPos );`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L81) `int WideToMultiPos( CStringW* strWide, int iWidePos );`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L85) `void SET_STRING_BUFFER ( const char* pStr );`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h#L125) `bool SET_MONEY_FORMAT( int nMoneyUNIT, const CString& strUNIT_SYMBOL = "<string>" );`
