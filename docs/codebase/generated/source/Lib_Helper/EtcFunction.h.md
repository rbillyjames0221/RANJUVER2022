# RanSource/Lib_Helper/EtcFunction.h

Source: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)

- Encoding: `utf-8-sig`; lines: 51
- Parsed function definitions: 0; syntax errors: 0
- Project membership: [RanSource/Lib_Helper/Lib_Helper.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Lib_Helper.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L2) `string` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L4) `assert.h` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L7) **declaration** `void SetWin_Num_int( CDialog *pDlg, int nID, int nValue );`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L8) **declaration** `int GetWin_Num_int( CDialog *pDlg, int nID );`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L11) **declaration** `void SetWin_Num_float( CDialog *pDlg, int nID, float fValue );`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L12) **declaration** `float GetWin_Num_float( CDialog *pDlg, int nID );`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L15) **declaration** `void SetWin_Text( CDialog *pDlg, int nID, const char *szText );`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L16) **declaration** `CString GetWin_Text( CDialog *pDlg, int nID );`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L19) **declaration** `void SetWin_Num_LONGLONG( CDialog *pDlg, int nID, LONGLONG llValue );`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L20) **declaration** `LONGLONG GetWin_Num_LONGLONG( CDialog *pDlg, int nID );`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L23) **declaration** `void SetWin_Combo_Init( CDialog *pDlg, int nID, std::string *strTexts, int nNum );`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L24) **declaration** `void SetWin_Combo_Del( CDialog *pDlg, int nID, const char *szTexts );`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L25) **declaration** `bool SetWin_Combo_SelMfc( CDialog *pDlg, int nID, CString strText );`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L26) **declaration** `bool SetWin_Combo_Sel( CDialog *pDlg, int nID, std::string strText );`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L27) **declaration** `void SetWin_Combo_Sel( CDialog *pDlg, int nID, int nSelect );`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L28) **declaration** `DWORD GetWin_Combo_Sel( CDialog *pDlg, int nID );`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L29) **declaration** `CString GetWin_Combo_Sel_Text( CDialog *pDlg, int nID );`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L30) **declaration** `DWORD GetWin_Combo_Sel( CDialog *pDlg, int nID, const char *szTexts );`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L33) **declaration** `void SetWin_ListBox_Sel( CDialog *pDlg, int nID, CString strText );`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L34) **declaration** `int GetWin_ListBox_Sel( CDialog *pDlg, int nID );`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L35) **declaration** `bool GetWin_ListBox_Text( CDialog *pDlg, int nID, CString &strText );`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L36) **declaration** `void SetWin_ListBox_Text( CDialog *pDlg, int nID, const CString strText );`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L40) **declaration** `void SetWin_Check( CDialog *pDlg, int nID, BOOL bCheck );`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L41) **declaration** `BOOL GetWin_Check( CDialog *pDlg, int nID );`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L42) **declaration** `void GetWin_Check( CDialog *pDlg, int nID, DWORD &dwFlags, DWORD dwOnOffFlag );`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L45) **declaration** `void SetCheck_Flags( BOOL bCheck, DWORD &dwFlags, DWORD dwOnOffFlag );`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L46) **declaration** `bool GetCheck_Flags( DWORD &dwFlags, DWORD dwOnOffFlag );`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L49) **declaration** `void SetWin_Enable( CDialog *pDlg, int nID, BOOL bEnable );`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L51) **declaration** `void SetWin_ShowWindow( CDialog* pDlg, int nID, int nCmdShow );`

## Lexical fallback (review macro or parser coverage)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L7) `void SetWin_Num_int( CDialog *pDlg, int nID, int nValue );`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L8) `int GetWin_Num_int( CDialog *pDlg, int nID );`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L11) `void SetWin_Num_float( CDialog *pDlg, int nID, float fValue );`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L12) `float GetWin_Num_float( CDialog *pDlg, int nID );`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L15) `void SetWin_Text( CDialog *pDlg, int nID, const char *szText );`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L16) `CString GetWin_Text( CDialog *pDlg, int nID );`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L19) `void SetWin_Num_LONGLONG( CDialog *pDlg, int nID, LONGLONG llValue );`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L20) `LONGLONG GetWin_Num_LONGLONG( CDialog *pDlg, int nID );`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L23) `void SetWin_Combo_Init( CDialog *pDlg, int nID, std::string *strTexts, int nNum );`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L24) `void SetWin_Combo_Del( CDialog *pDlg, int nID, const char *szTexts );`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L25) `bool SetWin_Combo_SelMfc( CDialog *pDlg, int nID, CString strText );`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L26) `bool SetWin_Combo_Sel( CDialog *pDlg, int nID, std::string strText );`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L27) `void SetWin_Combo_Sel( CDialog *pDlg, int nID, int nSelect );`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L28) `DWORD GetWin_Combo_Sel( CDialog *pDlg, int nID );`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L29) `CString GetWin_Combo_Sel_Text( CDialog *pDlg, int nID );`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L30) `DWORD GetWin_Combo_Sel( CDialog *pDlg, int nID, const char *szTexts );`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L33) `void SetWin_ListBox_Sel( CDialog *pDlg, int nID, CString strText );`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L34) `int GetWin_ListBox_Sel( CDialog *pDlg, int nID );`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L35) `bool GetWin_ListBox_Text( CDialog *pDlg, int nID, CString &strText );`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L36) `void SetWin_ListBox_Text( CDialog *pDlg, int nID, const CString strText );`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L40) `void SetWin_Check( CDialog *pDlg, int nID, BOOL bCheck );`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L41) `BOOL GetWin_Check( CDialog *pDlg, int nID );`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L42) `void GetWin_Check( CDialog *pDlg, int nID, DWORD &dwFlags, DWORD dwOnOffFlag );`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L49) `void SetWin_Enable( CDialog *pDlg, int nID, BOOL bEnable );`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h#L51) `void SetWin_ShowWindow( CDialog* pDlg, int nID, int nCmdShow );`
