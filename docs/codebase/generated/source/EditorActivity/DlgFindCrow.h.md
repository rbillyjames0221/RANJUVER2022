# RanSource/EditorActivity/DlgFindCrow.h

Source: [RanSource/EditorActivity/DlgFindCrow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h)

- Encoding: `utf-8-sig`; lines: 55
- Parsed function definitions: 1; syntax errors: 3
- Project membership: [RanSource/EditorActivity/EditorActivity.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/EditorActivity.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L2) `GLCrowData.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLCrowData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowData.h)

## Types, fields, declarations, enumerators and macros
- [L5–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L5-L17) **struct_specifier** `SCROW_DATA_SIMPLE`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L7) **field_declaration** `SNATIVEID sCrowID;`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L8) **field_declaration** `std::string strCrowName;`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L9) **field_declaration** `std::string strCrowSkin;`
- [L21–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L21-L55) **class_specifier** `CDlgFindCrow`
- [L23–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L23-L26) **field_declaration** `DECLARE_DYNAMIC(CDlgFindCrow) public: CDlgFindCrow(CWnd* pParent = NULL);`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L27) **declaration** `virtual ~CDlgFindCrow();`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L30) **enumerator** `IDD = IDD_DLG_FIND_CROW`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L33) **field_declaration** `virtual void DoDataExchange(CDataExchange* pDX);`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L35) **declaration** `DECLARE_MESSAGE_MAP()`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L38) **field_declaration** `CListCtrl m_List;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L39) **field_declaration** `std::vector<SCROW_DATA_SIMPLE> m_vecCrow;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L40) **field_declaration** `std::vector<SCROW_DATA_SIMPLE> m_vecResult;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L43) **field_declaration** `SNATIVEID m_sSELECTED;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L44) **field_declaration** `std::string m_strTitle;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L47) **field_declaration** `void GetCrows();`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L48) **field_declaration** `void ShowResults();`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L49) **field_declaration** `void DataSearch();`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L52) **field_declaration** `virtual BOOL OnInitDialog();`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L53) **field_declaration** `afx_msg void OnBnClickedButtonOk();`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L54) **field_declaration** `afx_msg void OnBnClickedButtonHelperSearch();`

## Function list
- [L11–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L11-L16) `SCROW_DATA_SIMPLE () : sCrowID( false )` → [`SCROW_DATA_SIMPLE`](../../symbols/3f.md#sym-3f90b2e8dcffc4def235b07d1ac95bb42ee8944a)

### SCROW_DATA_SIMPLE — [L11–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L11-L16)

`SCROW_DATA_SIMPLE () : sCrowID( false )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L14) **assignment_expression** `strCrowName = "<string>"`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L15) **assignment_expression** `strCrowSkin = "<string>"`

## Global, member initializer and inline expression evidence
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L26) **assignment_expression** `pParent = NULL`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L26) **binary_expression** `CWnd* pParent = NULL`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L26) **call_expression** `CDlgFindCrow(CWnd* pParent = NULL)`

## Call-name cross-reference candidates
- [`CDlgFindCrow`](../../symbols/0d.md#sym-0d307719a7c91388c31c6f18692fc0d3fa89a78e): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L26)

## Lexical fallback (review macro or parser coverage)
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L30) `enum { IDD = IDD_DLG_FIND_CROW };`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L33) `virtual void DoDataExchange(CDataExchange* pDX);`

## Parser issue locations
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L25) ERROR
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L53) ERROR
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindCrow.h#L54) ERROR
