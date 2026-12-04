# RanSource/GMTool/DlgVehicleEdit.h

Source: [RanSource/GMTool/DlgVehicleEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h)

- Encoding: `utf-8-sig`; lines: 55
- Parsed function definitions: 1; syntax errors: 4
- Project membership: [RanSource/GMTool/GMTool.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L2) `map` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L4) **class_specifier** `CVehicleEditTab`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L5) **struct_specifier** `GLVEHICLE`
- [L9–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L9-L55) **class_specifier** `CDlgVehicleEdit`
- [L11–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L11-L14) **field_declaration** `DECLARE_DYNAMIC(CDlgVehicleEdit) public: CDlgVehicleEdit(CWnd* pParent = NULL);`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L15) **declaration** `CDlgVehicleEdit(int nDialogID, DWORD dwVEHICLECHARID, DWORD dwVEHICLEID, std::string strNAME, CWnd* pParent = NULL);`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L16) **declaration** `virtual ~CDlgVehicleEdit();`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L23) **enumerator** `IDD = IDD_DLG_VEHICLE_EDIT`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L26) **field_declaration** `virtual void DoDataExchange(CDataExchange* pDX);`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L27) **field_declaration** `virtual void PostNcDestroy();`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L28) **field_declaration** `virtual void OnOK();`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L29) **field_declaration** `virtual void OnCancel();`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L31) **declaration** `DECLARE_MESSAGE_MAP()`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L34) **field_declaration** `CWnd* m_pParentWnd;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L37) **field_declaration** `int m_nDialogID;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L38) **field_declaration** `DWORD m_dwVehicleCharID;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L39) **field_declaration** `DWORD m_dwVehicleID;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L40) **field_declaration** `std::string m_strNAME;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L43) **field_declaration** `CVehicleEditTab* m_pSheetTab;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L44) **field_declaration** `GLVEHICLE* m_pData;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L47) **field_declaration** `BOOL DataSave();`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L50) **field_declaration** `virtual BOOL OnInitDialog();`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L52) **field_declaration** `afx_msg void OnBnClickedOk2();`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L53) **field_declaration** `afx_msg void OnBnClickedOk();`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L54) **field_declaration** `afx_msg void OnBnClickedCancel();`

## Function list
- [L18–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L18-L20) `BOOL Create(CWnd * pWnd)` → [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064)

### Create — [L18–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L18-L20)

`BOOL Create(CWnd * pWnd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L19) **call_expression** `CDialog::Create( CDlgVehicleEdit::IDD, pWnd )`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L19) **return_statement** `return CDialog::Create( CDlgVehicleEdit::IDD, pWnd );`

## Global, member initializer and inline expression evidence
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L14) **assignment_expression** `pParent = NULL`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L14) **binary_expression** `CWnd* pParent = NULL`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L14) **call_expression** `CDlgVehicleEdit(CWnd* pParent = NULL)`

## Call-name cross-reference candidates
- [`CDlgVehicleEdit`](../../symbols/11.md#sym-11229ff406d79cff6700104ddbe6c2c8291e5b40): [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L14)
- [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L19)

## Lexical fallback (review macro or parser coverage)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L15) `CDlgVehicleEdit(int nDialogID, DWORD dwVEHICLECHARID, DWORD dwVEHICLEID, std::string strNAME, CWnd* pParent = NULL);`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L18) `BOOL Create(CWnd * pWnd){`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L23) `enum { IDD = IDD_DLG_VEHICLE_EDIT };`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L26) `virtual void DoDataExchange(CDataExchange* pDX);`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L34) `CWnd* m_pParentWnd;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L43) `CVehicleEditTab* m_pSheetTab;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L44) `GLVEHICLE* m_pData;`

## Parser issue locations
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L13) ERROR
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L52) ERROR
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L53) ERROR
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgVehicleEdit.h#L54) ERROR
