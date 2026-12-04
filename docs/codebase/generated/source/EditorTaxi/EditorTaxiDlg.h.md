# RanSource/EditorTaxi/EditorTaxiDlg.h

Source: [RanSource/EditorTaxi/EditorTaxiDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h)

- Encoding: `utf-8-sig`; lines: 69
- Parsed function definitions: 0; syntax errors: 17
- Project membership: [RanSource/EditorTaxi/EditorTaxi.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxi.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L6) `GLTaxiData.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLTaxiData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTaxiData.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L8) `GLMapList.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLMapList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapList.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L9) `GLDefine.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)

## Types, fields, declarations, enumerators and macros
- [L12–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L12-L69) **class_specifier** `CEditorTaxiDlg`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L16) **declaration** `CEditorTaxiDlg(CWnd* pParent = NULL);`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L19) **enumerator** `IDD = IDD_EDITORTAXI_DIALOG`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L22) **field_declaration** `virtual void DoDataExchange(CDataExchange* pDX);`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L25) **field_declaration** `char m_szAppPath[MAX_PATH];`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L26) **field_declaration** `CString m_strAppPath;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L27) **field_declaration** `GLMapList m_mapList;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L30) **field_declaration** `CListCtrl m_ListTaxi;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L33) **field_declaration** `BOOL DataShow();`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L34) **field_declaration** `BOOL DataSave();`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L35) **field_declaration** `void UpdateTaxiList();`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L36) **field_declaration** `void TaxiEdit();`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L37) **field_declaration** `void TaxiDataShow( int nIndex, STAXI_STATION sTaxi, BOOL bENABLE );`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L41) **field_declaration** `HICON m_hIcon;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L44) **field_declaration** `virtual BOOL OnInitDialog();`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L45) **field_declaration** `afx_msg void OnPaint();`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L46) **field_declaration** `afx_msg HCURSOR OnQueryDragIcon();`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L47) **declaration** `DECLARE_MESSAGE_MAP()`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L50) **field_declaration** `virtual void PostNcDestroy();`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L54) **field_declaration** `afx_msg void OnBnClickedButtonFileLoad();`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L55) **field_declaration** `afx_msg void OnBnClickedButtonFileSave();`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L56) **field_declaration** `afx_msg void OnBnClickedButtonFileImport();`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L57) **field_declaration** `afx_msg void OnBnClickedButtonTaxiAdd();`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L58) **field_declaration** `afx_msg void OnBnClickedButtonTaxiEdit();`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L59) **field_declaration** `afx_msg void OnBnClickedButtonTaxiDelete();`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L60) **field_declaration** `afx_msg void OnBnClickedButtonTaxiClear();`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L61) **field_declaration** `afx_msg void OnNMDblclkListTaxi(NMHDR *pNMHDR, LRESULT *pResult);`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L62) **field_declaration** `afx_msg void OnBnClickedButtonTaxieditMap();`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L63) **field_declaration** `afx_msg void OnBnClickedButtonTaxieditNpc();`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L64) **field_declaration** `afx_msg void OnBnClickedButtonTaxieditSave();`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L65) **field_declaration** `afx_msg void OnEnChangeEditTaxiMapMid();`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L66) **field_declaration** `afx_msg void OnEnChangeEditTaxiMapSid();`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L67) **field_declaration** `afx_msg void OnEnChangeEditTaxiNpcMid();`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L68) **field_declaration** `afx_msg void OnEnChangeEditTaxiNpcSid();`

## Lexical fallback (review macro or parser coverage)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L16) `CEditorTaxiDlg(CWnd* pParent = NULL);`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L19) `enum { IDD = IDD_EDITORTAXI_DIALOG };`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L22) `virtual void DoDataExchange(CDataExchange* pDX);`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L61) `afx_msg void OnNMDblclkListTaxi(NMHDR *pNMHDR, LRESULT *pResult);`

## Parser issue locations
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L45) ERROR
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L46) ERROR
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L54) ERROR
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L55) ERROR
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L56) ERROR
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L57) ERROR
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L58) ERROR
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L59) ERROR
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L60) ERROR
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L61) ERROR
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L62) ERROR
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L63) ERROR
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L64) ERROR
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L65) ERROR
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L66) ERROR
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L67) ERROR
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/EditorTaxiDlg.h#L68) ERROR
