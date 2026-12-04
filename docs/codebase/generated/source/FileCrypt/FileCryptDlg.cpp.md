# RanSource/FileCrypt/FileCryptDlg.cpp

Source: [RanSource/FileCrypt/FileCryptDlg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp)

- Encoding: `utf-8-sig`; lines: 244
- Parsed function definitions: 15; syntax errors: 0
- Project membership: [RanSource/FileCrypt/FileCrypt.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L1) `stdafx.h` — relative-exact: [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L6) `FileCrypt.h` — relative-exact: [RanSource/FileCrypt/FileCrypt.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L7) `FileCryptDlg.h` — relative-exact: [RanSource/FileCrypt/FileCryptDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L8) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L9) `ByteCrypt.h` — basename-candidate: [RanSource/Lib_Engine/Common/ByteCrypt.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/ByteCrypt.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L10) `.\filecryptdlg.h` — relative-casefold: [RanSource/FileCrypt/FileCryptDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h)

## Types, fields, declarations, enumerators and macros
- [L13–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L13-L14) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L12) `#ifdef _DEBUG`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L13) `#define new DEBUG_NEW`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L14) `#endif`

## Function list
- [L20–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L20-L27) `CFileCryptDlg::CFileCryptDlg(CWnd* pParent /*=NULL*/) : CDialog(CFileCryptDlg::IDD, pParent)` → [`CFileCryptDlg`](../../symbols/1d.md#sym-1d65d838b44d3cc5807a4df984f3574a05420de4)
- [L29–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L29-L33) `void CFileCryptDlg::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L50–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L50-L86) `BOOL CFileCryptDlg::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L92–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L92-L115) `void CFileCryptDlg::OnPaint()` → [`OnPaint`](../../symbols/84.md#sym-84e3dcb1fce4926a35d97c63ac37663200378fca)
- [L119–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L119-L122) `HCURSOR CFileCryptDlg::OnQueryDragIcon()` → [`OnQueryDragIcon`](../../symbols/d3.md#sym-d3ccdbec513bfee5526947c376d3199475ea5699)
- [L124–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L124-L146) `void CFileCryptDlg::InfoAdd( const char *szFormat, ... )` → [`InfoAdd`](../../symbols/a1.md#sym-a12c3ed92a336f0297d00e296efa53c106e3dce4)
- [L148–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L148-L151) `void CFileCryptDlg::InfoReset()` → [`InfoReset`](../../symbols/2e.md#sym-2e8903f1b60315d3b1d9b86de34e1f4cd93bf373)
- [L153–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L153-L172) `void CFileCryptDlg::SettingChange()` → [`SettingChange`](../../symbols/f8.md#sym-f8ead8a27d207f4cb97de120bc01b3c041d6c7c4)
- [L174–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L174-L177) `void CFileCryptDlg::OnCbnSelchangeCmbFiletype()` → [`OnCbnSelchangeCmbFiletype`](../../symbols/c4.md#sym-c47d324ce3dfdaafba26f17aae9d1d360e5a825f)
- [L179–200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L179-L200) `void CFileCryptDlg::OnBnClickedBtnInput()` → [`OnBnClickedBtnInput`](../../symbols/71.md#sym-71c33dc93c300308f67614b6dd36cdbeca7f8bdf)
- [L202–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L202-L223) `void CFileCryptDlg::OnBnClickedBtnOutput()` → [`OnBnClickedBtnOutput`](../../symbols/41.md#sym-41bea9b24d870ef24f09b274f20c7375b275365b)
- [L225–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L225-L229) `void CFileCryptDlg::OnBnClickedBtnInplace()` → [`OnBnClickedBtnInplace`](../../symbols/00.md#sym-0054a49fd2619b0055ebf741bd8248f832fff62f)
- [L231–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L231-L234) `void CFileCryptDlg::OnBnClickedBtnEncrypt()` → [`OnBnClickedBtnEncrypt`](../../symbols/55.md#sym-55405f847b7ee3f7b90b4fe72faee60d7940b030)
- [L236–239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L236-L239) `void CFileCryptDlg::OnBnClickedBtnDecrypt()` → [`OnBnClickedBtnDecrypt`](../../symbols/24.md#sym-24e7ac257859c83c801803880e209c89fabcb009)
- [L241–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L241-L244) `void CFileCryptDlg::OnCbnSelchangeCmbCrypttype()` → [`OnCbnSelchangeCmbCrypttype`](../../symbols/3e.md#sym-3edfad7114f93ac57450cc6810d4608e753686e5)

### CFileCryptDlg::CFileCryptDlg — [L20–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L20-L27)

`CFileCryptDlg::CFileCryptDlg(CWnd* pParent /*=NULL*/) : CDialog(CFileCryptDlg::IDD, pParent)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L23) **assignment_expression** `m_hIcon = AfxGetApp()->LoadIcon(IDR_MAINFRAME)`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L23) **call_expression** `AfxGetApp()`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L23) **call_expression** `AfxGetApp()->LoadIcon(IDR_MAINFRAME)`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L25) **assignment_expression** `m_strInputFolder = "<string>"`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L26) **assignment_expression** `m_strOutputFolder = "<string>"`

### CFileCryptDlg::DoDataExchange — [L29–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L29-L33)

`void CFileCryptDlg::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L31) **call_expression** `CDialog::DoDataExchange(pDX)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L32) **call_expression** `DDX_Control(pDX, IDC_EDIT_INFO, m_cEdit)`

### CFileCryptDlg::OnInitDialog — [L50–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L50-L86)

`BOOL CFileCryptDlg::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L52) **call_expression** `CDialog::OnInitDialog()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L56) **call_expression** `SetIcon(m_hIcon, TRUE)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L57) **call_expression** `SetIcon(m_hIcon, FALSE)`
- [L59–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L59-L68) **init_declarator** `strFileType[EMCRYPT_FILETYPE_SIZE] = { "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", }`
- [L70–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L70-L76) **init_declarator** `strBypassHeader[EMCRYPT_BYPASSHEADER_SIZE] = { "<string>", "<string>", "<string>", "<string>", }`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L78) **call_expression** `SetWin_Combo_Init( this, IDC_CMB_FILETYPE, strFileType, EMCRYPT_FILETYPE_SIZE )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L79) **call_expression** `SetWin_Combo_Init( this, IDC_CMB_BYPASSHEADER, strBypassHeader, EMCRYPT_BYPASSHEADER_SIZE )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L80) **call_expression** `SetWin_Combo_Init( this, IDC_CMB_CRYPTTYPE, BYTECRYPT::strCrypt, EMBYTECRYPT_SIZE )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L81) **call_expression** `BYTECRYPT::strCrypt[EMBYTECRYPT_RAN2].c_str()`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L81) **call_expression** `SetWin_Combo_Del( this, IDC_CMB_CRYPTTYPE, BYTECRYPT::strCrypt[EMBYTECRYPT_RAN2].c_str() )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L83) **call_expression** `SettingChange()`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L85) **return_statement** `return TRUE;`

### CFileCryptDlg::OnPaint — [L92–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L92-L115)

`void CFileCryptDlg::OnPaint()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L94) **call_expression** `IsIconic()`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L94) **if_statement** `if (IsIconic())`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L96) **init_declarator** `dc(this)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L98) **call_expression** `SendMessage(WM_ICONERASEBKGND, reinterpret_cast<WPARAM>(dc.GetSafeHdc()), 0)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L98) **call_expression** `dc.GetSafeHdc()`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L98) **call_expression** `reinterpret_cast<WPARAM>(dc.GetSafeHdc())`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L101) **call_expression** `GetSystemMetrics(SM_CXICON)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L101) **init_declarator** `cxIcon = GetSystemMetrics(SM_CXICON)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L102) **call_expression** `GetSystemMetrics(SM_CYICON)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L102) **init_declarator** `cyIcon = GetSystemMetrics(SM_CYICON)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L104) **call_expression** `GetClientRect(&rect)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L105) **binary_expression** `(rect.Width() - cxIcon + 1) / 2`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L105) **binary_expression** `rect.Width() - cxIcon`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L105) **binary_expression** `rect.Width() - cxIcon + 1`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L105) **call_expression** `rect.Width()`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L105) **init_declarator** `x = (rect.Width() - cxIcon + 1) / 2`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L106) **binary_expression** `(rect.Height() - cyIcon + 1) / 2`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L106) **binary_expression** `rect.Height() - cyIcon`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L106) **binary_expression** `rect.Height() - cyIcon + 1`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L106) **call_expression** `rect.Height()`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L106) **init_declarator** `y = (rect.Height() - cyIcon + 1) / 2`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L109) **call_expression** `dc.DrawIcon(x, y, m_hIcon)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L113) **call_expression** `CDialog::OnPaint()`

### CFileCryptDlg::OnQueryDragIcon — [L119–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L119-L122)

`HCURSOR CFileCryptDlg::OnQueryDragIcon()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L121) **call_expression** `static_cast<HCURSOR>(m_hIcon)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L121) **return_statement** `return static_cast<HCURSOR>(m_hIcon);`

### CFileCryptDlg::InfoAdd — [L124–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L124-L146)

`void CFileCryptDlg::InfoAdd( const char *szFormat, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L127) **init_declarator** `szBuffer[256] = "<string>"`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L128) **call_expression** `va_start(argList, szFormat)`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L129) **call_expression** `StringCbVPrintf( szBuffer, 256, szFormat, argList )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L130) **call_expression** `va_end(argList)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L132) **call_expression** `m_cEdit.GetWindowTextLength()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L132) **init_declarator** `nlen = m_cEdit.GetWindowTextLength()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L134) **binary_expression** `m_cEdit.GetWindowTextLength() >= (int)m_cEdit.GetLimitText()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L134) **call_expression** `m_cEdit.GetLimitText()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L134) **call_expression** `m_cEdit.GetWindowTextLength()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L134) **cast_expression** `(int)m_cEdit.GetLimitText()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L134) **if_statement** `if ( m_cEdit.GetWindowTextLength() >= (int)m_cEdit.GetLimitText() )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L136) **call_expression** `m_cEdit.GetWindowTextLength()`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L136) **call_expression** `m_cEdit.SetSel( 0 , m_cEdit.GetWindowTextLength() )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L138) **call_expression** `m_cEdit.SetSel( nlen, nlen )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L141) **call_expression** `m_cEdit.ReplaceSel( szBuffer )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L143) **assignment_expression** `nlen = m_cEdit.GetWindowTextLength()`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L143) **call_expression** `m_cEdit.GetWindowTextLength()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L144) **call_expression** `m_cEdit.SetSel( nlen, nlen )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L145) **call_expression** `m_cEdit.ReplaceSel( "<string>" )`

### CFileCryptDlg::InfoReset — [L148–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L148-L151)

`void CFileCryptDlg::InfoReset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L150) **call_expression** `m_cEdit.SetWindowTextA( "<string>" )`

### CFileCryptDlg::SettingChange — [L153–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L153-L172)

`void CFileCryptDlg::SettingChange()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L155) **call_expression** `GetWin_Combo_Sel( this, IDC_CMB_FILETYPE)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L155) **call_expression** `static_cast<EMCRYPT_FILETYPE>( GetWin_Combo_Sel( this, IDC_CMB_FILETYPE) )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L155) **init_declarator** `emFileType = static_cast<EMCRYPT_FILETYPE>( GetWin_Combo_Sel( this, IDC_CMB_FILETYPE) )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L156) **binary_expression** `emFileType == EMCRYPT_FILETYPE_STREAMFILE`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L156) **init_declarator** `bStreamFile = ( emFileType == EMCRYPT_FILETYPE_STREAMFILE )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L157) **binary_expression** `emFileType == EMCRYPT_FILETYPE_STREAMFILE_R2`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L157) **init_declarator** `bStreamFileR2 = ( emFileType == EMCRYPT_FILETYPE_STREAMFILE_R2 )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L158) **binary_expression** `emFileType == EMCRYPT_FILETYPE_ANIMFILE`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L158) **init_declarator** `bStreamAnimation = ( emFileType == EMCRYPT_FILETYPE_ANIMFILE )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L160) **call_expression** `SetWin_Enable( this, IDC_STATIC_ENCODETYPE, bStreamFile )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L161) **call_expression** `SetWin_Enable( this, IDC_STATIC_BYPASSHEADER, bStreamFile )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L162) **call_expression** `SetWin_Enable( this, IDC_CMB_BYPASSHEADER, bStreamFile )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L163) **call_expression** `SetWin_Enable( this, IDC_CMB_CRYPTTYPE, bStreamFile )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L164) **call_expression** `SetWin_Enable( this, IDC_CHECK_CONVERT_ENCRYPT, bStreamFileR2 )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L166) **call_expression** `SetWin_Text( this, IDC_EDIT_INPUT, m_strInputFolder.c_str() )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L166) **call_expression** `m_strInputFolder.c_str()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L167) **call_expression** `SetWin_Text( this, IDC_EDIT_OUTPUT, m_strOutputFolder.c_str() )`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L167) **call_expression** `m_strOutputFolder.c_str()`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L169) **binary_expression** `m_strInputFolder.size() > 0`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L169) **call_expression** `BOOL( m_strInputFolder.size() > 0 )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L169) **call_expression** `SetWin_Enable( this, IDC_BTN_INPLACE, BOOL( m_strInputFolder.size() > 0 ) )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L169) **call_expression** `m_strInputFolder.size()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L170) **binary_expression** `m_strInputFolder.size() > 0`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L170) **binary_expression** `m_strInputFolder.size() > 0 && m_strOutputFolder.size() > 0`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L170) **binary_expression** `m_strInputFolder.size() > 0 && m_strOutputFolder.size() > 0 && !bStreamFileR2`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L170) **binary_expression** `m_strOutputFolder.size() > 0`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L170) **call_expression** `BOOL( m_strInputFolder.size() > 0 && m_strOutputFolder.size() > 0 && !bStreamFileR2 )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L170) **call_expression** `SetWin_Enable( this, IDC_BTN_ENCRYPT, BOOL( m_strInputFolder.size() > 0 && m_strOutputFolder.size() > 0 && !bStreamFileR2 ) )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L170) **call_expression** `m_strInputFolder.size()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L170) **call_expression** `m_strOutputFolder.size()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L170) **unary_expression** `!bStreamFileR2`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L171) **binary_expression** `m_strInputFolder.size() > 0`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L171) **binary_expression** `m_strInputFolder.size() > 0 && m_strOutputFolder.size() > 0`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L171) **binary_expression** `m_strInputFolder.size() > 0 && m_strOutputFolder.size() > 0 && !bStreamAnimation`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L171) **binary_expression** `m_strOutputFolder.size() > 0`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L171) **call_expression** `BOOL( m_strInputFolder.size() > 0 && m_strOutputFolder.size() > 0 && !bStreamAnimation )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L171) **call_expression** `SetWin_Enable( this, IDC_BTN_DECRYPT, BOOL( m_strInputFolder.size() > 0 && m_strOutputFolder.size() > 0 && !bStreamAnimation ) )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L171) **call_expression** `m_strInputFolder.size()`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L171) **call_expression** `m_strOutputFolder.size()`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L171) **unary_expression** `!bStreamAnimation`

### CFileCryptDlg::OnCbnSelchangeCmbFiletype — [L174–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L174-L177)

`void CFileCryptDlg::OnCbnSelchangeCmbFiletype()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L176) **call_expression** `SettingChange()`

### CFileCryptDlg::OnBnClickedBtnInput — [L179–200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L179-L200)

`void CFileCryptDlg::OnBnClickedBtnInput()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L182) **call_expression** `ZeroMemory(&biInput, sizeof(BROWSEINFO))`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L182) **sizeof_expression** `sizeof(BROWSEINFO)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L183) **assignment_expression** `biInput.hwndOwner = m_hWnd`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L184) **assignment_expression** `biInput.lpszTitle = "<string>"`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L185) **assignment_expression** `biInput.pidlRoot = NULL`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L186) **assignment_expression** `biInput.ulFlags = BIF_DONTGOBELOWDOMAIN \| BIF_NEWDIALOGSTYLE \| BIF_EDITBOX \| BIF_NONEWFOLDERBUTTON \| BIF_RETURNFSANCESTORS \| BIF_RETURNONLYFSDIRS`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L186) **binary_expression** `BIF_DONTGOBELOWDOMAIN \| BIF_NEWDIALOGSTYLE`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L186) **binary_expression** `BIF_DONTGOBELOWDOMAIN \| BIF_NEWDIALOGSTYLE \| BIF_EDITBOX`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L186) **binary_expression** `BIF_DONTGOBELOWDOMAIN \| BIF_NEWDIALOGSTYLE \| BIF_EDITBOX \| BIF_NONEWFOLDERBUTTON`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L186) **binary_expression** `BIF_DONTGOBELOWDOMAIN \| BIF_NEWDIALOGSTYLE \| BIF_EDITBOX \| BIF_NONEWFOLDERBUTTON \| BIF_RETURNFSANCESTORS`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L186) **binary_expression** `BIF_DONTGOBELOWDOMAIN \| BIF_NEWDIALOGSTYLE \| BIF_EDITBOX \| BIF_NONEWFOLDERBUTTON \| BIF_RETURNFSANCESTORS \| BIF_RETURNONLYFSDIRS`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L187) **call_expression** `SHBrowseForFolder(&biInput)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L187) **init_declarator** `pidlFolderInput = SHBrowseForFolder(&biInput)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L188) **binary_expression** `pidlFolderInput == NULL`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L188) **if_statement** `if (pidlFolderInput == NULL)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L188) **return_statement** `return;`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L189) **init_declarator** `szPathInput[_MAX_PATH] = {0}`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L190) **call_expression** `SHGetPathFromIDList(pidlFolderInput, szPathInput)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L191) **assignment_expression** `m_strInputFolder = szPathInput`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L193) **binary_expression** `m_strInputFolder.size() >= 250`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L193) **call_expression** `m_strInputFolder.size()`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L193) **if_statement** `if ( m_strInputFolder.size() >= 250 )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L195) **call_expression** `InfoAdd( "<string>" )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L196) **assignment_expression** `m_strInputFolder = "<string>"`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L199) **call_expression** `SettingChange()`

### CFileCryptDlg::OnBnClickedBtnOutput — [L202–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L202-L223)

`void CFileCryptDlg::OnBnClickedBtnOutput()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L205) **call_expression** `ZeroMemory(&biOutput, sizeof(BROWSEINFO))`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L205) **sizeof_expression** `sizeof(BROWSEINFO)`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L206) **assignment_expression** `biOutput.hwndOwner = m_hWnd`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L207) **assignment_expression** `biOutput.lpszTitle = "<string>"`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L208) **assignment_expression** `biOutput.pidlRoot = NULL`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L209) **assignment_expression** `biOutput.ulFlags = BIF_DONTGOBELOWDOMAIN \| BIF_NEWDIALOGSTYLE \| BIF_EDITBOX \| BIF_NONEWFOLDERBUTTON \| BIF_RETURNFSANCESTORS \| BIF_RETURNONLYFSDIRS`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L209) **binary_expression** `BIF_DONTGOBELOWDOMAIN \| BIF_NEWDIALOGSTYLE`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L209) **binary_expression** `BIF_DONTGOBELOWDOMAIN \| BIF_NEWDIALOGSTYLE \| BIF_EDITBOX`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L209) **binary_expression** `BIF_DONTGOBELOWDOMAIN \| BIF_NEWDIALOGSTYLE \| BIF_EDITBOX \| BIF_NONEWFOLDERBUTTON`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L209) **binary_expression** `BIF_DONTGOBELOWDOMAIN \| BIF_NEWDIALOGSTYLE \| BIF_EDITBOX \| BIF_NONEWFOLDERBUTTON \| BIF_RETURNFSANCESTORS`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L209) **binary_expression** `BIF_DONTGOBELOWDOMAIN \| BIF_NEWDIALOGSTYLE \| BIF_EDITBOX \| BIF_NONEWFOLDERBUTTON \| BIF_RETURNFSANCESTORS \| BIF_RETURNONLYFSDIRS`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L210) **call_expression** `SHBrowseForFolder(&biOutput)`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L210) **init_declarator** `pidlFolderOutput = SHBrowseForFolder(&biOutput)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L211) **binary_expression** `pidlFolderOutput == NULL`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L211) **if_statement** `if (pidlFolderOutput == NULL)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L211) **return_statement** `return;`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L212) **init_declarator** `szPathOutput[_MAX_PATH] = {0}`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L213) **call_expression** `SHGetPathFromIDList(pidlFolderOutput, szPathOutput)`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L214) **assignment_expression** `m_strOutputFolder = szPathOutput`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L216) **binary_expression** `m_strOutputFolder.size() >= 220`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L216) **call_expression** `m_strOutputFolder.size()`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L216) **if_statement** `if ( m_strOutputFolder.size() >= 220 )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L218) **call_expression** `InfoAdd( "<string>" )`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L219) **assignment_expression** `m_strOutputFolder = "<string>"`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L222) **call_expression** `SettingChange()`

### CFileCryptDlg::OnBnClickedBtnInplace — [L225–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L225-L229)

`void CFileCryptDlg::OnBnClickedBtnInplace()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L227) **assignment_expression** `m_strOutputFolder = m_strInputFolder.c_str()`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L227) **call_expression** `m_strInputFolder.c_str()`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L228) **call_expression** `SettingChange()`

### CFileCryptDlg::OnBnClickedBtnEncrypt — [L231–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L231-L234)

`void CFileCryptDlg::OnBnClickedBtnEncrypt()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L233) **call_expression** `DoCrypt( TRUE )`

### CFileCryptDlg::OnBnClickedBtnDecrypt — [L236–239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L236-L239)

`void CFileCryptDlg::OnBnClickedBtnDecrypt()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L238) **call_expression** `DoCrypt( FALSE )`

### CFileCryptDlg::OnCbnSelchangeCmbCrypttype — [L241–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L241-L244)

`void CFileCryptDlg::OnCbnSelchangeCmbCrypttype()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Global, member initializer and inline expression evidence
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L35) **call_expression** `BEGIN_MESSAGE_MAP(CFileCryptDlg, CDialog)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L36) **call_expression** `ON_WM_PAINT()`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L37) **call_expression** `ON_WM_QUERYDRAGICON()`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L38) **call_expression** `ON_CBN_SELCHANGE(IDC_CMB_FILETYPE, OnCbnSelchangeCmbFiletype)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L39) **call_expression** `ON_BN_CLICKED(IDC_BTN_INPUT, OnBnClickedBtnInput)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L40) **call_expression** `ON_BN_CLICKED(IDC_BTN_OUTPUT, OnBnClickedBtnOutput)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L41) **call_expression** `ON_BN_CLICKED(IDC_BTN_INPLACE, OnBnClickedBtnInplace)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L42) **call_expression** `ON_BN_CLICKED(IDC_BTN_ENCRYPT, OnBnClickedBtnEncrypt)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L43) **call_expression** `ON_BN_CLICKED(IDC_BTN_DECRYPT, OnBnClickedBtnDecrypt)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L44) **call_expression** `ON_CBN_SELCHANGE(IDC_CMB_CRYPTTYPE, OnCbnSelchangeCmbCrypttype)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L45) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`AfxGetApp`](../../symbols/91.md#sym-917c122b17985a6337da5426aa2aa642e673f82f): [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L23)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L35)
- [`BOOL`](../../symbols/29.md#sym-292c7af4fff95bcd09dba6dcdd4b5f6d636b95c8): [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L169), [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L170), [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L171)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L32)
- [`DoCrypt`](../../symbols/7b.md#sym-7ba529f207cb5e7892fe960d53e0cd9d4d08a258): [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L233), [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L238)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L31)
- [`DrawIcon`](../../symbols/39.md#sym-39de99edaaf5fe8429dcfdd60f83f283827193ab): [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L109)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L45)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L104)
- [`GetLimitText`](../../symbols/dc.md#sym-dc5b7cfa57deb4d2a419200b0e5e2f4b408180b0): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L134)
- [`GetSafeHdc`](../../symbols/a5.md#sym-a584867380ca81f184e33ccf851b835816fedbd2): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L98)
- [`GetSystemMetrics`](../../symbols/65.md#sym-65bc621d9277c6960c961a2cf0670eb4aa0592c6): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L101), [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L102)
- [`GetWin_Combo_Sel`](../../symbols/3d.md#sym-3d550ced4e399c8ee52d09d1e7e3eb3d66153bed): [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L155)
- [`GetWindowTextLength`](../../symbols/51.md#sym-51edc178c257a4ac061fa9f53a84f1e560f0c5a8): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L132), [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L134), [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L136), [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L143)
- [`Height`](../../symbols/3f.md#sym-3f608b4935ead643d43b2642dc4ec863d170aa1d): [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L106)
- [`InfoAdd`](../../symbols/a1.md#sym-a12c3ed92a336f0297d00e296efa53c106e3dce4): [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L195), [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L218)
- [`IsIconic`](../../symbols/be.md#sym-beb1e0a143b8c79f476c5f7c97b58f84a7ffb2e3): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L94)
- [`LoadIcon`](../../symbols/41.md#sym-41a851195f60cc230a8ec1b666636f5fdae0bbf2): [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L23)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L39), [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L40), [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L41), [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L42), [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L43)
- [`ON_CBN_SELCHANGE`](../../symbols/f1.md#sym-f1887ad7bfdd53ec3d6bb26ef1ad04b58fe11d4e): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L38), [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L44)
- [`ON_WM_PAINT`](../../symbols/02.md#sym-02b6ecb8a862298071b40fb6742af155bded9287): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L36)
- [`ON_WM_QUERYDRAGICON`](../../symbols/91.md#sym-919bfc6934f48732cf559e36f2a9c62e171cf2de): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L37)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L52)
- [`OnPaint`](../../symbols/84.md#sym-84e3dcb1fce4926a35d97c63ac37663200378fca): [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L113)
- [`ReplaceSel`](../../symbols/90.md#sym-908d33f91584c4c4a856568c2ad56c68b33d3306): [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L141), [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L145)
- [`SHBrowseForFolder`](../../symbols/27.md#sym-274fe36156ed02b92792602ee80e315fb1d7fb50): [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L187), [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L210)
- [`SHGetPathFromIDList`](../../symbols/8c.md#sym-8c76b96e808cf892126bbe65ecc371f2fa452707): [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L190), [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L213)
- [`SendMessage`](../../symbols/7b.md#sym-7bcd7833fed3310c039d1f33a5cf588529356d43): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L98)
- [`SetIcon`](../../symbols/7f.md#sym-7facb23b66c919a81669ec3218cc17763f695d73): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L56), [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L57)
- [`SetSel`](../../symbols/2a.md#sym-2ace47ccca459052c7588f225227c5fb3cbdea36): [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L136), [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L138), [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L144)
- [`SetWin_Combo_Del`](../../symbols/e5.md#sym-e556aa7464a7437182126e047fb2a90b14bb4d43): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L81)
- [`SetWin_Combo_Init`](../../symbols/47.md#sym-47c7e4e32b2cc7b9f27b7eaaeaa6756458954709): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L78), [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L79), [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L80)
- [`SetWin_Enable`](../../symbols/c3.md#sym-c3f612b88cc05254fa28f89d7417287e8ef1f2e7): [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L160), [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L161), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L162), [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L163), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L164), [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L169), [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L170), [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L171)
- [`SetWin_Text`](../../symbols/6f.md#sym-6f785900ab05dff9aa7a7452af0e8d7107feb45f): [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L166), [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L167)
- [`SetWindowTextA`](../../symbols/e2.md#sym-e2fcaa46f8888cc1cc24d1bd5fad99275fc6eb63): [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L150)
- [`SettingChange`](../../symbols/f8.md#sym-f8ead8a27d207f4cb97de120bc01b3c041d6c7c4): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L83), [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L176), [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L199), [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L222), [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L228)
- [`StringCbVPrintf`](../../symbols/2d.md#sym-2d1077d265b0ab4b9c4b3d62f54e47ec71fceba1): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L129)
- [`Width`](../../symbols/a5.md#sym-a58ddf50c5ea5c03802da919dd5953bbf82ebd74): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L105)
- [`ZeroMemory`](../../symbols/1a.md#sym-1aa7847a2fd567615e40141f048cbb08dc3f794f): [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L182), [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L205)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L81), [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L166), [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L167), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L227)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L98)
- [`size`](../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L169), [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L170), [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L171), [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L193), [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L216)
- [`static_cast`](../../symbols/b0.md#sym-b07a87de0d75e1f3a716ff5035e105216d98e310): [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L121), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L155)
- [`va_end`](../../symbols/5a.md#sym-5a3ba1f41fca8224bf489cd8b80fbede9b391857): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L130)
- [`va_start`](../../symbols/de.md#sym-de59d14e3fe43a9f2e74cffa7e24dd9a0320e01d): [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L128)

## Lexical fallback (review macro or parser coverage)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L20) `CFileCryptDlg::CFileCryptDlg(CWnd* pParent )`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L29) `void CFileCryptDlg::DoDataExchange(CDataExchange* pDX)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L111) `else`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L124) `void CFileCryptDlg::InfoAdd( const char *szFormat, ... )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.cpp#L137) `}else{`
