# RanSource/FileCrypt/FileCryptDlg.h

Source: [RanSource/FileCrypt/FileCryptDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h)

- Encoding: `utf-8-sig`; lines: 93
- Parsed function definitions: 0; syntax errors: 9
- Project membership: [RanSource/FileCrypt/FileCrypt.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L1) `CFileFind.h` — basename-candidate: [RanSource/Lib_Engine/Common/CFileFind.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/CFileFind.h)

## Types, fields, declarations, enumerators and macros
- [L10–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L10-L20) **enum_specifier** `EMCRYPT_FILETYPE`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L12) **enumerator** `EMCRYPT_FILETYPE_TEXTFILE = 0`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L13) **enumerator** `EMCRYPT_FILETYPE_STREAMFILE = 1`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L14) **enumerator** `EMCRYPT_FILETYPE_STREAMFILE_R2 = 2`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L15) **enumerator** `EMCRYPT_FILETYPE_XMLCRYPT = 3`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L16) **enumerator** `EMCRYPT_FILETYPE_TEXTURECRYPT = 4`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L17) **enumerator** `EMCRYPT_FILETYPE_XFILE_CRYPT = 5`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L18) **enumerator** `EMCRYPT_FILETYPE_ANIMFILE = 6`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L19) **enumerator** `EMCRYPT_FILETYPE_SIZE = 7`
- [L22–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L22-L29) **enum_specifier** `EMCRYPT_BYPASSHEADER`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L24) **enumerator** `EMCRYPT_BYPASSHEADER_0 = 0`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L25) **enumerator** `EMCRYPT_BYPASSHEADER_1 = 1`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L26) **enumerator** `EMCRYPT_BYPASSHEADER_2 = 2`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L27) **enumerator** `EMCRYPT_BYPASSHEADER_3 = 3`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L28) **enumerator** `EMCRYPT_BYPASSHEADER_SIZE = 4`
- [L32–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L32-L93) **class_specifier** `CFileCryptDlg`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L36) **declaration** `CFileCryptDlg(CWnd* pParent = NULL);`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L39) **enumerator** `IDD = IDD_FILECRYPT_DIALOG`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L42) **field_declaration** `virtual void DoDataExchange(CDataExchange* pDX);`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L47) **field_declaration** `HICON m_hIcon;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L50) **field_declaration** `virtual BOOL OnInitDialog();`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L51) **field_declaration** `afx_msg void OnPaint();`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L52) **field_declaration** `afx_msg HCURSOR OnQueryDragIcon();`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L53) **declaration** `DECLARE_MESSAGE_MAP()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L56) **field_declaration** `CEdit m_cEdit;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L57) **field_declaration** `CFileFindTree m_cTree;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L58) **field_declaration** `std::string m_strInputFolder;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L59) **field_declaration** `std::string m_strOutputFolder;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L62) **field_declaration** `void InfoAdd( const char *szFormat, ... );`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L63) **field_declaration** `void InfoReset();`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L64) **field_declaration** `void SettingChange();`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L67) **field_declaration** `void DoCrypt( BOOL bENCRYPT );`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L68) **field_declaration** `void TextEncrypt();`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L69) **field_declaration** `void TextDecrypt();`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L70) **field_declaration** `void StreamEncrypt();`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L71) **field_declaration** `void StreamDecrypt();`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L72) **field_declaration** `void StreamDecryptR2();`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L74) **field_declaration** `void XMLEncrypt();`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L75) **field_declaration** `void XMLDecrypt();`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L77) **field_declaration** `void TextureEncrypt();`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L78) **field_declaration** `void TextureDecrypt();`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L80) **field_declaration** `void XFileEncrypt();`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L81) **field_declaration** `void XFileDecrypt();`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L83) **field_declaration** `void AniFileEncrypt();`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L86) **field_declaration** `afx_msg void OnCbnSelchangeCmbFiletype();`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L87) **field_declaration** `afx_msg void OnBnClickedBtnInput();`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L88) **field_declaration** `afx_msg void OnBnClickedBtnOutput();`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L89) **field_declaration** `afx_msg void OnBnClickedBtnInplace();`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L90) **field_declaration** `afx_msg void OnBnClickedBtnEncrypt();`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L91) **field_declaration** `afx_msg void OnBnClickedBtnDecrypt();`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L92) **field_declaration** `afx_msg void OnCbnSelchangeCmbCrypttype();`

## Lexical fallback (review macro or parser coverage)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L12) `EMCRYPT_FILETYPE_TEXTFILE = 0,`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L13) `EMCRYPT_FILETYPE_STREAMFILE = 1,`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L14) `EMCRYPT_FILETYPE_STREAMFILE_R2 = 2,`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L15) `EMCRYPT_FILETYPE_XMLCRYPT = 3,`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L16) `EMCRYPT_FILETYPE_TEXTURECRYPT = 4,`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L17) `EMCRYPT_FILETYPE_XFILE_CRYPT = 5,`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L18) `EMCRYPT_FILETYPE_ANIMFILE = 6,`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L19) `EMCRYPT_FILETYPE_SIZE = 7,`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L24) `EMCRYPT_BYPASSHEADER_0 = 0,`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L25) `EMCRYPT_BYPASSHEADER_1 = 1,`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L26) `EMCRYPT_BYPASSHEADER_2 = 2,`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L27) `EMCRYPT_BYPASSHEADER_3 = 3,`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L28) `EMCRYPT_BYPASSHEADER_SIZE = 4,`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L36) `CFileCryptDlg(CWnd* pParent = NULL);`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L39) `enum { IDD = IDD_FILECRYPT_DIALOG };`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L42) `virtual void DoDataExchange(CDataExchange* pDX);`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L62) `void InfoAdd( const char *szFormat, ... );`

## Parser issue locations
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L51) ERROR
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L52) ERROR
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L86) ERROR
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L87) ERROR
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L88) ERROR
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L89) ERROR
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L90) ERROR
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L91) ERROR
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h#L92) ERROR
