# RanSource/CryptionRCC/CryptionRCCDlg.h

Source: [RanSource/CryptionRCC/CryptionRCCDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h)

- Encoding: `utf-8-sig`; lines: 67
- Parsed function definitions: 0; syntax errors: 11
- Project membership: [RanSource/CryptionRCC/CryptionRCC.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L5) `afxwin.h` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L9–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L9-L67) **class_specifier** `CCryptionRCCDlg`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L13) **declaration** `CCryptionRCCDlg(CWnd* pParent = NULL);`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L16) **enumerator** `IDD = IDD_CRYPTIONRCC_DIALOG`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L20) **enumerator** `NormalCryption = 0`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L22) **enumerator** `CryptionType`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L26) **enumerator** `FileCryption = 0`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L27) **enumerator** `FolderCryption = 1`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L31) **field_declaration** `virtual void DoDataExchange(CDataExchange* pDX);`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L36) **field_declaration** `HICON m_hIcon;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L39) **field_declaration** `virtual BOOL OnInitDialog();`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L40) **field_declaration** `afx_msg void OnSysCommand(UINT nID, LPARAM lParam);`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L41) **field_declaration** `afx_msg void OnPaint();`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L42) **field_declaration** `afx_msg HCURSOR OnQueryDragIcon();`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L43) **declaration** `DECLARE_MESSAGE_MAP()`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L45) **field_declaration** `void clearslot();`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L46) **field_declaration** `void AddEditString( const char* szInfo );`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L47) **field_declaration** `BOOL FileEncryption();`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L48) **field_declaration** `BOOL FileDecryption();`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L49) **field_declaration** `BOOL FileEncryption(CString fileinput , CString fileoutput);`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L50) **field_declaration** `BOOL FileDecryption(CString fileinput , CString fileoutput);`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L51) **field_declaration** `BOOL FolderEncryption( const CString& strInput, const CString& strOutput );`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L52) **field_declaration** `BOOL FolderDecryption( const CString& strInput, const CString& strOutput );`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L53) **field_declaration** `afx_msg void OnBnClickedButton1();`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L54) **field_declaration** `afx_msg void OnBnClickedButton2();`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L55) **field_declaration** `afx_msg void OnBnClickedButton3();`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L56) **field_declaration** `afx_msg void OnBnClickedButton4();`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L57) **field_declaration** `afx_msg void OnBnClickedButton5();`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L58) **field_declaration** `CString m_cInput;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L59) **field_declaration** `CString m_cOutput;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L60) **field_declaration** `afx_msg void OnCbnSelchangeCombo1();`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L61) **field_declaration** `CComboBox m_cCombobox;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L62) **field_declaration** `afx_msg void OnBnClickedButton6();`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L63) **field_declaration** `CComboBox m_cModCryption;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L64) **field_declaration** `CString m_cEditInfo;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L65) **field_declaration** `CEdit m_cEdit;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L66) **field_declaration** `afx_msg void OnEnChangeEditStatic();`

## Lexical fallback (review macro or parser coverage)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L13) `CCryptionRCCDlg(CWnd* pParent = NULL);`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L16) `enum { IDD = IDD_CRYPTIONRCC_DIALOG };`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L20) `NormalCryption = 0,`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L26) `FileCryption = 0,`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L27) `FolderCryption = 1,`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L31) `virtual void DoDataExchange(CDataExchange* pDX);`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L46) `void AddEditString( const char* szInfo );`

## Parser issue locations
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L40) ERROR
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L41) ERROR
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L42) ERROR
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L53) ERROR
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L54) ERROR
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L55) ERROR
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L56) ERROR
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L57) ERROR
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L60) ERROR
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L62) ERROR
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h#L66) ERROR
