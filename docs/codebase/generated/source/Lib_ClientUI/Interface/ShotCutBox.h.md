# RanSource/Lib_ClientUI/Interface/ShotCutBox.h

Source: [RanSource/Lib_ClientUI/Interface/ShotCutBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h)

- Encoding: `cp949`; lines: 103
- Parsed function definitions: 12; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L3) `../Lib_Engine/GUInterface/UIGroup.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/UIGroup.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIGroup.h)

## Types, fields, declarations, enumerators and macros
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L6) **class_specifier** `CDCFontPar`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L7) **class_specifier** `CBasicCarrat`
- [L9–10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L9-L10) **preproc_def** `#define MAX_NOTSHOTKUT_KEY 23`
- [L11–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L11-L103) **class_specifier** `CShotCutBox`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L13) **field_declaration** `static const int nDEFAULT_LIMIT_INPUT;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L14) **field_declaration** `static const float fLINE_END_GAP;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L16) **field_declaration** `static UIGUID DEBUG_BEGIN_ID;`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L17) **field_declaration** `static UIGUID DEBUG_END_ID;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L20) **field_declaration** `bool m_bModeNative;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L21) **field_declaration** `bool m_bBeginEdit;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L22) **field_declaration** `bool m_bLimited;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L23) **field_declaration** `int m_nLimitInput;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L25) **field_declaration** `CD3DFontPar* m_pFont;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L26) **field_declaration** `CBasicCarrat* m_pCarrat;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L27) **field_declaration** `DWORD m_dwCarratDiffuse;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L29) **field_declaration** `CString m_strText;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L30) **field_declaration** `CString m_strRenderText;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L31) **field_declaration** `CString m_strRenderTextR;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L32) **field_declaration** `D3DXVECTOR2 m_vRenderPos;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L34) **field_declaration** `int m_nTabIndex;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L35) **field_declaration** `D3DCOLOR m_dwTextColor;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L36) **field_declaration** `bool m_bVALID_INPUT;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L39) **field_declaration** `BOOL m_bKeyInput;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L42) **field_declaration** `int m_xViewPos;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L43) **field_declaration** `int m_xInsertPos;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L44) **field_declaration** `int m_xInsertPosR;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L45) **field_declaration** `float m_fCarratPos;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L46) **field_declaration** `float m_fCaretSizeX;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L48) **field_declaration** `BYTE m_NotSetKey[MAX_NOTSHOTKUT_KEY];`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L51) **declaration** `CShotCutBox ();`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L52) **declaration** `virtual ~CShotCutBox ();`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L55) **field_declaration** `void CreateCarrat ( char* szCarrat, BOOL bUseRender, DWORD dwDiffuse );`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L56) **field_declaration** `void SetFont ( CD3DFontPar* pFont );`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L58) **field_declaration** `virtual void SetGlobalPos ( const UIRECT& rcPos );`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L59) **field_declaration** `virtual void SetGlobalPos ( const D3DXVECTOR2& vPos );`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L61) **field_declaration** `virtual void Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl );`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L62) **field_declaration** `virtual HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L64) **field_declaration** `void UpdateRenderText();`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L65) **field_declaration** `void UpdatePosition ();`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L67) **field_declaration** `void GetInsertPos();`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L68) **field_declaration** `void SetInsertPos();`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L70) **field_declaration** `void SetImpossableKey();`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L72) **field_declaration** `int MultiToWidePos( CString* strMulti, int iMultiPos );`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L73) **field_declaration** `int WideToMultiPos( CStringW* strWide, int iWidePos );`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L76) **field_declaration** `void FLUSH_STRING_BUFFER ();`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L77) **field_declaration** `void SET_STRING_BUFFER ( const char* pStr );`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L80) **field_declaration** `bool BeginEdit();`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L82) **field_declaration** `bool EndEdit();`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L83) **field_declaration** `void ClearEdit();`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L99) **field_declaration** `void SetEditString ( const CString& strInput );`

## Conditional compilation and directives
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L9) `#define MAX_NOTSHOTKUT_KEY 23`

## Function list
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L81) `bool IsBegin()` → [`IsBegin`](../../../symbols/a8.md#sym-a84e14cbb02a8fb8beb83487711b683054f084ef)
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L84) `bool IsLimited()` → [`IsLimited`](../../../symbols/8f.md#sym-8f8819818a41b3c14c0836ae3a8e04c98fb1794b)
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L85) `bool IsEmpty()` → [`IsEmpty`](../../../symbols/00.md#sym-002b9d3672a67b31dde384d5c82b77b20d5c5873)
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L88) `bool IsVALID_INPUT()` → [`IsVALID_INPUT`](../../../symbols/bc.md#sym-bce403f9a7d96ee489ae161d84f01d2912c0dafe)
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L90) `void SetLimitInput( int nLimitInput )` → [`SetLimitInput`](../../../symbols/2c.md#sym-2c1363ec30dea6a83177a0c8b71e3c96d5702446)
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L91) `int GetLimitInput()` → [`GetLimitInput`](../../../symbols/46.md#sym-4638b9bd90ab4768e567c2273423e05032355f60)
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L93) `bool IsMODE_NATIVE()` → [`IsMODE_NATIVE`](../../../symbols/c9.md#sym-c942c858a1456f8c43c962de2390066a3dbd01bd)
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L94) `void SetMODE_NATIVE( bool bNative )` → [`SetMODE_NATIVE`](../../../symbols/d4.md#sym-d408bbff30c8994d0425fbdfb5a43ecb4b02a23f)
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L96) `const CString& GetEditString() const` → [`GetEditString`](../../../symbols/09.md#sym-09079fad6952db96208899bf8a1683395b564c83)
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L97) `int GetEditLength()` → [`GetEditLength`](../../../symbols/91.md#sym-91d03155fe43779e1050f4562a1e21b74311882f)
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L101) `void SetTextColor( const D3DCOLOR& dwTextColor )` → [`SetTextColor`](../../../symbols/5c.md#sym-5cfe04ca3c9cfc2f93b6ed6fe29af49d7e630c53)
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L102) `const D3DCOLOR& GetTextColor () const` → [`GetTextColor`](../../../symbols/0d.md#sym-0d730b5bc5fcc5b7c0da6c4d5eec51d1df1d20a0)

### IsBegin — [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L81)

`bool IsBegin()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L81) **return_statement** `return m_bBeginEdit;`

### IsLimited — [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L84)

`bool IsLimited()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L84) **return_statement** `return m_bLimited;`

### IsEmpty — [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L85)

`bool IsEmpty()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L85) **call_expression** `m_strText.IsEmpty()`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L85) **return_statement** `return m_strText.IsEmpty();`

### IsVALID_INPUT — [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L88)

`bool IsVALID_INPUT()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L88) **return_statement** `return m_bVALID_INPUT;`

### SetLimitInput — [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L90)

`void SetLimitInput( int nLimitInput )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L90) **assignment_expression** `m_nLimitInput = nLimitInput`

### GetLimitInput — [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L91)

`int GetLimitInput()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L91) **return_statement** `return m_nLimitInput;`

### IsMODE_NATIVE — [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L93)

`bool IsMODE_NATIVE()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L93) **return_statement** `return m_bModeNative;`

### SetMODE_NATIVE — [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L94)

`void SetMODE_NATIVE( bool bNative )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L94) **assignment_expression** `m_bModeNative = bNative`

### GetEditString — [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L96)

`const CString& GetEditString() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L96) **return_statement** `return m_strText;`

### GetEditLength — [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L97)

`int GetEditLength()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L97) **call_expression** `m_strText.GetLength ()`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L97) **return_statement** `return m_strText.GetLength ();`

### SetTextColor — [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L101)

`void SetTextColor( const D3DCOLOR& dwTextColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L101) **assignment_expression** `m_dwTextColor = dwTextColor`

### GetTextColor — [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L102)

`const D3DCOLOR& GetTextColor () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L102) **return_statement** `return m_dwTextColor;`

## Call-name cross-reference candidates
- [`GetLength`](../../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L97)
- [`IsEmpty`](../../../symbols/00.md#sym-002b9d3672a67b31dde384d5c82b77b20d5c5873): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L85)

## Lexical fallback (review macro or parser coverage)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L25) `CD3DFontPar* m_pFont;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L26) `CBasicCarrat* m_pCarrat;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L55) `void CreateCarrat ( char* szCarrat, BOOL bUseRender, DWORD dwDiffuse );`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L56) `void SetFont ( CD3DFontPar* pFont );`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L72) `int MultiToWidePos( CString* strMulti, int iMultiPos );`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L73) `int WideToMultiPos( CStringW* strWide, int iWidePos );`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ShotCutBox.h#L77) `void SET_STRING_BUFFER ( const char* pStr );`
