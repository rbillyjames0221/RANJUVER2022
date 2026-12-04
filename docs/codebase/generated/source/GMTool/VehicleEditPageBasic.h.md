# RanSource/GMTool/VehicleEditPageBasic.h

Source: [RanSource/GMTool/VehicleEditPageBasic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h)

- Encoding: `utf-8-sig`; lines: 46
- Parsed function definitions: 2; syntax errors: 1
- Project membership: [RanSource/GMTool/GMTool.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L3) **class_specifier** `CVehicleEditTab`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L4) **struct_specifier** `GLVEHICLE`
- [L8–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L8-L46) **class_specifier** `CVehicleEditPageBasic`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L10) **field_declaration** `DECLARE_DYNAMIC(CVehicleEditPageBasic)`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L13) **declaration** `CVehicleEditPageBasic(LOGFONT logfont, GLVEHICLE* pData);`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L14) **declaration** `virtual ~CVehicleEditPageBasic();`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L17) **enumerator** `IDD = IDD_VEHICLE_PAGE_BASIC`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L20) **field_declaration** `virtual void DoDataExchange(CDataExchange* pDX);`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L22) **declaration** `DECLARE_MESSAGE_MAP()`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L25) **field_declaration** `CVehicleEditTab* m_pSheetTab;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L26) **field_declaration** `int m_CallPage;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L27) **field_declaration** `BOOL m_bDlgInit;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L28) **field_declaration** `CFont* m_pFont;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L29) **field_declaration** `GLVEHICLE* m_pData;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L36) **field_declaration** `CSliderCtrl m_slider_Battery;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L39) **field_declaration** `void DataDefault();`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L40) **field_declaration** `void DataShow();`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L41) **field_declaration** `BOOL DataSave();`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L44) **field_declaration** `virtual BOOL OnInitDialog();`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L45) **field_declaration** `afx_msg void OnNMCustomdrawVehicleeditbasicSliderVehiclefull(NMHDR *pNMHDR, LRESULT *pResult);`

## Function list
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L32) `void SetCallPage ( int CallPage )` → [`SetCallPage`](../../symbols/3d.md#sym-3d78864be64fdd65b833b48b68d89b9bed7a7502)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L33) `void SetSheetTab ( CVehicleEditTab* pSheetTab )` → [`SetSheetTab`](../../symbols/56.md#sym-56b5ead29609943cc08c7910583f21742a2e32e3)

### SetCallPage — [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L32)

`void SetCallPage ( int CallPage )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L32) **assignment_expression** `m_CallPage = CallPage`

### SetSheetTab — [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L33)

`void SetSheetTab ( CVehicleEditTab* pSheetTab )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L33) **assignment_expression** `m_pSheetTab = pSheetTab`

## Lexical fallback (review macro or parser coverage)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L13) `CVehicleEditPageBasic(LOGFONT logfont, GLVEHICLE* pData);`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L17) `enum { IDD = IDD_VEHICLE_PAGE_BASIC };`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L20) `virtual void DoDataExchange(CDataExchange* pDX);`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L25) `CVehicleEditTab* m_pSheetTab;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L28) `CFont* m_pFont;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L29) `GLVEHICLE* m_pData;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L45) `afx_msg void OnNMCustomdrawVehicleeditbasicSliderVehiclefull(NMHDR *pNMHDR, LRESULT *pResult);`

## Parser issue locations
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h#L45) ERROR
