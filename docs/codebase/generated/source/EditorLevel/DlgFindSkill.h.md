# RanSource/EditorLevel/DlgFindSkill.h

Source: [RanSource/EditorLevel/DlgFindSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h)

- Encoding: `utf-8-sig`; lines: 52
- Parsed function definitions: 1; syntax errors: 3
- Project membership: [RanSource/EditorLevel/EditorLevel.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevel.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L2) `GLSkill.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkill.h)

## Types, fields, declarations, enumerators and macros
- [L6–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L6-L16) **struct_specifier** `SSKILLDATA`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L8) **field_declaration** `SNATIVEID sSKILLID;`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L9) **field_declaration** `std::string strSKILLNAME;`
- [L19–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L19-L52) **class_specifier** `CDlgFindSkill`
- [L21–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L21-L24) **field_declaration** `DECLARE_DYNAMIC(CDlgFindSkill) public: CDlgFindSkill(CWnd* pParent = NULL);`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L25) **declaration** `virtual ~CDlgFindSkill();`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L28) **enumerator** `IDD = IDD_DLG_FIND_SKILL`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L31) **field_declaration** `virtual void DoDataExchange(CDataExchange* pDX);`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L33) **declaration** `DECLARE_MESSAGE_MAP()`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L36) **field_declaration** `CListCtrl m_List;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L37) **field_declaration** `std::vector<SSKILLDATA> m_vecSkill;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L38) **field_declaration** `std::vector<SSKILLDATA> m_vecResult;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L41) **field_declaration** `SNATIVEID m_sSELECTED;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L44) **field_declaration** `void ReadSkill();`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L45) **field_declaration** `void ShowResults();`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L46) **field_declaration** `void DataSearch();`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L49) **field_declaration** `virtual BOOL OnInitDialog();`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L50) **field_declaration** `afx_msg void OnBnClickedButtonOk2();`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L51) **field_declaration** `afx_msg void OnBnClickedButtonHelperSearch();`

## Function list
- [L11–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L11-L15) `SSKILLDATA () : sSKILLID( false )` → [`SSKILLDATA`](../../symbols/2f.md#sym-2f3143bfcde8a6690ca13aa3c5d9db0996e41202)

### SSKILLDATA — [L11–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L11-L15)

`SSKILLDATA () : sSKILLID( false )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L14) **assignment_expression** `strSKILLNAME = "<string>"`

## Global, member initializer and inline expression evidence
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L24) **assignment_expression** `pParent = NULL`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L24) **binary_expression** `CWnd* pParent = NULL`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L24) **call_expression** `CDlgFindSkill(CWnd* pParent = NULL)`

## Call-name cross-reference candidates
- [`CDlgFindSkill`](../../symbols/d4.md#sym-d4d196c07af2f21ce68cb7b9d5d8fcc678f03dcb): [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L24)

## Lexical fallback (review macro or parser coverage)
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L28) `enum { IDD = IDD_DLG_FIND_SKILL };`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L31) `virtual void DoDataExchange(CDataExchange* pDX);`

## Parser issue locations
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L23) ERROR
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L50) ERROR
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h#L51) ERROR
