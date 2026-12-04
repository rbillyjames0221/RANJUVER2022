# RanSource/FileCrypt/FileCryptDlgCrypt.cpp — part 1

[Back to file index](FileCryptDlgCrypt.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L1) `stdafx.h` — relative-exact: [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L6) `FileCrypt.h` — relative-exact: [RanSource/FileCrypt/FileCrypt.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L7) `FileCryptDlg.h` — relative-exact: [RanSource/FileCrypt/FileCryptDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L8) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L9) `ByteCrypt.h` — basename-candidate: [RanSource/Lib_Engine/Common/ByteCrypt.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/ByteCrypt.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L10) `Rijndael.h` — basename-candidate: [RanSource/Lib_Engine/Common/Rijndael.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Rijndael.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L11) `StringFile.h` — basename-candidate: [RanSource/Lib_Engine/Common/StringFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringFile.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L12) `XMLEncrypt.h` — basename-candidate: [RanSource/Lib_Engine/Common/XMLEncrypt.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/XMLEncrypt.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L13) `MemoryTexture.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/MemoryTexture.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/MemoryTexture.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L14) `MemoryXFile.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/MemoryXFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/MemoryXFile.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L15) `SAnimation.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/SAnimation.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L16) `DxSkinAniMan.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/DxSkinAniMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniMan.h)


## Types, fields, declarations, enumerators and macros
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L19-L20) **preproc_def** `#define new DEBUG_NEW`


## Conditional compilation and directives
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L18) `#ifdef _DEBUG`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L19) `#define new DEBUG_NEW`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L20) `#endif`


## Function list
- [L22–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L22-L101) `void CFileCryptDlg::DoCrypt( BOOL bENCRYPT )` → [`DoCrypt`](../../symbols/7b.md#sym-7ba529f207cb5e7892fe960d53e0cd9d4d08a258)
- [L103–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L103-L165) `void CFileCryptDlg::TextEncrypt()` → [`TextEncrypt`](../../symbols/fb.md#sym-fbb7ceabea21c9709545497d959c2ca7abd889fb)
- [L167–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L167-L216) `void CFileCryptDlg::TextDecrypt()` → [`TextDecrypt`](../../symbols/0b.md#sym-0bd4df7e857629046bb4db166489eae654dc41c2)
- [L218–297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L218-L297) `void CFileCryptDlg::StreamEncrypt()` → [`StreamEncrypt`](../../symbols/7f.md#sym-7f0f6121fe2033dfe0f9365c7e6ce31f8e7148f2)
- [L299–378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L299-L378) `void CFileCryptDlg::StreamDecrypt()` → [`StreamDecrypt`](../../symbols/9c.md#sym-9c7af5e88f21d87855236e36a70cd1f94dc70f6e)
- [L380–463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L380-L463) `void CFileCryptDlg::StreamDecryptR2()` → [`StreamDecryptR2`](../../symbols/0b.md#sym-0b8508803673589347e220272298e36acbba47e5)
- [L465–521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L465-L521) `void CFileCryptDlg::XMLEncrypt()` → [`XMLEncrypt`](../../symbols/1f.md#sym-1ff20dc9273569441f71423ea0a2ca1de25dc48e)
- [L523–579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L523-L579) `void CFileCryptDlg::XMLDecrypt()` → [`XMLDecrypt`](../../symbols/64.md#sym-64887daf304bcbba001184d7aba0d536f983f798)
- [L582–622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L582-L622) `void CFileCryptDlg::TextureEncrypt()` → [`TextureEncrypt`](../../symbols/bd.md#sym-bdc8e89787cb2924fb2966d526215207321af32e)
- [L624–664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L624-L664) `void CFileCryptDlg::TextureDecrypt()` → [`TextureDecrypt`](../../symbols/56.md#sym-5600b6ef9ae7552f88fcffc23fcdd528642f7b7d)
- [L667–707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L667-L707) `void CFileCryptDlg::XFileEncrypt()` → [`XFileEncrypt`](../../symbols/33.md#sym-33101e2e56a45191ee09f7bc5772864d2d269e91)
- [L709–749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L709-L749) `void CFileCryptDlg::XFileDecrypt()` → [`XFileDecrypt`](../../symbols/77.md#sym-77a234190ebaf8cbf3fb99ce0d434af34da3139f)
- [L751–809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L751-L809) `void CFileCryptDlg::AniFileEncrypt()` → [`AniFileEncrypt`](../../symbols/31.md#sym-31982a58e490775934118a92739dc0c6c943e6df)


### CFileCryptDlg::DoCrypt — [L22–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L22-L101)

`void CFileCryptDlg::DoCrypt( BOOL bENCRYPT )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L24) **binary_expression** `m_strInputFolder.empty() \|\| m_strOutputFolder.empty()`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L24) **call_expression** `m_strInputFolder.empty()`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L24) **call_expression** `m_strOutputFolder.empty()`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L24) **if_statement** `if ( m_strInputFolder.empty() \|\| m_strOutputFolder.empty() )`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L26) **call_expression** `InfoAdd( "<string>", m_strInputFolder.c_str(), m_strOutputFolder.c_str() )`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L26) **call_expression** `m_strInputFolder.c_str()`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L26) **call_expression** `m_strOutputFolder.c_str()`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L27) **return_statement** `return;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L30) **call_expression** `InfoReset()`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L31) **call_expression** `InfoAdd( "<string>", m_strInputFolder.c_str() )`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L31) **call_expression** `m_strInputFolder.c_str()`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L33) **call_expression** `m_cTree.CreateTree( m_strInputFolder )`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L34) **call_expression** `m_cTree.IsEmpty()`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L34) **if_statement** `if( m_cTree.IsEmpty() )`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L36) **call_expression** `InfoAdd( "<string>", m_strInputFolder.c_str() )`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L36) **call_expression** `m_strInputFolder.c_str()`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L37) **return_statement** `return;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L40) **call_expression** `InfoAdd( "<string>", m_cTree.GetFileMap().size() )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L40) **call_expression** `m_cTree.GetFileMap()`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L40) **call_expression** `m_cTree.GetFileMap().size()`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L41) **call_expression** `InfoAdd( "<string>", m_strOutputFolder.c_str() )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L41) **call_expression** `m_strOutputFolder.c_str()`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L43) **call_expression** `GetWin_Combo_Sel( this, IDC_CMB_FILETYPE)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L43) **call_expression** `static_cast<EMCRYPT_FILETYPE>( GetWin_Combo_Sel( this, IDC_CMB_FILETYPE) )`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L43) **init_declarator** `emFileType = static_cast<EMCRYPT_FILETYPE>( GetWin_Combo_Sel( this, IDC_CMB_FILETYPE) )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L44) **switch_statement** `switch( emFileType )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L46) **case_statement** `case EMCRYPT_FILETYPE_TEXTFILE`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L48) **if_statement** `if ( bENCRYPT )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L49) **call_expression** `TextEncrypt()`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L51) **call_expression** `TextDecrypt()`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L52) **break_statement** `break;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L53) **case_statement** `case EMCRYPT_FILETYPE_STREAMFILE`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L55) **if_statement** `if ( bENCRYPT )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L56) **call_expression** `StreamEncrypt()`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L58) **call_expression** `StreamDecrypt()`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L59) **break_statement** `break;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L60) **case_statement** `case EMCRYPT_FILETYPE_STREAMFILE_R2`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L62) **if_statement** `if ( bENCRYPT )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L63) **call_expression** `InfoAdd( "<string>" )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L65) **call_expression** `StreamDecryptR2()`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L66) **break_statement** `break;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L68) **case_statement** `case EMCRYPT_FILETYPE_XMLCRYPT`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L70) **if_statement** `if ( bENCRYPT )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L71) **call_expression** `XMLEncrypt()`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L73) **call_expression** `XMLDecrypt()`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L74) **break_statement** `break;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L76) **case_statement** `case EMCRYPT_FILETYPE_TEXTURECRYPT`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L78) **if_statement** `if ( bENCRYPT )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L79) **call_expression** `TextureEncrypt()`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L81) **call_expression** `TextureDecrypt()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L82) **break_statement** `break;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L84) **case_statement** `case EMCRYPT_FILETYPE_XFILE_CRYPT`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L86) **if_statement** `if ( bENCRYPT )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L87) **call_expression** `XFileEncrypt()`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L89) **call_expression** `XFileDecrypt()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L90) **break_statement** `break;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L92) **case_statement** `case EMCRYPT_FILETYPE_ANIMFILE`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L94) **if_statement** `if ( bENCRYPT )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L95) **call_expression** `AniFileEncrypt()`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L97) **call_expression** `InfoAdd( "<string>" )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L98) **break_statement** `break;`


### CFileCryptDlg::TextEncrypt — [L103–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L103-L165)

`void CFileCryptDlg::TextEncrypt()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L105) **call_expression** `InfoAdd( "<string>" )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L107) **call_expression** `m_cTree.GetFileMap()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L107) **init_declarator** `mapFile = m_cTree.GetFileMap()`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L108) **init_declarator** `nSuccess = 0`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L109) **call_expression** `mapFile.size()`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L109) **cast_expression** `(int)mapFile.size()`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L109) **init_declarator** `nTotalFiles = (int)mapFile.size()`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L110) **call_expression** `mapFile.begin()`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L110) **init_declarator** `iter_start = mapFile.begin()`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L111) **call_expression** `mapFile.end()`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L111) **init_declarator** `iter_end = mapFile.end()`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L112) **binary_expression** `iter_start != iter_end`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L112) **for_statement** `for ( ; iter_start != iter_end; ++iter_start )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L112) **update_expression** `++iter_start`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L114) **init_declarator** `strInputFileName = (*iter_start).first`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L115) **init_declarator** `strInputFilePath = (*iter_start).second`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L116) **binary_expression** `m_strOutputFolder + "<string>"`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L116) **binary_expression** `m_strOutputFolder + "<string>" + strInputFileName`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L116) **init_declarator** `strOutputFile = m_strOutputFolder + "<string>" + strInputFileName`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L119) **call_expression** `strInputFilePath.c_str()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L119) **call_expression** `stringFile.Open ( strInputFilePath.c_str(), FALSE )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L119) **if_statement** `if ( !stringFile.Open ( strInputFilePath.c_str(), FALSE ) )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L119) **unary_expression** `!stringFile.Open ( strInputFilePath.c_str(), FALSE )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L121) **call_expression** `InfoAdd( "<string>", strInputFileName.c_str() )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L121) **call_expression** `strInputFileName.c_str()`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L122) **continue_statement** `continue;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L126) **call_expression** `stringFile.GetNextLine(strLine)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L126) **while_statement** `while ( stringFile.GetNextLine(strLine) )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L128) **assignment_expression** `strLine += "<string>"`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L129) **assignment_expression** `strTemp += strLine`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L132) **call_expression** `stringFile.Close()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L135) **binary_expression** `CRijndael::VERSION-1`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L135) **call_expression** `CRijndael::sm_Version[CRijndael::VERSION-1].c_str()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L135) **call_expression** `oRijndael.Initialize( CRijndael::VERSION, CRijndael::sm_Version[CRijndael::VERSION-1].c_str(), CRijndael::sm_KeyLength[CRijndael::VERSION-1] )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L137) **call_expression** `oRijndael.GetEncryptStringLength( strTemp )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L137) **init_declarator** `nLen = oRijndael.GetEncryptStringLength( strTemp )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L138) **init_declarator** `* szBuffer = new char[nLen]`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L138) **new_expression** `new char[nLen]`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L140) **call_expression** `oRijndael.EncryptEx( strTemp.GetString(), szBuffer, strTemp.GetLength() )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L140) **call_expression** `strTemp.GetLength()`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L140) **call_expression** `strTemp.GetString()`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L141) **init_declarator** `nVersion = CRijndael::VERSION`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L144) **binary_expression** `CFile::modeCreate\|CFile::modeWrite`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L144) **call_expression** `file.Open( strOutputFile.c_str(), CFile::modeCreate\|CFile::modeWrite )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L144) **call_expression** `strOutputFile.c_str()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L144) **if_statement** `if ( !file.Open( strOutputFile.c_str(), CFile::modeCreate\|CFile::modeWrite ) )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L144) **unary_expression** `!file.Open( strOutputFile.c_str(), CFile::modeCreate\|CFile::modeWrite )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L146) **call_expression** `InfoAdd( "<string>", strOutputFile.c_str() )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L146) **call_expression** `strOutputFile.c_str()`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L147) **delete_expression** `delete [] szBuffer`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L148) **continue_statement** `continue;`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L151) **call_expression** `file.Write( &nVersion, sizeof(int) )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L151) **sizeof_expression** `sizeof(int)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L152) **call_expression** `file.Write( szBuffer, nLen )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L153) **call_expression** `file.Close()`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L155) **delete_expression** `delete [] szBuffer`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L156) **update_expression** `nSuccess++`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L159) **call_expression** `InfoAdd( "<string>", nSuccess )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L161) **binary_expression** `nSuccess != nTotalFiles`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L161) **if_statement** `if ( nSuccess != nTotalFiles )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L163) **binary_expression** `nTotalFiles - nSuccess`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L163) **call_expression** `InfoAdd( "<string>", nTotalFiles - nSuccess )`


### CFileCryptDlg::TextDecrypt — [L167–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L167-L216)

`void CFileCryptDlg::TextDecrypt()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L169) **call_expression** `InfoAdd( "<string>" )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L171) **call_expression** `m_cTree.GetFileMap()`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L171) **init_declarator** `mapFile = m_cTree.GetFileMap()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L172) **init_declarator** `nSuccess = 0`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L173) **call_expression** `mapFile.size()`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L173) **cast_expression** `(int)mapFile.size()`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L173) **init_declarator** `nTotalFiles = (int)mapFile.size()`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L174) **call_expression** `mapFile.begin()`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L174) **init_declarator** `iter_start = mapFile.begin()`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L175) **call_expression** `mapFile.end()`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L175) **init_declarator** `iter_end = mapFile.end()`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L176) **binary_expression** `iter_start != iter_end`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L176) **for_statement** `for ( ; iter_start != iter_end; ++iter_start )`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L176) **update_expression** `++iter_start`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L178) **init_declarator** `strInputFileName = (*iter_start).first`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L179) **init_declarator** `strInputFilePath = (*iter_start).second`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L180) **binary_expression** `m_strOutputFolder + "<string>"`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L180) **binary_expression** `m_strOutputFolder + "<string>" + strInputFileName`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L180) **init_declarator** `strOutputFile = m_strOutputFolder + "<string>" + strInputFileName`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L183) **call_expression** `strInputFilePath.c_str()`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L183) **call_expression** `stringFile.Open ( strInputFilePath.c_str(), TRUE )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L183) **if_statement** `if ( !stringFile.Open ( strInputFilePath.c_str(), TRUE ) )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L183) **unary_expression** `!stringFile.Open ( strInputFilePath.c_str(), TRUE )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L185) **call_expression** `InfoAdd( "<string>", strInputFileName.c_str() )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L185) **call_expression** `strInputFileName.c_str()`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L186) **continue_statement** `continue;`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L190) **call_expression** `stringFile.GetNextLine(strLine)`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L190) **while_statement** `while ( stringFile.GetNextLine(strLine) )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L192) **assignment_expression** `strLine += "<string>"`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L193) **assignment_expression** `strTemp += strLine`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L196) **call_expression** `stringFile.Close()`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L199) **binary_expression** `CFile::modeCreate\|CFile::modeWrite`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L199) **call_expression** `file.Open( strOutputFile.c_str(), CFile::modeCreate\|CFile::modeWrite )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L199) **call_expression** `strOutputFile.c_str()`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L199) **if_statement** `if ( !file.Open( strOutputFile.c_str(), CFile::modeCreate\|CFile::modeWrite ) )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L199) **unary_expression** `!file.Open( strOutputFile.c_str(), CFile::modeCreate\|CFile::modeWrite )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L201) **call_expression** `InfoAdd( "<string>", strOutputFile.c_str() )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L201) **call_expression** `strOutputFile.c_str()`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L202) **continue_statement** `continue;`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L205) **call_expression** `file.Write( strTemp.GetString(), strTemp.GetLength() )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L205) **call_expression** `strTemp.GetLength()`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L205) **call_expression** `strTemp.GetString()`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L206) **call_expression** `file.Close()`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L207) **update_expression** `nSuccess++`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L210) **call_expression** `InfoAdd( "<string>", nSuccess )`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L212) **binary_expression** `nSuccess != nTotalFiles`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L212) **if_statement** `if ( nSuccess != nTotalFiles )`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L214) **binary_expression** `nTotalFiles - nSuccess`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L214) **call_expression** `InfoAdd( "<string>", nTotalFiles - nSuccess )`


### CFileCryptDlg::StreamEncrypt — [L218–297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L218-L297)

`void CFileCryptDlg::StreamEncrypt()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L220) **call_expression** `GetWin_Combo_Sel( this, IDC_CMB_CRYPTTYPE)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L220) **call_expression** `static_cast<EMBYTECRYPT>( GetWin_Combo_Sel( this, IDC_CMB_CRYPTTYPE) )`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L220) **init_declarator** `emByteCrypt = static_cast<EMBYTECRYPT>( GetWin_Combo_Sel( this, IDC_CMB_CRYPTTYPE) )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L221) **binary_expression** `emByteCrypt == EMBYTECRYPT_NONE`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L221) **if_statement** `if ( emByteCrypt == EMBYTECRYPT_NONE )`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L223) **call_expression** `InfoAdd( "<string>" )`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L224) **return_statement** `return;`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L227) **call_expression** `GetWin_Combo_Sel( this, IDC_CMB_BYPASSHEADER)`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L227) **call_expression** `static_cast<EMCRYPT_BYPASSHEADER>( GetWin_Combo_Sel( this, IDC_CMB_BYPASSHEADER) )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L227) **init_declarator** `emBypassHeader = static_cast<EMCRYPT_BYPASSHEADER>( GetWin_Combo_Sel( this, IDC_CMB_BYPASSHEADER) )`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L228) **init_declarator** `nBYPASS = 0`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L229) **binary_expression** `emBypassHeader == EMCRYPT_BYPASSHEADER_1`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L229) **if_statement** `if ( emBypassHeader == EMCRYPT_BYPASSHEADER_1 )`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L230) **assignment_expression** `nBYPASS = 128`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L231) **binary_expression** `emBypassHeader == EMCRYPT_BYPASSHEADER_2`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L231) **if_statement** `if ( emBypassHeader == EMCRYPT_BYPASSHEADER_2 )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L232) **assignment_expression** `nBYPASS = 132`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L233) **binary_expression** `emBypassHeader == EMCRYPT_BYPASSHEADER_3`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L233) **if_statement** `if ( emBypassHeader == EMCRYPT_BYPASSHEADER_3 )`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L234) **assignment_expression** `nBYPASS = 136`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L236) **call_expression** `BYTECRYPT::strCrypt[emByteCrypt].c_str()`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L236) **call_expression** `InfoAdd( "<string>", BYTECRYPT::strCrypt[emByteCrypt].c_str() )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L238) **call_expression** `m_cTree.GetFileMap()`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L238) **init_declarator** `mapFile = m_cTree.GetFileMap()`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L239) **init_declarator** `nSuccess = 0`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L240) **call_expression** `mapFile.size()`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L240) **cast_expression** `(int)mapFile.size()`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L240) **init_declarator** `nTotalFiles = (int)mapFile.size()`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L241) **call_expression** `mapFile.begin()`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L241) **init_declarator** `iter_start = mapFile.begin()`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L242) **call_expression** `mapFile.end()`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L242) **init_declarator** `iter_end = mapFile.end()`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L243) **binary_expression** `iter_start != iter_end`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L243) **for_statement** `for ( ; iter_start != iter_end; ++iter_start )`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L243) **update_expression** `++iter_start`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L245) **init_declarator** `strInputFileName = (*iter_start).first`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L246) **init_declarator** `strInputFilePath = (*iter_start).second`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L247) **binary_expression** `m_strOutputFolder + "<string>"`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L247) **binary_expression** `m_strOutputFolder + "<string>" + strInputFileName`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L247) **init_declarator** `strOutputFile = m_strOutputFolder + "<string>" + strInputFileName`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L249) **init_declarator** `* pFileInput = NULL`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L250) **assignment_expression** `pFileInput = fopen( strInputFilePath.c_str(), "<string>" )`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L250) **call_expression** `fopen( strInputFilePath.c_str(), "<string>" )`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L250) **call_expression** `strInputFilePath.c_str()`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L251) **if_statement** `if ( !pFileInput )`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L251) **unary_expression** `!pFileInput`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L253) **call_expression** `InfoAdd( "<string>", strInputFileName.c_str() )`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L253) **call_expression** `strInputFileName.c_str()`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L254) **continue_statement** `continue;`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L257) **call_expression** `fseek ( pFileInput, 0, SEEK_END )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L258) **call_expression** `ftell ( pFileInput )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L258) **init_declarator** `nSize = ftell ( pFileInput )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L259) **call_expression** `fseek ( pFileInput, 0, SEEK_SET )`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L261) **init_declarator** `* pBuffer = new BYTE[nSize]`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L261) **new_expression** `new BYTE[nSize]`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L262) **call_expression** `fread( pBuffer , sizeof(BYTE), nSize, pFileInput )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L262) **sizeof_expression** `sizeof(BYTE)`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L263) **call_expression** `fclose( pFileInput )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L265) **binary_expression** `nBYPASS >= nSize`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L265) **if_statement** `if ( nBYPASS >= nSize )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L267) **call_expression** `InfoAdd( "<string>", strInputFileName.c_str() )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L267) **call_expression** `strInputFileName.c_str()`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L268) **delete_expression** `delete[] pBuffer`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L269) **continue_statement** `continue;`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L272) **binary_expression** `(BYTE*)pBuffer+nBYPASS`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L272) **binary_expression** `nSize-nBYPASS`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L272) **call_expression** `BYTECRYPT::byte_encode( (BYTE*)pBuffer+nBYPASS, nSize-nBYPASS, emByteCrypt )`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L272) **cast_expression** `(BYTE*)pBuffer`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L274) **init_declarator** `* pFileOutput = NULL`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L275) **assignment_expression** `pFileOutput = fopen( strOutputFile.c_str(), "<string>" )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L275) **call_expression** `fopen( strOutputFile.c_str(), "<string>" )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L275) **call_expression** `strOutputFile.c_str()`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L276) **if_statement** `if ( !pFileOutput )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L276) **unary_expression** `!pFileOutput`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L278) **call_expression** `InfoAdd( "<string>", strOutputFile.c_str() )`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L278) **call_expression** `strOutputFile.c_str()`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L279) **delete_expression** `delete[] pBuffer`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L280) **continue_statement** `continue;`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L283) **call_expression** `fwrite( pBuffer, sizeof(BYTE), nSize, pFileOutput )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L283) **sizeof_expression** `sizeof(BYTE)`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L284) **call_expression** `fclose( pFileOutput )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L286) **delete_expression** `delete[] pBuffer`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L288) **update_expression** `nSuccess++`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L291) **call_expression** `InfoAdd( "<string>", nSuccess )`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L293) **binary_expression** `nSuccess != nTotalFiles`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L293) **if_statement** `if ( nSuccess != nTotalFiles )`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L295) **binary_expression** `nTotalFiles - nSuccess`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L295) **call_expression** `InfoAdd( "<string>", nTotalFiles - nSuccess )`


### CFileCryptDlg::StreamDecrypt — [L299–378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L299-L378)

`void CFileCryptDlg::StreamDecrypt()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L301) **call_expression** `GetWin_Combo_Sel( this, IDC_CMB_CRYPTTYPE)`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L301) **call_expression** `static_cast<EMBYTECRYPT>( GetWin_Combo_Sel( this, IDC_CMB_CRYPTTYPE) )`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L301) **init_declarator** `emByteCrypt = static_cast<EMBYTECRYPT>( GetWin_Combo_Sel( this, IDC_CMB_CRYPTTYPE) )`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L302) **binary_expression** `emByteCrypt == EMBYTECRYPT_NONE`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L302) **if_statement** `if ( emByteCrypt == EMBYTECRYPT_NONE )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L304) **call_expression** `InfoAdd( "<string>" )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L305) **return_statement** `return;`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L308) **call_expression** `GetWin_Combo_Sel( this, IDC_CMB_BYPASSHEADER)`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L308) **call_expression** `static_cast<EMCRYPT_BYPASSHEADER>( GetWin_Combo_Sel( this, IDC_CMB_BYPASSHEADER) )`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L308) **init_declarator** `emBypassHeader = static_cast<EMCRYPT_BYPASSHEADER>( GetWin_Combo_Sel( this, IDC_CMB_BYPASSHEADER) )`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L309) **init_declarator** `nBYPASS = 0`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L310) **binary_expression** `emBypassHeader == EMCRYPT_BYPASSHEADER_1`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L310) **if_statement** `if ( emBypassHeader == EMCRYPT_BYPASSHEADER_1 )`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L311) **assignment_expression** `nBYPASS = 128`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L312) **binary_expression** `emBypassHeader == EMCRYPT_BYPASSHEADER_2`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L312) **if_statement** `if ( emBypassHeader == EMCRYPT_BYPASSHEADER_2 )`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L313) **assignment_expression** `nBYPASS = 132`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L314) **binary_expression** `emBypassHeader == EMCRYPT_BYPASSHEADER_3`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L314) **if_statement** `if ( emBypassHeader == EMCRYPT_BYPASSHEADER_3 )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L315) **assignment_expression** `nBYPASS = 136`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L317) **call_expression** `BYTECRYPT::strCrypt[emByteCrypt].c_str()`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L317) **call_expression** `InfoAdd( "<string>", BYTECRYPT::strCrypt[emByteCrypt].c_str() )`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L319) **call_expression** `m_cTree.GetFileMap()`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L319) **init_declarator** `mapFile = m_cTree.GetFileMap()`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L320) **init_declarator** `nSuccess = 0`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L321) **call_expression** `mapFile.size()`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L321) **cast_expression** `(int)mapFile.size()`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L321) **init_declarator** `nTotalFiles = (int)mapFile.size()`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L322) **call_expression** `mapFile.begin()`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L322) **init_declarator** `iter_start = mapFile.begin()`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L323) **call_expression** `mapFile.end()`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L323) **init_declarator** `iter_end = mapFile.end()`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L324) **binary_expression** `iter_start != iter_end`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L324) **for_statement** `for ( ; iter_start != iter_end; ++iter_start )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L324) **update_expression** `++iter_start`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L326) **init_declarator** `strInputFileName = (*iter_start).first`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L327) **init_declarator** `strInputFilePath = (*iter_start).second`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L328) **binary_expression** `m_strOutputFolder + "<string>"`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L328) **binary_expression** `m_strOutputFolder + "<string>" + strInputFileName`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L328) **init_declarator** `strOutputFile = m_strOutputFolder + "<string>" + strInputFileName`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L330) **init_declarator** `* pFileInput = NULL`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L331) **assignment_expression** `pFileInput = fopen( strInputFilePath.c_str(), "<string>" )`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L331) **call_expression** `fopen( strInputFilePath.c_str(), "<string>" )`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L331) **call_expression** `strInputFilePath.c_str()`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L332) **if_statement** `if ( !pFileInput )`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L332) **unary_expression** `!pFileInput`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L334) **call_expression** `InfoAdd( "<string>", strInputFileName.c_str() )`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L334) **call_expression** `strInputFileName.c_str()`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L335) **continue_statement** `continue;`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L338) **call_expression** `fseek ( pFileInput, 0, SEEK_END )`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L339) **call_expression** `ftell ( pFileInput )`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L339) **init_declarator** `nSize = ftell ( pFileInput )`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L340) **call_expression** `fseek ( pFileInput, 0, SEEK_SET )`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L342) **init_declarator** `* pBuffer = new BYTE[nSize]`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L342) **new_expression** `new BYTE[nSize]`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L343) **call_expression** `fread( pBuffer , sizeof(BYTE), nSize, pFileInput )`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L343) **sizeof_expression** `sizeof(BYTE)`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L344) **call_expression** `fclose( pFileInput )`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L346) **binary_expression** `nBYPASS >= nSize`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L346) **if_statement** `if ( nBYPASS >= nSize )`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L348) **call_expression** `InfoAdd( "<string>", strInputFileName.c_str() )`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L348) **call_expression** `strInputFileName.c_str()`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L349) **delete_expression** `delete[] pBuffer`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L350) **continue_statement** `continue;`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L353) **binary_expression** `(BYTE*)pBuffer+nBYPASS`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L353) **binary_expression** `nSize-nBYPASS`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L353) **call_expression** `BYTECRYPT::byte_decode( (BYTE*)pBuffer+nBYPASS, nSize-nBYPASS, emByteCrypt )`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L353) **cast_expression** `(BYTE*)pBuffer`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L355) **init_declarator** `* pFileOutput = NULL`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L356) **assignment_expression** `pFileOutput = fopen( strOutputFile.c_str(), "<string>" )`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L356) **call_expression** `fopen( strOutputFile.c_str(), "<string>" )`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L356) **call_expression** `strOutputFile.c_str()`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L357) **if_statement** `if ( !pFileOutput )`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L357) **unary_expression** `!pFileOutput`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L359) **call_expression** `InfoAdd( "<string>", strOutputFile.c_str() )`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L359) **call_expression** `strOutputFile.c_str()`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L360) **delete_expression** `delete[] pBuffer`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L361) **continue_statement** `continue;`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L364) **call_expression** `fwrite( pBuffer, sizeof(BYTE), nSize, pFileOutput )`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L364) **sizeof_expression** `sizeof(BYTE)`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L365) **call_expression** `fclose( pFileOutput )`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L367) **delete_expression** `delete[] pBuffer`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L369) **update_expression** `nSuccess++`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L372) **call_expression** `InfoAdd( "<string>", nSuccess )`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L374) **binary_expression** `nSuccess != nTotalFiles`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L374) **if_statement** `if ( nSuccess != nTotalFiles )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L376) **binary_expression** `nTotalFiles - nSuccess`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L376) **call_expression** `InfoAdd( "<string>", nTotalFiles - nSuccess )`


### CFileCryptDlg::StreamDecryptR2 — [L380–463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L380-L463)

`void CFileCryptDlg::StreamDecryptR2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L382) **call_expression** `InfoAdd( "<string>" )`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L384) **call_expression** `GetWin_Check( this, IDC_CHECK_CONVERT_ENCRYPT )`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L384) **init_declarator** `bConvertCrypt = GetWin_Check( this, IDC_CHECK_CONVERT_ENCRYPT )`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L385) **call_expression** `m_cTree.GetFileMap()`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L385) **init_declarator** `mapFile = m_cTree.GetFileMap()`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L386) **init_declarator** `nSuccess = 0`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L387) **call_expression** `mapFile.size()`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L387) **cast_expression** `(int)mapFile.size()`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L387) **init_declarator** `nTotalFiles = (int)mapFile.size()`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L388) **call_expression** `mapFile.begin()`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L388) **init_declarator** `iter_start = mapFile.begin()`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L389) **call_expression** `mapFile.end()`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L389) **init_declarator** `iter_end = mapFile.end()`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L390) **binary_expression** `iter_start != iter_end`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L390) **for_statement** `for ( ; iter_start != iter_end; ++iter_start )`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L390) **update_expression** `++iter_start`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L392) **init_declarator** `strInputFileName = (*iter_start).first`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L393) **init_declarator** `strInputFilePath = (*iter_start).second`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L394) **binary_expression** `m_strOutputFolder + "<string>"`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L394) **binary_expression** `m_strOutputFolder + "<string>" + strInputFileName`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L394) **init_declarator** `strOutputFile = m_strOutputFolder + "<string>" + strInputFileName`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L396) **init_declarator** `* pFileInput = NULL`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L397) **assignment_expression** `pFileInput = fopen( strInputFilePath.c_str(), "<string>" )`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L397) **call_expression** `fopen( strInputFilePath.c_str(), "<string>" )`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L397) **call_expression** `strInputFilePath.c_str()`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L398) **if_statement** `if ( !pFileInput )`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L398) **unary_expression** `!pFileInput`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L400) **call_expression** `InfoAdd( "<string>", strInputFileName.c_str() )`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L400) **call_expression** `strInputFileName.c_str()`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L401) **continue_statement** `continue;`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L404) **call_expression** `fseek ( pFileInput, 0, SEEK_END )`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L405) **call_expression** `ftell ( pFileInput )`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L405) **init_declarator** `nSize = ftell ( pFileInput )`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L406) **call_expression** `fseek ( pFileInput, 0, SEEK_SET )`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L408) **init_declarator** `* pBuffer = new BYTE[nSize]`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L408) **new_expression** `new BYTE[nSize]`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L409) **call_expression** `fread( pBuffer , sizeof(BYTE), nSize, pFileInput )`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L409) **sizeof_expression** `sizeof(BYTE)`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L410) **call_expression** `fclose( pFileInput )`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L412) **binary_expression** `144 >= nSize`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L412) **if_statement** `if ( 144 >= nSize )`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L414) **call_expression** `InfoAdd( "<string>", strInputFileName.c_str() )`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L414) **call_expression** `strInputFileName.c_str()`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L415) **delete_expression** `delete[] pBuffer`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L416) **continue_statement** `continue;`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L419) **binary_expression** `132 >= nSize`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L419) **if_statement** `if ( 132 >= nSize )`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L421) **call_expression** `InfoAdd( "<string>", strInputFileName.c_str() )`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L421) **call_expression** `strInputFileName.c_str()`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L422) **delete_expression** `delete[] pBuffer`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L423) **continue_statement** `continue;`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L426) **binary_expression** `(BYTE*)pBuffer+132`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L426) **binary_expression** `nSize-132`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L426) **call_expression** `BYTECRYPT::byte_decode( (BYTE*)pBuffer+132, nSize-132, EMBYTECRYPT_RAN2 )`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L426) **cast_expression** `(BYTE*)pBuffer`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L430) **binary_expression** `nSize-12`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L430) **init_declarator** `nBufferNewSize = nSize-12`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L431) **init_declarator** `* pBufferNew = new BYTE[nBufferNewSize]`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L431) **new_expression** `new BYTE[nBufferNewSize]`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L432) **call_expression** `memcpy( pBufferNew, pBuffer, 132 )`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L433) **binary_expression** `nSize-144`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L433) **binary_expression** `pBuffer+144`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L433) **binary_expression** `pBufferNew+132`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L433) **call_expression** `memcpy( pBufferNew+132, pBuffer+144, nSize-144 )`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L435) **if_statement** `if ( bConvertCrypt )`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L436) **binary_expression** `(BYTE*)pBufferNew+132`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L436) **binary_expression** `nBufferNewSize-132`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L436) **call_expression** `BYTECRYPT::byte_encode( (BYTE*)pBufferNew+132, nBufferNewSize-132, EMBYTECRYPT_OLD )`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L436) **cast_expression** `(BYTE*)pBufferNew`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L438) **init_declarator** `* pFileOutput = NULL`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L439) **assignment_expression** `pFileOutput = fopen( strOutputFile.c_str(), "<string>" )`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L439) **call_expression** `fopen( strOutputFile.c_str(), "<string>" )`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L439) **call_expression** `strOutputFile.c_str()`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L440) **if_statement** `if ( !pFileOutput )`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L440) **unary_expression** `!pFileOutput`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L442) **call_expression** `InfoAdd( "<string>", strOutputFile.c_str() )`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L442) **call_expression** `strOutputFile.c_str()`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L443) **delete_expression** `delete[] pBuffer`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L444) **delete_expression** `delete[] pBufferNew`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L445) **continue_statement** `continue;`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L448) **call_expression** `fwrite( pBufferNew, sizeof(BYTE), nBufferNewSize, pFileOutput )`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L448) **sizeof_expression** `sizeof(BYTE)`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L449) **call_expression** `fclose( pFileOutput )`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L451) **delete_expression** `delete[] pBuffer`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L452) **delete_expression** `delete[] pBufferNew`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L454) **update_expression** `nSuccess++`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L457) **call_expression** `InfoAdd( "<string>", nSuccess )`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L459) **binary_expression** `nSuccess != nTotalFiles`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L459) **if_statement** `if ( nSuccess != nTotalFiles )`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L461) **binary_expression** `nTotalFiles - nSuccess`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L461) **call_expression** `InfoAdd( "<string>", nTotalFiles - nSuccess )`


### CFileCryptDlg::XMLEncrypt — [L465–521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L465-L521)

`void CFileCryptDlg::XMLEncrypt()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L467) **call_expression** `InfoAdd( "<string>" )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L469) **call_expression** `m_cTree.GetFileMap()`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L469) **init_declarator** `mapFile = m_cTree.GetFileMap()`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L470) **init_declarator** `nSuccess = 0`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L471) **call_expression** `mapFile.size()`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L471) **cast_expression** `(int)mapFile.size()`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L471) **init_declarator** `nTotalFiles = (int)mapFile.size()`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L472) **call_expression** `mapFile.begin()`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L472) **init_declarator** `iter_start = mapFile.begin()`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L473) **call_expression** `mapFile.end()`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L473) **init_declarator** `iter_end = mapFile.end()`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L474) **binary_expression** `iter_start != iter_end`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L474) **for_statement** `for ( ; iter_start != iter_end; ++iter_start )`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L474) **update_expression** `++iter_start`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L476) **init_declarator** `strInputFileName = (*iter_start).first`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L477) **init_declarator** `strInputFilePath = (*iter_start).second`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L478) **binary_expression** `m_strOutputFolder + "<string>"`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L478) **binary_expression** `m_strOutputFolder + "<string>" + strInputFileName`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L478) **init_declarator** `strOutputFile = m_strOutputFolder + "<string>" + strInputFileName`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L480) **init_declarator** `* pFileInput = NULL`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L481) **assignment_expression** `pFileInput = fopen( strInputFilePath.c_str(), "<string>" )`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L481) **call_expression** `fopen( strInputFilePath.c_str(), "<string>" )`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L481) **call_expression** `strInputFilePath.c_str()`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L482) **if_statement** `if ( !pFileInput )`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L482) **unary_expression** `!pFileInput`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L484) **call_expression** `InfoAdd( "<string>", strInputFileName.c_str() )`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L484) **call_expression** `strInputFileName.c_str()`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L485) **continue_statement** `continue;`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L488) **call_expression** `fseek ( pFileInput, 0, SEEK_END )`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L489) **call_expression** `ftell ( pFileInput )`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L489) **init_declarator** `nSize = ftell ( pFileInput )`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L490) **call_expression** `fseek ( pFileInput, 0, SEEK_SET )`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L492) **init_declarator** `* pBuffer = new BYTE[nSize]`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L492) **new_expression** `new BYTE[nSize]`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L493) **call_expression** `fread( pBuffer , sizeof(BYTE), nSize, pFileInput )`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L493) **sizeof_expression** `sizeof(BYTE)`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L494) **call_expression** `fclose( pFileInput )`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L496) **call_expression** `NS_XMLCRYPT::Encode( pBuffer, nSize )`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L498) **init_declarator** `* pFileOutput = NULL`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L499) **assignment_expression** `pFileOutput = fopen( strOutputFile.c_str(), "<string>" )`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L499) **call_expression** `fopen( strOutputFile.c_str(), "<string>" )`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L499) **call_expression** `strOutputFile.c_str()`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L500) **if_statement** `if ( !pFileOutput )`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L500) **unary_expression** `!pFileOutput`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L502) **call_expression** `InfoAdd( "<string>", strOutputFile.c_str() )`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L502) **call_expression** `strOutputFile.c_str()`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L503) **delete_expression** `delete[] pBuffer`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L504) **continue_statement** `continue;`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L507) **call_expression** `fwrite( pBuffer, sizeof(BYTE), nSize, pFileOutput )`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L507) **sizeof_expression** `sizeof(BYTE)`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L508) **call_expression** `fclose( pFileOutput )`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L510) **delete_expression** `delete[] pBuffer`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L512) **update_expression** `nSuccess++`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L515) **call_expression** `InfoAdd( "<string>", nSuccess )`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L517) **binary_expression** `nSuccess != nTotalFiles`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L517) **if_statement** `if ( nSuccess != nTotalFiles )`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L519) **binary_expression** `nTotalFiles - nSuccess`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L519) **call_expression** `InfoAdd( "<string>", nTotalFiles - nSuccess )`


### CFileCryptDlg::XMLDecrypt — [L523–579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L523-L579)

`void CFileCryptDlg::XMLDecrypt()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L525) **call_expression** `InfoAdd( "<string>" )`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L527) **call_expression** `m_cTree.GetFileMap()`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L527) **init_declarator** `mapFile = m_cTree.GetFileMap()`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L528) **init_declarator** `nSuccess = 0`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L529) **call_expression** `mapFile.size()`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L529) **cast_expression** `(int)mapFile.size()`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L529) **init_declarator** `nTotalFiles = (int)mapFile.size()`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L530) **call_expression** `mapFile.begin()`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L530) **init_declarator** `iter_start = mapFile.begin()`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L531) **call_expression** `mapFile.end()`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L531) **init_declarator** `iter_end = mapFile.end()`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L532) **binary_expression** `iter_start != iter_end`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L532) **for_statement** `for ( ; iter_start != iter_end; ++iter_start )`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L532) **update_expression** `++iter_start`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L534) **init_declarator** `strInputFileName = (*iter_start).first`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L535) **init_declarator** `strInputFilePath = (*iter_start).second`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L536) **binary_expression** `m_strOutputFolder + "<string>"`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L536) **binary_expression** `m_strOutputFolder + "<string>" + strInputFileName`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L536) **init_declarator** `strOutputFile = m_strOutputFolder + "<string>" + strInputFileName`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L538) **init_declarator** `* pFileInput = NULL`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L539) **assignment_expression** `pFileInput = fopen( strInputFilePath.c_str(), "<string>" )`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L539) **call_expression** `fopen( strInputFilePath.c_str(), "<string>" )`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L539) **call_expression** `strInputFilePath.c_str()`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L540) **if_statement** `if ( !pFileInput )`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L540) **unary_expression** `!pFileInput`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L542) **call_expression** `InfoAdd( "<string>", strInputFileName.c_str() )`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L542) **call_expression** `strInputFileName.c_str()`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L543) **continue_statement** `continue;`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L546) **call_expression** `fseek ( pFileInput, 0, SEEK_END )`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L547) **call_expression** `ftell ( pFileInput )`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L547) **init_declarator** `nSize = ftell ( pFileInput )`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L548) **call_expression** `fseek ( pFileInput, 0, SEEK_SET )`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L550) **init_declarator** `* pBuffer = new BYTE[nSize]`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L550) **new_expression** `new BYTE[nSize]`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L551) **call_expression** `fread( pBuffer , sizeof(BYTE), nSize, pFileInput )`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L551) **sizeof_expression** `sizeof(BYTE)`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L552) **call_expression** `fclose( pFileInput )`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L554) **call_expression** `NS_XMLCRYPT::Decode( pBuffer, nSize )`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L556) **init_declarator** `* pFileOutput = NULL`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L557) **assignment_expression** `pFileOutput = fopen( strOutputFile.c_str(), "<string>" )`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L557) **call_expression** `fopen( strOutputFile.c_str(), "<string>" )`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L557) **call_expression** `strOutputFile.c_str()`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L558) **if_statement** `if ( !pFileOutput )`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L558) **unary_expression** `!pFileOutput`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L560) **call_expression** `InfoAdd( "<string>", strOutputFile.c_str() )`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L560) **call_expression** `strOutputFile.c_str()`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L561) **delete_expression** `delete[] pBuffer`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L562) **continue_statement** `continue;`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L565) **call_expression** `fwrite( pBuffer, sizeof(BYTE), nSize, pFileOutput )`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L565) **sizeof_expression** `sizeof(BYTE)`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L566) **call_expression** `fclose( pFileOutput )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L568) **delete_expression** `delete[] pBuffer`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L570) **update_expression** `nSuccess++`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L573) **call_expression** `InfoAdd( "<string>", nSuccess )`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L575) **binary_expression** `nSuccess != nTotalFiles`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L575) **if_statement** `if ( nSuccess != nTotalFiles )`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L577) **binary_expression** `nTotalFiles - nSuccess`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L577) **call_expression** `InfoAdd( "<string>", nTotalFiles - nSuccess )`


### CFileCryptDlg::TextureEncrypt — [L582–622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L582-L622)

`void CFileCryptDlg::TextureEncrypt()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L584) **call_expression** `InfoAdd( "<string>" )`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L586) **call_expression** `m_cTree.GetFileMap()`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L586) **init_declarator** `mapFile = m_cTree.GetFileMap()`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L587) **init_declarator** `nSuccess = 0`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L588) **call_expression** `mapFile.size()`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L588) **cast_expression** `(int)mapFile.size()`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L588) **init_declarator** `nTotalFiles = (int)mapFile.size()`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L589) **call_expression** `mapFile.begin()`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L589) **init_declarator** `iter_start = mapFile.begin()`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L590) **call_expression** `mapFile.end()`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L590) **init_declarator** `iter_end = mapFile.end()`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L591) **binary_expression** `iter_start != iter_end`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L591) **for_statement** `for ( ; iter_start != iter_end; ++iter_start )`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L591) **update_expression** `++iter_start`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L593) **init_declarator** `strInputFileName = (*iter_start).first`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L594) **init_declarator** `strInputFilePath = (*iter_start).second`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L595) **binary_expression** `m_strOutputFolder + "<string>"`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L595) **binary_expression** `m_strOutputFolder + "<string>" + strInputFileName`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L595) **init_declarator** `strOutputFile = m_strOutputFolder + "<string>" + strInputFileName`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L597) **init_declarator** `* pFileInput = NULL`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L598) **assignment_expression** `pFileInput = fopen( strInputFilePath.c_str(), "<string>" )`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L598) **call_expression** `fopen( strInputFilePath.c_str(), "<string>" )`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L598) **call_expression** `strInputFilePath.c_str()`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L599) **if_statement** `if ( !pFileInput )`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L599) **unary_expression** `!pFileInput`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L601) **call_expression** `InfoAdd( "<string>", strInputFileName.c_str() )`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L601) **call_expression** `strInputFileName.c_str()`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L602) **continue_statement** `continue;`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L606) **call_expression** `cTexture.EncryptTexture( pFileInput, strOutputFile.c_str() )`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L606) **call_expression** `strOutputFile.c_str()`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L606) **init_declarator** `bok = cTexture.EncryptTexture( pFileInput, strOutputFile.c_str() )`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L607) **if_statement** `if ( !bok )`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L607) **unary_expression** `!bok`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L609) **call_expression** `InfoAdd( "<string>", strInputFileName.c_str(), strOutputFile.c_str() )`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L609) **call_expression** `strInputFileName.c_str()`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L609) **call_expression** `strOutputFile.c_str()`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L610) **continue_statement** `continue;`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L613) **update_expression** `nSuccess++`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L616) **call_expression** `InfoAdd( "<string>", nSuccess )`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L618) **binary_expression** `nSuccess != nTotalFiles`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L618) **if_statement** `if ( nSuccess != nTotalFiles )`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L620) **binary_expression** `nTotalFiles - nSuccess`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L620) **call_expression** `InfoAdd( "<string>", nTotalFiles - nSuccess )`


### CFileCryptDlg::TextureDecrypt — [L624–664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L624-L664)

`void CFileCryptDlg::TextureDecrypt()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L626) **call_expression** `InfoAdd( "<string>" )`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L628) **call_expression** `m_cTree.GetFileMap()`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L628) **init_declarator** `mapFile = m_cTree.GetFileMap()`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L629) **init_declarator** `nSuccess = 0`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L630) **call_expression** `mapFile.size()`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L630) **cast_expression** `(int)mapFile.size()`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L630) **init_declarator** `nTotalFiles = (int)mapFile.size()`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L631) **call_expression** `mapFile.begin()`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L631) **init_declarator** `iter_start = mapFile.begin()`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L632) **call_expression** `mapFile.end()`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L632) **init_declarator** `iter_end = mapFile.end()`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L633) **binary_expression** `iter_start != iter_end`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L633) **for_statement** `for ( ; iter_start != iter_end; ++iter_start )`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L633) **update_expression** `++iter_start`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L635) **init_declarator** `strInputFileName = (*iter_start).first`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L636) **init_declarator** `strInputFilePath = (*iter_start).second`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L637) **binary_expression** `m_strOutputFolder + "<string>"`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L637) **binary_expression** `m_strOutputFolder + "<string>" + strInputFileName`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L637) **init_declarator** `strOutputFile = m_strOutputFolder + "<string>" + strInputFileName`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L639) **init_declarator** `* pFileInput = NULL`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L640) **assignment_expression** `pFileInput = fopen( strInputFilePath.c_str(), "<string>" )`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L640) **call_expression** `fopen( strInputFilePath.c_str(), "<string>" )`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L640) **call_expression** `strInputFilePath.c_str()`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L641) **if_statement** `if ( !pFileInput )`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L641) **unary_expression** `!pFileInput`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L643) **call_expression** `InfoAdd( "<string>", strInputFileName.c_str() )`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L643) **call_expression** `strInputFileName.c_str()`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L644) **continue_statement** `continue;`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L648) **call_expression** `cTexture.DecryptTextureToFile( pFileInput, strOutputFile.c_str() )`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L648) **call_expression** `strOutputFile.c_str()`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L648) **init_declarator** `bok = cTexture.DecryptTextureToFile( pFileInput, strOutputFile.c_str() )`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L649) **if_statement** `if ( !bok )`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L649) **unary_expression** `!bok`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L651) **call_expression** `InfoAdd( "<string>", strInputFileName.c_str(), strOutputFile.c_str() )`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L651) **call_expression** `strInputFileName.c_str()`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L651) **call_expression** `strOutputFile.c_str()`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L652) **continue_statement** `continue;`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L655) **update_expression** `nSuccess++`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L658) **call_expression** `InfoAdd( "<string>", nSuccess )`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L660) **binary_expression** `nSuccess != nTotalFiles`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L660) **if_statement** `if ( nSuccess != nTotalFiles )`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L662) **binary_expression** `nTotalFiles - nSuccess`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L662) **call_expression** `InfoAdd( "<string>", nTotalFiles - nSuccess )`


### CFileCryptDlg::XFileEncrypt — [L667–707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L667-L707)

`void CFileCryptDlg::XFileEncrypt()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L669) **call_expression** `InfoAdd( "<string>" )`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L671) **call_expression** `m_cTree.GetFileMap()`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L671) **init_declarator** `mapFile = m_cTree.GetFileMap()`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L672) **init_declarator** `nSuccess = 0`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L673) **call_expression** `mapFile.size()`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L673) **cast_expression** `(int)mapFile.size()`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L673) **init_declarator** `nTotalFiles = (int)mapFile.size()`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L674) **call_expression** `mapFile.begin()`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L674) **init_declarator** `iter_start = mapFile.begin()`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L675) **call_expression** `mapFile.end()`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L675) **init_declarator** `iter_end = mapFile.end()`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L676) **binary_expression** `iter_start != iter_end`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L676) **for_statement** `for ( ; iter_start != iter_end; ++iter_start )`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L676) **update_expression** `++iter_start`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L678) **init_declarator** `strInputFileName = (*iter_start).first`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L679) **init_declarator** `strInputFilePath = (*iter_start).second`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L680) **binary_expression** `m_strOutputFolder + "<string>"`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L680) **binary_expression** `m_strOutputFolder + "<string>" + strInputFileName`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L680) **init_declarator** `strOutputFile = m_strOutputFolder + "<string>" + strInputFileName`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L682) **init_declarator** `* pFileInput = NULL`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L683) **assignment_expression** `pFileInput = fopen( strInputFilePath.c_str(), "<string>" )`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L683) **call_expression** `fopen( strInputFilePath.c_str(), "<string>" )`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L683) **call_expression** `strInputFilePath.c_str()`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L684) **if_statement** `if ( !pFileInput )`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L684) **unary_expression** `!pFileInput`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L686) **call_expression** `InfoAdd( "<string>", strInputFileName.c_str() )`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L686) **call_expression** `strInputFileName.c_str()`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L687) **continue_statement** `continue;`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L691) **call_expression** `cXFile.EncryptSkin( pFileInput, strOutputFile.c_str() )`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L691) **call_expression** `strOutputFile.c_str()`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L691) **init_declarator** `bok = cXFile.EncryptSkin( pFileInput, strOutputFile.c_str() )`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L692) **if_statement** `if ( !bok )`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L692) **unary_expression** `!bok`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L694) **call_expression** `InfoAdd( "<string>", strInputFileName.c_str(), strOutputFile.c_str() )`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L694) **call_expression** `strInputFileName.c_str()`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L694) **call_expression** `strOutputFile.c_str()`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L695) **continue_statement** `continue;`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L698) **update_expression** `nSuccess++`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L701) **call_expression** `InfoAdd( "<string>", nSuccess )`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L703) **binary_expression** `nSuccess != nTotalFiles`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L703) **if_statement** `if ( nSuccess != nTotalFiles )`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L705) **binary_expression** `nTotalFiles - nSuccess`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L705) **call_expression** `InfoAdd( "<string>", nTotalFiles - nSuccess )`


### CFileCryptDlg::XFileDecrypt — [L709–749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L709-L749)

`void CFileCryptDlg::XFileDecrypt()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L711) **call_expression** `InfoAdd( "<string>" )`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L713) **call_expression** `m_cTree.GetFileMap()`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L713) **init_declarator** `mapFile = m_cTree.GetFileMap()`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L714) **init_declarator** `nSuccess = 0`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L715) **call_expression** `mapFile.size()`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L715) **cast_expression** `(int)mapFile.size()`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L715) **init_declarator** `nTotalFiles = (int)mapFile.size()`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L716) **call_expression** `mapFile.begin()`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L716) **init_declarator** `iter_start = mapFile.begin()`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L717) **call_expression** `mapFile.end()`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L717) **init_declarator** `iter_end = mapFile.end()`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L718) **binary_expression** `iter_start != iter_end`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L718) **for_statement** `for ( ; iter_start != iter_end; ++iter_start )`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L718) **update_expression** `++iter_start`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L720) **init_declarator** `strInputFileName = (*iter_start).first`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L721) **init_declarator** `strInputFilePath = (*iter_start).second`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L722) **binary_expression** `m_strOutputFolder + "<string>"`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L722) **binary_expression** `m_strOutputFolder + "<string>" + strInputFileName`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L722) **init_declarator** `strOutputFile = m_strOutputFolder + "<string>" + strInputFileName`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L724) **init_declarator** `* pFileInput = NULL`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L725) **assignment_expression** `pFileInput = fopen( strInputFilePath.c_str(), "<string>" )`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L725) **call_expression** `fopen( strInputFilePath.c_str(), "<string>" )`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L725) **call_expression** `strInputFilePath.c_str()`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L726) **if_statement** `if ( !pFileInput )`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L726) **unary_expression** `!pFileInput`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L728) **call_expression** `InfoAdd( "<string>", strInputFileName.c_str() )`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L728) **call_expression** `strInputFileName.c_str()`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L729) **continue_statement** `continue;`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L733) **call_expression** `cXFile.DecryptSkinToTile( pFileInput, strOutputFile.c_str() )`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L733) **call_expression** `strOutputFile.c_str()`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L733) **init_declarator** `bok = cXFile.DecryptSkinToTile( pFileInput, strOutputFile.c_str() )`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L734) **if_statement** `if ( !bok )`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L734) **unary_expression** `!bok`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L736) **call_expression** `InfoAdd( "<string>", strInputFileName.c_str(), strOutputFile.c_str() )`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L736) **call_expression** `strInputFileName.c_str()`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L736) **call_expression** `strOutputFile.c_str()`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L737) **continue_statement** `continue;`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L740) **update_expression** `nSuccess++`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L743) **call_expression** `InfoAdd( "<string>", nSuccess )`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L745) **binary_expression** `nSuccess != nTotalFiles`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L745) **if_statement** `if ( nSuccess != nTotalFiles )`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L747) **binary_expression** `nTotalFiles - nSuccess`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L747) **call_expression** `InfoAdd( "<string>", nTotalFiles - nSuccess )`


### CFileCryptDlg::AniFileEncrypt — [L751–809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L751-L809)

`void CFileCryptDlg::AniFileEncrypt()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L753) **call_expression** `InfoAdd( "<string>" )`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L755) **init_declarator** `skinpath = m_strOutputFolder`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L756) **assignment_expression** `skinpath += "<string>"`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L757) **call_expression** `DxSkinAniMan::GetInstance()`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L757) **call_expression** `DxSkinAniMan::GetInstance().OneTimeSceneInit( (char*)skinpath.c_str() )`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L757) **call_expression** `skinpath.c_str()`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L757) **cast_expression** `(char*)skinpath.c_str()`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L759) **call_expression** `m_cTree.GetFileMap()`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L759) **init_declarator** `mapFile = m_cTree.GetFileMap()`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L760) **init_declarator** `nSuccess = 0`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L761) **call_expression** `mapFile.size()`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L761) **cast_expression** `(int)mapFile.size()`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L761) **init_declarator** `nTotalFiles = (int)mapFile.size()`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L762) **call_expression** `mapFile.begin()`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L762) **init_declarator** `iter_start = mapFile.begin()`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L763) **call_expression** `mapFile.end()`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L763) **init_declarator** `iter_end = mapFile.end()`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L764) **binary_expression** `iter_start != iter_end`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L764) **for_statement** `for ( ; iter_start != iter_end; ++iter_start )`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L764) **update_expression** `++iter_start`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L766) **init_declarator** `strInputFileName = (*iter_start).first`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L767) **init_declarator** `strInputFilePath = (*iter_start).second`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L768) **binary_expression** `m_strOutputFolder + "<string>"`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L768) **binary_expression** `m_strOutputFolder + "<string>" + strInputFileName`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L768) **init_declarator** `strOutputFile = m_strOutputFolder + "<string>" + strInputFileName`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L771) **call_expression** `anim.LoadAnimFromFile( strInputFilePath.c_str() )`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L771) **call_expression** `strInputFilePath.c_str()`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L771) **init_declarator** `hr = anim.LoadAnimFromFile( strInputFilePath.c_str() )`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L772) **call_expression** `FAILED( hr)`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L772) **if_statement** `if ( FAILED( hr) )`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L774) **call_expression** `InfoAdd( "<string>", strInputFileName.c_str() )`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L774) **call_expression** `strInputFileName.c_str()`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L775) **continue_statement** `continue;`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L778) **call_expression** `strInputFileName.c_str()`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L778) **init_declarator** `replace = strInputFileName.c_str()`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L779) **call_expression** `replace.rfind("<string>")`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L779) **init_declarator** `found = replace.rfind("<string>")`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L780) **binary_expression** `found != std::string::npos`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L780) **if_statement** `if ( found != std::string::npos )`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L782) **call_expression** `replace.erase( found )`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L783) **call_expression** `replace.append("<string>")`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L785) **call_expression** `StringCchCopy( anim.m_szName, ACF_SZNAME, replace.c_str() )`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L785) **call_expression** `replace.c_str()`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L789) **call_expression** `InfoAdd( "<string>", strInputFileName.c_str() )`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L789) **call_expression** `strInputFileName.c_str()`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L790) **continue_statement** `continue;`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L793) **assignment_expression** `hr = anim.SaveToFile()`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L793) **call_expression** `anim.SaveToFile()`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L794) **call_expression** `FAILED( hr)`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L794) **if_statement** `if ( FAILED( hr) )`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L796) **call_expression** `InfoAdd( "<string>", strInputFileName.c_str(), strOutputFile.c_str() )`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L796) **call_expression** `strInputFileName.c_str()`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L796) **call_expression** `strOutputFile.c_str()`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L797) **continue_statement** `continue;`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L800) **update_expression** `nSuccess++`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L803) **call_expression** `InfoAdd( "<string>", nSuccess )`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L805) **binary_expression** `nSuccess != nTotalFiles`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L805) **if_statement** `if ( nSuccess != nTotalFiles )`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L807) **binary_expression** `nTotalFiles - nSuccess`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L807) **call_expression** `InfoAdd( "<string>", nTotalFiles - nSuccess )`


## Call-name cross-reference candidates
- [`AniFileEncrypt`](../../symbols/31.md#sym-31982a58e490775934118a92739dc0c6c943e6df): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L95)
- [`Close`](../../symbols/bb.md#sym-bbfa773e5a63a5ea58c9b6207e608ca0120e592a): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L132), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L153), [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L196), [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L206)
- [`CreateTree`](../../symbols/de.md#sym-de06cae6a62e73ec57dffa9e70fc6a11619788e2): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L33)
- [`Decode`](../../symbols/df.md#sym-df50d3b937b66b95438db0baeefd22f2c1fa73b6): [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L554)
- [`DecryptSkinToTile`](../../symbols/18.md#sym-183832adcd0f4fe60771deb7938fedf6b5375a3d): [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L733)
- [`DecryptTextureToFile`](../../symbols/b0.md#sym-b0c44ffba651c60201d48a6d4464b3127882ba45): [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L648)
- [`Encode`](../../symbols/78.md#sym-782e817cf07d938d62f7f0517e130f19ec6b4cf1): [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L496)
- [`EncryptEx`](../../symbols/84.md#sym-841cfcf9f958549a2b5ec3d87b3e778173de4cd4): [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L140)
- [`EncryptSkin`](../../symbols/cb.md#sym-cb7bfacff9acbe6ca9cf7e7f7b34e3a2929cb3c1): [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L691)
- [`EncryptTexture`](../../symbols/98.md#sym-98f4b3143d07c3e77f85c9ee85c572233582583c): [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L606)
- [`FAILED`](../../symbols/8d.md#sym-8d33f3064fd0cf2aaa41f82a9b338d50cbbafde5): [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L772), [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L794)
- [`GetEncryptStringLength`](../../symbols/db.md#sym-db5169d3b8d5aa781a174ee4afe66f4ddc407766): [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L137)
- [`GetFileMap`](../../symbols/0a.md#sym-0aa1bc17f0e7beaae0138e14e14a7b1167be3f2f): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L40), [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L107), [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L171), [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L238), [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L319), [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L385), [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L469), [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L527), [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L586), [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L628), [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L671), [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L713), [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L759)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L757)
- [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L140), [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlgCrypt.cpp#L205)
