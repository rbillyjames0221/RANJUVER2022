# RanSource/EditorLevel/DlgCrowReplace.h

Source: [RanSource/EditorLevel/DlgCrowReplace.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h)

- Encoding: `utf-8-sig`; lines: 70
- Parsed function definitions: 3; syntax errors: 11
- Project membership: [RanSource/EditorLevel/EditorLevel.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevel.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L2) `GLCrowData.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLCrowData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowData.h)

## Types, fields, declarations, enumerators and macros
- [L6–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L6-L29) **struct_specifier** `SCROWREPLACE`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L8) **field_declaration** `SNATIVEID sIDFROM;`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L9) **field_declaration** `SNATIVEID sIDTO;`
- [L31–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L31-L70) **class_specifier** `CDlgCrowReplace`
- [L33–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L33-L36) **field_declaration** `DECLARE_DYNAMIC(CDlgCrowReplace) public: CDlgCrowReplace(CWnd* pParent = NULL);`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L37) **declaration** `virtual ~CDlgCrowReplace();`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L40) **enumerator** `IDD = IDD_DLG_CROW_REPLACE`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L43) **field_declaration** `virtual void DoDataExchange(CDataExchange* pDX);`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L45) **declaration** `DECLARE_MESSAGE_MAP()`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L48) **field_declaration** `CListCtrl m_List;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L51) **field_declaration** `std::vector<SCROWREPLACE> m_vecReplace;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L54) **field_declaration** `void ShowData();`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L55) **field_declaration** `void ResetInPut();`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L56) **field_declaration** `void ShowCrowName( int nINPUT_MID, int nINPUT_SID, int nOUTPUT );`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L59) **field_declaration** `virtual BOOL OnInitDialog();`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L60) **field_declaration** `afx_msg void OnBnClickedButtonCrowFrom();`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L61) **field_declaration** `afx_msg void OnBnClickedButtonCrowTo();`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L62) **field_declaration** `afx_msg void OnEnChangeEditCrowMidFrom();`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L63) **field_declaration** `afx_msg void OnEnChangeEditCrowSidFrom();`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L64) **field_declaration** `afx_msg void OnEnChangeEditCrowMidTo();`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L65) **field_declaration** `afx_msg void OnEnChangeEditCrowSidTo();`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L66) **field_declaration** `afx_msg void OnBnClickedButtonCrowAdd();`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L67) **field_declaration** `afx_msg void OnBnClickedButtonDelete();`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L68) **field_declaration** `afx_msg void OnBnClickedButtonDelete2();`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L69) **field_declaration** `afx_msg void OnBnClickedOk();`

## Function list
- [L11–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L11-L15) `SCROWREPLACE () : sIDFROM( false ) , sIDTO( false )` → [`SCROWREPLACE`](../../symbols/ed.md#sym-ed11c97e1ff5bc22f9a89dfda1990d2d3f5f9b72)
- [L17–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L17-L22) `bool operator < ( const SCROWREPLACE& sData )` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L24–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L24-L28) `bool operator == ( const SCROWREPLACE& sData )` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)

### SCROWREPLACE — [L11–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L11-L15)

`SCROWREPLACE () : sIDFROM( false ) , sIDTO( false )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator < — [L17–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L17-L22)

`bool operator < ( const SCROWREPLACE& sData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L19) **binary_expression** `sIDFROM.wMainID > sData.sIDFROM.wMainID`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L19) **if_statement** `if ( sIDFROM.wMainID > sData.sIDFROM.wMainID )`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L19) **return_statement** `return true;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L20) **binary_expression** `sIDFROM.wMainID == sData.sIDFROM.wMainID`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L20) **binary_expression** `sIDFROM.wMainID == sData.sIDFROM.wMainID && sIDFROM.wSubID > sData.sIDFROM.wSubID`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L20) **binary_expression** `sIDFROM.wSubID > sData.sIDFROM.wSubID`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L20) **if_statement** `if ( sIDFROM.wMainID == sData.sIDFROM.wMainID && sIDFROM.wSubID > sData.sIDFROM.wSubID )`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L20) **return_statement** `return true;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L21) **return_statement** `return false;`

### operator == — [L24–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L24-L28)

`bool operator == ( const SCROWREPLACE& sData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L26) **binary_expression** `sIDFROM.wMainID == sData.sIDFROM.wMainID`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L26) **binary_expression** `sIDFROM.wMainID == sData.sIDFROM.wMainID && sIDFROM.wSubID == sData.sIDFROM.wSubID`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L26) **binary_expression** `sIDFROM.wSubID == sData.sIDFROM.wSubID`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L26) **if_statement** `if ( sIDFROM.wMainID == sData.sIDFROM.wMainID && sIDFROM.wSubID == sData.sIDFROM.wSubID )`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L26) **return_statement** `return true;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L27) **return_statement** `return false;`

## Global, member initializer and inline expression evidence
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L36) **assignment_expression** `pParent = NULL`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L36) **binary_expression** `CWnd* pParent = NULL`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L36) **call_expression** `CDlgCrowReplace(CWnd* pParent = NULL)`

## Call-name cross-reference candidates
- [`CDlgCrowReplace`](../../symbols/d3.md#sym-d3814fbc6c72aa47502634c40a201f21f9bc3d86): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L36)

## Lexical fallback (review macro or parser coverage)
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L24) `bool operator == ( const SCROWREPLACE& sData )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L40) `enum { IDD = IDD_DLG_CROW_REPLACE };`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L43) `virtual void DoDataExchange(CDataExchange* pDX);`

## Parser issue locations
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L35) ERROR
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L60) ERROR
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L61) ERROR
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L62) ERROR
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L63) ERROR
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L64) ERROR
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L65) ERROR
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L66) ERROR
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L67) ERROR
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L68) ERROR
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgCrowReplace.h#L69) ERROR
