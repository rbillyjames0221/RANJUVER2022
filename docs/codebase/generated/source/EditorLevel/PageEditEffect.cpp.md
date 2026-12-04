# RanSource/EditorLevel/PageEditEffect.cpp

Source: [RanSource/EditorLevel/PageEditEffect.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp)

- Encoding: `utf-8-sig`; lines: 263
- Parsed function definitions: 18; syntax errors: 0
- Project membership: [RanSource/EditorLevel/EditorLevel.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevel.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L5) `EditorLevel.h` — relative-exact: [RanSource/EditorLevel/EditorLevel.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevel.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L6) `PageEditEffect.h` — relative-exact: [RanSource/EditorLevel/PageEditEffect.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L7) `SheetWithTab.h` — relative-exact: [RanSource/EditorLevel/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/SheetWithTab.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L8) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L9) `EditorLevelView.h` — relative-exact: [RanSource/EditorLevel/EditorLevelView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L10) `GenerateName.h` — relative-exact: [RanSource/EditorLevel/GenerateName.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/GenerateName.h)

## Function list
- [L16–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L16-L26) `CPageEditEffect::CPageEditEffect(LOGFONT logfont) : CPropertyPage(CPageEditEffect::IDD) , m_pFont ( NULL ) , m_pGLLand( NULL ) , m_pEdit( NULL )` → [`CPageEditEffect`](../../symbols/4e.md#sym-4e62bc113011f6d7b331c085da62eb154e1a6fdf)
- [L28–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L28-L31) `CPageEditEffect::~CPageEditEffect()` → [`~CPageEditEffect`](../../symbols/28.md#sym-28588ad464374753c9584f9d4e61404bdca5f70c)
- [L33–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L33-L36) `void CPageEditEffect::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L52–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L52-L59) `BOOL CPageEditEffect::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L61–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L61-L76) `void CPageEditEffect::SetData( GLLandMan* pLand, PLANDEFF pEdit )` → [`SetData`](../../symbols/6a.md#sym-6a82d43ca75ef70c93a1820be4b687a728b8bdbd)
- [L78–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L78-L82) `void CPageEditEffect::ResetData()` → [`ResetData`](../../symbols/aa.md#sym-aa02a6dbeca24f6251b5a755fe8fc600b2882643)
- [L84–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L84-L89) `void CPageEditEffect::JumpTo( D3DXMATRIX sMat )` → [`JumpTo`](../../symbols/ae.md#sym-ae413c35bdc59364054438a6912ee5b79ef7aee6)
- [L91–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L91-L100) `void CPageEditEffect::InitUI( BOOL bENABLE )` → [`InitUI`](../../symbols/c3.md#sym-c36d32e7a45a675fb873985cd74a17395af6c6c1)
- [L102–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L102-L112) `void CPageEditEffect::DataShow()` → [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2)
- [L114–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L114-L142) `BOOL CPageEditEffect::DataSave()` → [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29)
- [L144–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L144-L151) `void CPageEditEffect::OnBnClickedButtonSave()` → [`OnBnClickedButtonSave`](../../symbols/db.md#sym-dbae0ed1b541f34592f8728bdb45a565f9018d08)
- [L153–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L153-L157) `void CPageEditEffect::OnBnClickedButtonClose()` → [`OnBnClickedButtonClose`](../../symbols/e5.md#sym-e5e5e5ee131d9b5b8c20c6ddb1f136ef7726fb60)
- [L159–217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L159-L217) `void CPageEditEffect::OnBnClickedButtonRegnew()` → [`OnBnClickedButtonRegnew`](../../symbols/6a.md#sym-6ac57deb0eaff5113b570d837831dac69c3a2cb5)
- [L219–224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L219-L224) `void CPageEditEffect::OnBnClickedButtonRestore()` → [`OnBnClickedButtonRestore`](../../symbols/27.md#sym-27df47de33518b46faea539fae43954a31148e98)
- [L226–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L226-L235) `void CPageEditEffect::OnBnClickedButtonOpeneffect()` → [`OnBnClickedButtonOpeneffect`](../../symbols/26.md#sym-26fdc6077750d1fd6c880ab74b54907200cbceed)
- [L237–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L237-L252) `void CPageEditEffect::OnBnClickedButtonCheck()` → [`OnBnClickedButtonCheck`](../../symbols/58.md#sym-58d2b0947e49b38404361702d6aa1c0ea450dbaf)
- [L254–258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L254-L258) `void CPageEditEffect::OnBnClickedButtonNew()` → [`OnBnClickedButtonNew`](../../symbols/9c.md#sym-9cf0e2e8b3a43931b7f8114f2315c27e21e4e7a4)
- [L260–263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L260-L263) `void CPageEditEffect::OnBnClickedButtonApply()` → [`OnBnClickedButtonApply`](../../symbols/3f.md#sym-3f0412b63937f4d6db536f5a5c9b45b64d9571ed)

### CPageEditEffect::CPageEditEffect — [L16–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L16-L26)

`CPageEditEffect::CPageEditEffect(LOGFONT logfont) : CPropertyPage(CPageEditEffect::IDD) , m_pFont ( NULL ) , m_pGLLand( NULL ) , m_pEdit( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L22) **call_expression** `D3DXMatrixIdentity( &m_matWorld_OLD )`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L23) **assignment_expression** `m_bDlgInit = FALSE`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L24) **assignment_expression** `m_pFont = new CFont()`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L24) **new_expression** `new CFont()`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L25) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`

### CPageEditEffect::~CPageEditEffect — [L28–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L28-L31)

`CPageEditEffect::~CPageEditEffect()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L30) **call_expression** `SAFE_DELETE ( m_pFont )`

### CPageEditEffect::DoDataExchange — [L33–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L33-L36)

`void CPageEditEffect::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L35) **call_expression** `CPropertyPage::DoDataExchange(pDX)`

### CPageEditEffect::OnInitDialog — [L52–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L52-L59)

`BOOL CPageEditEffect::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L54) **call_expression** `CPropertyPage::OnInitDialog()`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L55) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L56) **assignment_expression** `m_bDlgInit = TRUE`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L58) **return_statement** `return TRUE;`

### CPageEditEffect::SetData — [L61–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L61-L76)

`void CPageEditEffect::SetData( GLLandMan* pLand, PLANDEFF pEdit )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L63) **assignment_expression** `m_pGLLand = pLand`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L64) **assignment_expression** `m_pEdit = pEdit`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L66) **binary_expression** `m_pGLLand && m_pEdit`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L66) **if_statement** `if ( m_pGLLand && m_pEdit )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L68) **call_expression** `InitUI( TRUE )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L69) **call_expression** `DataShow()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L70) **call_expression** `JumpTo( m_pEdit->m_matWorld )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L71) **assignment_expression** `m_matWorld_OLD = m_pEdit->m_matWorld`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L72) **if_statement** `if ( m_pGLLand )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L73) **call_expression** `InitUI( FALSE )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L74) **call_expression** `EffectNameNew( m_pGLLand )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L74) **call_expression** `EffectNameNew( m_pGLLand ).c_str()`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L74) **call_expression** `SetWin_Text( this, IDC_EDIT_EFFECT_NAME, EffectNameNew( m_pGLLand ).c_str() )`

### CPageEditEffect::ResetData — [L78–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L78-L82)

`void CPageEditEffect::ResetData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L80) **assignment_expression** `m_pEdit = NULL`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L81) **assignment_expression** `m_pGLLand = NULL`

### CPageEditEffect::JumpTo — [L84–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L84-L89)

`void CPageEditEffect::JumpTo( D3DXMATRIX sMat )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L86) **call_expression** `D3DXVECTOR3( sMat._41, sMat._42, sMat._43 )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L86) **init_declarator** `vPos = D3DXVECTOR3( sMat._41, sMat._42, sMat._43 )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L87) **assignment_expression** `vPos.y += 10.0f`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L88) **call_expression** `DxViewPort::GetInstance()`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L88) **call_expression** `DxViewPort::GetInstance().CameraJump( vPos )`

### CPageEditEffect::InitUI — [L91–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L91-L100)

`void CPageEditEffect::InitUI( BOOL bENABLE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L93) **call_expression** `SetWin_Enable( this, IDC_BUTTON_REGNEW, !bENABLE )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L93) **unary_expression** `!bENABLE`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L94) **call_expression** `SetWin_Enable( this, IDC_BUTTON_RESTORE, bENABLE )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L95) **call_expression** `SetWin_Enable( this, IDC_BUTTON_SAVE, bENABLE )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L96) **call_expression** `SetWin_Enable( this, IDC_BUTTON_APPLY, bENABLE )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L98) **call_expression** `SetWin_Text( this, IDC_EDIT_EFFECT_NAME, "<string>" )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L99) **call_expression** `SetWin_Text( this, IDC_EDIT_EFFECT_FILE, "<string>" )`

### CPageEditEffect::DataShow — [L102–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L102-L112)

`void CPageEditEffect::DataShow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L104) **if_statement** `if ( !m_pGLLand )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L104) **return_statement** `return;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L104) **unary_expression** `!m_pGLLand`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L105) **if_statement** `if ( !m_pEdit )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L105) **return_statement** `return;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L105) **unary_expression** `!m_pEdit`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L107) **call_expression** `SetWin_Text( this, IDC_EDIT_EFFECT_NAME, m_pEdit->m_szName )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L108) **call_expression** `SetWin_Text( this, IDC_EDIT_EFFECT_FILE, m_pEdit->m_szFileName )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L110) **call_expression** `CEditorLevelView::GetView()`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L110) **call_expression** `CEditorLevelView::GetView()->EditMRSSet( TRUE )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L111) **call_expression** `CEditorLevelView::GetView()`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L111) **call_expression** `CEditorLevelView::GetView()->m_DxEditMRS.SetMatrix( &m_pEdit->m_matWorld )`

### CPageEditEffect::DataSave — [L114–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L114-L142)

`BOOL CPageEditEffect::DataSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L116) **if_statement** `if ( !m_pGLLand )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L116) **return_statement** `return FALSE;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L116) **unary_expression** `!m_pGLLand`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L117) **if_statement** `if ( !m_pEdit )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L117) **return_statement** `return FALSE;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L117) **unary_expression** `!m_pEdit`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L119) **call_expression** `GetWin_Text( this, IDC_EDIT_EFFECT_NAME )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L119) **init_declarator** `strNAME = GetWin_Text( this, IDC_EDIT_EFFECT_NAME )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L120) **call_expression** `GetWin_Text( this, IDC_EDIT_EFFECT_FILE )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L120) **init_declarator** `strFILE = GetWin_Text( this, IDC_EDIT_EFFECT_FILE )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L122) **binary_expression** `strNAME.size() <= 0`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L122) **call_expression** `strNAME.size()`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L122) **if_statement** `if ( strNAME.size() <= 0 )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L124) **call_expression** `CDebugSet::MsgBox( "<string>" )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L125) **return_statement** `return FALSE;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L128) **call_expression** `strNAME.c_str()`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L128) **call_expression** `strcmp( m_pEdit->m_szName, strNAME.c_str() )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L128) **if_statement** `if ( strcmp( m_pEdit->m_szName, strNAME.c_str() ) )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L130) **call_expression** `EffectNameCheck( m_pGLLand, strNAME.c_str() )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L130) **call_expression** `strNAME.c_str()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L130) **init_declarator** `bEXIST = EffectNameCheck( m_pGLLand, strNAME.c_str() )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L131) **if_statement** `if ( bEXIST )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L133) **call_expression** `CDebugSet::MsgBox("<string>", strNAME.c_str() )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L133) **call_expression** `strNAME.c_str()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L134) **return_statement** `return FALSE;`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L138) **call_expression** `CEditorLevelView::GetView()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L138) **call_expression** `CEditorLevelView::GetView()->Get3DDevice()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L138) **call_expression** `m_pEdit->SetEffect( (char*)strNAME.c_str(), m_pEdit->m_matWorld, strFILE.c_str(), CEditorLevelView::GetView()->Get3DDevice() )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L138) **call_expression** `strFILE.c_str()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L138) **call_expression** `strNAME.c_str()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L138) **cast_expression** `(char*)strNAME.c_str()`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L139) **call_expression** `m_pGLLand->BuildSingleEffTree()`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L141) **return_statement** `return TRUE;`

### CPageEditEffect::OnBnClickedButtonSave — [L144–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L144-L151)

`void CPageEditEffect::OnBnClickedButtonSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L146) **call_expression** `DataSave()`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L146) **if_statement** `if ( DataSave() )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L148) **if_statement** `if ( m_pSheetTab )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L149) **call_expression** `m_pSheetTab->PageActive( LEVELEDIT_PAGE_EFFECTLIST )`

### CPageEditEffect::OnBnClickedButtonClose — [L153–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L153-L157)

`void CPageEditEffect::OnBnClickedButtonClose()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L155) **if_statement** `if ( m_pSheetTab )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L156) **call_expression** `m_pSheetTab->PageActive( LEVELEDIT_PAGE_EFFECTLIST )`

### CPageEditEffect::OnBnClickedButtonRegnew — [L159–217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L159-L217)

`void CPageEditEffect::OnBnClickedButtonRegnew()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L161) **if_statement** `if ( !m_pGLLand )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L161) **return_statement** `return;`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L161) **unary_expression** `!m_pGLLand`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L163) **call_expression** `GetWin_Text( this, IDC_EDIT_EFFECT_NAME )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L163) **init_declarator** `strNAME = GetWin_Text( this, IDC_EDIT_EFFECT_NAME )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L164) **call_expression** `GetWin_Text( this, IDC_EDIT_EFFECT_FILE )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L164) **init_declarator** `strFILE = GetWin_Text( this, IDC_EDIT_EFFECT_FILE )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L166) **binary_expression** `strNAME.size() <= 0`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L166) **call_expression** `strNAME.size()`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L166) **if_statement** `if ( strNAME.size() <= 0 )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L168) **call_expression** `CDebugSet::MsgBox( "<string>" )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L169) **return_statement** `return;`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L172) **call_expression** `EffectNameCheck( m_pGLLand, strNAME.c_str() )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L172) **call_expression** `strNAME.c_str()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L172) **if_statement** `if ( EffectNameCheck( m_pGLLand, strNAME.c_str() ) )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L174) **call_expression** `CDebugSet::MsgBox("<string>", strNAME.c_str() )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L174) **call_expression** `strNAME.c_str()`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L175) **return_statement** `return;`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L178) **binary_expression** `strFILE.size() == 0`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L178) **call_expression** `strFILE.size()`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L178) **if_statement** `if ( strFILE.size() == 0 )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L180) **call_expression** `CDebugSet::MsgBox( "<string>" )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L181) **return_statement** `return;`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L184) **init_declarator** `pEFF = new DXLANDEFF`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L184) **new_expression** `new DXLANDEFF`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L186) **call_expression** `CEditorLevelView::GetView()`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L186) **init_declarator** `vPOS = CEditorLevelView::GetView()->m_vPos`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L188) **call_expression** `D3DXMatrixIdentity( &matNew )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L189) **call_expression** `D3DXMatrixTranslation ( &matNew, vPOS.x, vPOS.y, vPOS.z )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L191) **call_expression** `CEditorLevelView::GetView()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L191) **call_expression** `CEditorLevelView::GetView()->Get3DDevice()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L191) **call_expression** `pEFF->SetEffect( (char*)strNAME.c_str(), matNew, strFILE.c_str(), CEditorLevelView::GetView()->Get3DDevice() )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L191) **call_expression** `strFILE.c_str()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L191) **call_expression** `strNAME.c_str()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L191) **cast_expression** `(char*)strNAME.c_str()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L191) **init_declarator** `hr = pEFF->SetEffect( (char*)strNAME.c_str(), matNew, strFILE.c_str(), CEditorLevelView::GetView()->Get3DDevice() )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L192) **call_expression** `FAILED( hr )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L192) **if_statement** `if ( FAILED( hr ) )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L194) **call_expression** `SAFE_DELETE( pEFF )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L195) **call_expression** `CDebugSet::MsgBox( "<string>" )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L196) **return_statement** `return;`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L199) **call_expression** `m_pGLLand->AddLandEff( pEFF )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L200) **call_expression** `m_pGLLand->BuildSingleEffTree()`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L202) **assignment_expression** `m_pEdit = m_pGLLand->FindLandEff( pEFF->m_szName )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L202) **call_expression** `m_pGLLand->FindLandEff( pEFF->m_szName )`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L204) **binary_expression** `m_pGLLand && m_pEdit`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L204) **if_statement** `if ( m_pGLLand && m_pEdit )`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L206) **call_expression** `InitUI( TRUE )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L207) **call_expression** `DataShow()`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L208) **call_expression** `JumpTo( m_pEdit->m_matWorld )`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L209) **assignment_expression** `m_matWorld_OLD = m_pEdit->m_matWorld`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L213) **call_expression** `m_pGLLand->DelLandEff( pEFF )`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L214) **call_expression** `CDebugSet::MsgBox( "<string>" )`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L215) **return_statement** `return;`

### CPageEditEffect::OnBnClickedButtonRestore — [L219–224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L219-L224)

`void CPageEditEffect::OnBnClickedButtonRestore()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L221) **if_statement** `if ( !m_pGLLand )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L221) **return_statement** `return;`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L221) **unary_expression** `!m_pGLLand`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L222) **if_statement** `if ( !m_pEdit )`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L222) **return_statement** `return;`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L222) **unary_expression** `!m_pEdit`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L223) **assignment_expression** `m_pEdit->m_matWorld = m_matWorld_OLD`

### CPageEditEffect::OnBnClickedButtonOpeneffect — [L226–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L226-L235)

`void CPageEditEffect::OnBnClickedButtonOpeneffect()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L228) **init_declarator** `szFilter = "<string>"`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L229) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L229) **init_declarator** `dlg(TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L230) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxEffSinglePropGMan::GetInstance().GetPath ()`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L230) **call_expression** `DxEffSinglePropGMan::GetInstance()`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L230) **call_expression** `DxEffSinglePropGMan::GetInstance().GetPath ()`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L231) **binary_expression** `dlg.DoModal() == IDOK`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L231) **call_expression** `dlg.DoModal()`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L231) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L233) **call_expression** `SetWin_Text ( this, IDC_EDIT_EFFECT_FILE, dlg.GetFileName().GetString() )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L233) **call_expression** `dlg.GetFileName()`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L233) **call_expression** `dlg.GetFileName().GetString()`

### CPageEditEffect::OnBnClickedButtonCheck — [L237–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L237-L252)

`void CPageEditEffect::OnBnClickedButtonCheck()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L239) **if_statement** `if ( !m_pGLLand )`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L239) **return_statement** `return;`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L239) **unary_expression** `!m_pGLLand`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L240) **if_statement** `if ( !m_pEdit )`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L240) **return_statement** `return;`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L240) **unary_expression** `!m_pEdit`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L242) **call_expression** `GetWin_Text( this, IDC_EDIT_EFFECT_NAME )`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L242) **init_declarator** `strName = GetWin_Text( this, IDC_EDIT_EFFECT_NAME )`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L243) **call_expression** `strName.c_str()`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L243) **call_expression** `strcmp( m_pEdit->m_szName, strName.c_str() )`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L243) **if_statement** `if ( strcmp( m_pEdit->m_szName, strName.c_str() ) )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L245) **call_expression** `GateNameCheck( m_pGLLand, strName.c_str() )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L245) **call_expression** `strName.c_str()`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L245) **if_statement** `if ( GateNameCheck( m_pGLLand, strName.c_str() ) )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L247) **call_expression** `CDebugSet::MsgBox( "<string>", strName.c_str() )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L247) **call_expression** `strName.c_str()`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L249) **call_expression** `CDebugSet::MsgBox( "<string>", strName.c_str() )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L249) **call_expression** `strName.c_str()`

### CPageEditEffect::OnBnClickedButtonNew — [L254–258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L254-L258)

`void CPageEditEffect::OnBnClickedButtonNew()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L256) **if_statement** `if ( !m_pGLLand )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L256) **return_statement** `return;`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L256) **unary_expression** `!m_pGLLand`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L257) **call_expression** `EffectNameNew( m_pGLLand )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L257) **call_expression** `EffectNameNew( m_pGLLand ).c_str()`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L257) **call_expression** `SetWin_Text( this, IDC_EDIT_EFFECT_NAME, EffectNameNew( m_pGLLand ).c_str() )`

### CPageEditEffect::OnBnClickedButtonApply — [L260–263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L260-L263)

`void CPageEditEffect::OnBnClickedButtonApply()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L262) **call_expression** `DataSave()`

## Global, member initializer and inline expression evidence
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L14) **call_expression** `IMPLEMENT_DYNAMIC(CPageEditEffect, CPropertyPage)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L39) **call_expression** `BEGIN_MESSAGE_MAP(CPageEditEffect, CPropertyPage)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L40) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SAVE, OnBnClickedButtonSave)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L41) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CLOSE, OnBnClickedButtonClose)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L42) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_REGNEW, OnBnClickedButtonRegnew)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L43) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_RESTORE, OnBnClickedButtonRestore)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L44) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_OPENEFFECT, OnBnClickedButtonOpeneffect)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L45) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CHECK, OnBnClickedButtonCheck)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L46) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_NEW, OnBnClickedButtonNew)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L47) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_APPLY, OnBnClickedButtonApply)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L48) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`AddLandEff`](../../symbols/16.md#sym-16e0a9158272a6a0190083b567c373d75fdec34f): [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L199)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L39)
- [`BuildSingleEffTree`](../../symbols/0f.md#sym-0f9e928063467893dede6a19a97f8af2d46ea9cb): [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L139), [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L200)
- [`CameraJump`](../../symbols/f8.md#sym-f803d67a3cb302d5cf306c5c305ba14eb7d44e4c): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L88)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L55)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L25)
- [`D3DXMatrixIdentity`](../../symbols/3c.md#sym-3cc0174bbcd3452da521d34dadedd85701fac0af): [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L22), [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L188)
- [`D3DXMatrixTranslation`](../../symbols/0a.md#sym-0a102867bd768b96147070d652c9a8e22bb71b8f): [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L189)
- [`D3DXVECTOR3`](../../symbols/e4.md#sym-e461270ea9c28dcf7b1678cafebe413972ea086e): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L86)
- [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29): [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L146), [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L262)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L69), [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L207)
- [`DelLandEff`](../../symbols/b1.md#sym-b1a34864b7ec441edab4b2aff408eb48522b7d88): [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L213)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L35)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L231)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L48)
- [`EditMRSSet`](../../symbols/93.md#sym-93a920095c8a78da20b9ed3fe41959f3ec64bd06): [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L110)
- [`EffectNameCheck`](../../symbols/b4.md#sym-b46ba326bd711b5c59db4cf32ab840a0c8ebdd67): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L130), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L172)
- [`EffectNameNew`](../../symbols/29.md#sym-2912aa0c8cf2769e83208143fbc90a4437e40cb7): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L74), [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L257)
- [`FAILED`](../../symbols/8d.md#sym-8d33f3064fd0cf2aaa41f82a9b338d50cbbafde5): [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L192)
- [`FindLandEff`](../../symbols/27.md#sym-27644c8a67b7969faa4f896b99a59f96a0b716c2): [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L202)
- [`GateNameCheck`](../../symbols/47.md#sym-4717fded4df75d051dc58c4f4be3cb968c962305): [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L245)
- [`Get3DDevice`](../../symbols/5b.md#sym-5bb4ef4e7bf6da9789badfa860448562eefbf128): [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L138), [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L191)
- [`GetFileName`](../../symbols/05.md#sym-057c8cbb4d7ed63cadb52cca613d20c0ec2fbe4f): [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L233)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L88), [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L230)
- [`GetPath`](../../symbols/24.md#sym-241f3f5263723308529730fbb2229f7d5728b040): [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L230)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L233)
- [`GetView`](../../symbols/13.md#sym-139b2cc6a1d72b7b357de2e615f90f20d9873446): [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L110), [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L111), [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L138), [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L186), [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L191)
- [`GetWin_Text`](../../symbols/0a.md#sym-0aada5a3225ac4abc06d0a46426a8c6fe4677065): [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L119), [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L120), [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L163), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L164), [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L242)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L14)
- [`InitUI`](../../symbols/c3.md#sym-c36d32e7a45a675fb873985cd74a17395af6c6c1): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L68), [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L73), [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L206)
- [`JumpTo`](../../symbols/ae.md#sym-ae413c35bdc59364054438a6912ee5b79ef7aee6): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L70), [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L208)
- [`MsgBox`](../../symbols/81.md#sym-81efa52f20ba21bac9667c66dff561b537f4cf86): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L124), [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L133), [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L168), [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L174), [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L180), [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L195), [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L214), [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L247), [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L249)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L40), [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L41), [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L42), [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L43), [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L44), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L45), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L46), [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L47)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L54)
- [`PageActive`](../../symbols/c0.md#sym-c03bfe9147b42d1c5795c46a46399aea70c30bcb): [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L149), [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L156)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L30), [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L194)
- [`SetEffect`](../../symbols/d3.md#sym-d33ed5cb80a9857bd1aaf3b0458ad55ac48e8f1d): [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L138), [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L191)
- [`SetMatrix`](../../symbols/45.md#sym-450fa0ffcf76613dd4fdadc390c6a1a9e51cedfa): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L111)
- [`SetWin_Enable`](../../symbols/c3.md#sym-c3f612b88cc05254fa28f89d7417287e8ef1f2e7): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L93), [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L94), [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L95), [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L96)
- [`SetWin_Text`](../../symbols/6f.md#sym-6f785900ab05dff9aa7a7452af0e8d7107feb45f): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L74), [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L98), [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L99), [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L107), [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L108), [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L233), [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L257)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L74), [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L128), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L130), [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L133), [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L138), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L172), [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L174), [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L191), [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L243), [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L245), [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L247), [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L249), [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L257)
- [`size`](../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L122), [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L166), [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L178)
- [`strcmp`](../../symbols/32.md#sym-3289abc05c29277963cd4055ebe06c540bfdc397): [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L128), [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L243)

## Lexical fallback (review macro or parser coverage)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L33) `void CPageEditEffect::DoDataExchange(CDataExchange* pDX)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L61) `void CPageEditEffect::SetData( GLLandMan* pLand, PLANDEFF pEdit )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L211) `else`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditEffect.cpp#L248) `}else{`
