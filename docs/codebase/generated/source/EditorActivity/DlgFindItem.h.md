# RanSource/EditorActivity/DlgFindItem.h

Source: [RanSource/EditorActivity/DlgFindItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h)

- Encoding: `utf-8-sig`; lines: 52
- Parsed function definitions: 1; syntax errors: 3
- Project membership: [RanSource/EditorActivity/EditorActivity.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/EditorActivity.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L2) `GLItemMan.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLItemMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMan.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L4) `GLItem.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.h)

## Types, fields, declarations, enumerators and macros
- [L7–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L7-L17) **struct_specifier** `SITEMDATA`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L9) **field_declaration** `SNATIVEID sITEMID;`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L10) **field_declaration** `std::string strITEMNAME;`
- [L19–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L19-L52) **class_specifier** `CDlgFindItem`
- [L21–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L21-L24) **field_declaration** `DECLARE_DYNAMIC(CDlgFindItem) public: CDlgFindItem(CWnd* pParent = NULL);`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L25) **declaration** `virtual ~CDlgFindItem();`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L28) **enumerator** `IDD = IDD_DLG_FIND_ITEM`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L31) **field_declaration** `virtual void DoDataExchange(CDataExchange* pDX);`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L33) **declaration** `DECLARE_MESSAGE_MAP()`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L36) **field_declaration** `CListCtrl m_List;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L37) **field_declaration** `std::vector<SITEMDATA> m_vecITEM;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L38) **field_declaration** `std::vector<SITEMDATA> m_vecResult;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L41) **field_declaration** `SNATIVEID m_sSELECTED;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L44) **field_declaration** `void GetItems();`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L45) **field_declaration** `void ShowResults();`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L46) **field_declaration** `void DataSearch();`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L49) **field_declaration** `virtual BOOL OnInitDialog();`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L50) **field_declaration** `afx_msg void OnBnClickedButtonOk();`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L51) **field_declaration** `afx_msg void OnBnClickedButtonHelperSearch();`

## Function list
- [L12–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L12-L16) `SITEMDATA () : sITEMID( false )` → [`SITEMDATA`](../../symbols/4b.md#sym-4b74c96d02a19dea1a7a8ad3ed48fe4c94cc60e8)

### SITEMDATA — [L12–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L12-L16)

`SITEMDATA () : sITEMID( false )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L15) **assignment_expression** `strITEMNAME = "<string>"`

## Global, member initializer and inline expression evidence
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L24) **assignment_expression** `pParent = NULL`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L24) **binary_expression** `CWnd* pParent = NULL`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L24) **call_expression** `CDlgFindItem(CWnd* pParent = NULL)`

## Call-name cross-reference candidates
- [`CDlgFindItem`](../../symbols/30.md#sym-3034e4c3017bde20a994ee3db000d7cf4cf3bbc9): [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L24)

## Lexical fallback (review macro or parser coverage)
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L28) `enum { IDD = IDD_DLG_FIND_ITEM };`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L31) `virtual void DoDataExchange(CDataExchange* pDX);`

## Parser issue locations
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L23) ERROR
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L50) ERROR
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindItem.h#L51) ERROR
