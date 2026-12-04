# RanSource/GameEmulator/GameEmulatorView.h

Source: [RanSource/GameEmulator/GameEmulatorView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h)

- Encoding: `utf-8-sig`; lines: 96
- Parsed function definitions: 1; syntax errors: 3
- Project membership: [RanSource/GameEmulator/GameEmulator.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulator.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L1) `D3DApp.h` — basename-candidate: [RanSource/Lib_Engine/DxFrame/d3dapp.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L5) `EmulatorData.h` — relative-exact: [RanSource/GameEmulator/EmulatorData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h)

## Types, fields, declarations, enumerators and macros
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L9) **struct_specifier** `SCHARDATA2`
- [L11–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L11-L90) **class_specifier** `CGameEmulatorView`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L14) **declaration** `CGameEmulatorView();`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L15) **field_declaration** `DECLARE_DYNCREATE(CGameEmulatorView)`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L18) **field_declaration** `BOOL m_bCreated;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L19) **field_declaration** `HCURSOR m_hCursorDefault;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L21) **field_declaration** `SCHARSET sCharacter;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L24) **field_declaration** `virtual void OnInitialUpdate();`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L25) **field_declaration** `virtual HRESULT FrameMove3DEnvironment();`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L26) **field_declaration** `virtual HRESULT Render3DEnvironment();`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L29) **field_declaration** `HRESULT ConfirmDevice( D3DCAPSQ*,DWORD,D3DFORMAT );`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L30) **field_declaration** `HRESULT OneTimeSceneInit();`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L31) **field_declaration** `HRESULT CreateObjects();`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L32) **field_declaration** `HRESULT InitDeviceObjects();`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L33) **field_declaration** `HRESULT RestoreDeviceObjects();`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L34) **field_declaration** `HRESULT FrameMove();`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L35) **field_declaration** `HRESULT Render();`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L36) **field_declaration** `HRESULT InvalidateDeviceObjects();`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L37) **field_declaration** `HRESULT DeleteDeviceObjects();`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L38) **field_declaration** `HRESULT FinalCleanup();`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L40) **field_declaration** `HRESULT RenderText();`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L53) **field_declaration** `void SetActive ( BOOL bActive );`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L56) **field_declaration** `virtual void PostNcDestroy();`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L57) **field_declaration** `virtual void OnActivateView(BOOL bActivate, CView* pActivateView, CView* pDeactiveView);`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L68) **field_declaration** `virtual void OnDraw(CDC* pDC);`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L69) **field_declaration** `virtual BOOL PreCreateWindow(CREATESTRUCT& cs);`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L74) **declaration** `virtual ~CGameEmulatorView();`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L76) **field_declaration** `virtual void AssertValid() const;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L77) **field_declaration** `virtual void Dump(CDumpContext& dc) const;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L84) **declaration** `DECLARE_MESSAGE_MAP()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L87) **field_declaration** `afx_msg void OnSize(UINT nType, int cx, int cy);`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L88) **field_declaration** `afx_msg BOOL OnSetCursor(CWnd* pWnd, UINT nHitTest, UINT message);`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L89) **field_declaration** `afx_msg void OnEmulatorRun();`

## Conditional compilation and directives
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L75) `#ifdef _DEBUG`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L78) `#endif`

## Function list
- [L41–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L41-L50) `HRESULT ReSizeWindow ( int cx, int cy )` → [`ReSizeWindow`](../../symbols/45.md#sym-45021ecaad17c227617247dab11f5167ca0dabb6)

### ReSizeWindow — [L41–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L41-L50)

`HRESULT ReSizeWindow ( int cx, int cy )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L43) **assignment_expression** `cx = 10`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L43) **binary_expression** `cx < 10`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L43) **if_statement** `if ( cx < 10 )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L44) **assignment_expression** `cy = 10`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L44) **binary_expression** `cy < 10`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L44) **if_statement** `if ( cy < 10 )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L46) **assignment_expression** `m_d3dpp.BackBufferWidth = cx`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L47) **assignment_expression** `m_d3dpp.BackBufferHeight = cy`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L49) **call_expression** `Resize3DEnvironment()`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L49) **return_statement** `return Resize3DEnvironment();`

## Call-name cross-reference candidates
- [`Resize3DEnvironment`](../../symbols/ad.md#sym-addafef309b416c3115b87714ef92ba4a3e2d6ff): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L49)

## Lexical fallback (review macro or parser coverage)
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L29) `HRESULT ConfirmDevice( D3DCAPSQ*,DWORD,D3DFORMAT );`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L57) `virtual void OnActivateView(BOOL bActivate, CView* pActivateView, CView* pDeactiveView);`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L68) `virtual void OnDraw(CDC* pDC);`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L88) `afx_msg BOOL OnSetCursor(CWnd* pWnd, UINT nHitTest, UINT message);`

## Parser issue locations
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L87) ERROR
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L88) ERROR
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h#L89) ERROR
