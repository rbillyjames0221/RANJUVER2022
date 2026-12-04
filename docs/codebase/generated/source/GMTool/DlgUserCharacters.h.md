# RanSource/GMTool/DlgUserCharacters.h

Source: [RanSource/GMTool/DlgUserCharacters.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h)

- Encoding: `utf-8-sig`; lines: 49
- Parsed function definitions: 1; syntax errors: 3
- Project membership: [RanSource/GMTool/GMTool.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L6–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L6-L49) **class_specifier** `CDlgUserCharacters`
- [L8–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L8-L11) **field_declaration** `DECLARE_DYNAMIC(CDlgUserCharacters) public: CDlgUserCharacters(CWnd* pParent = NULL);`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L12) **declaration** `CDlgUserCharacters(int nDialogID, DWORD dwID, std::string strNAME, CWnd* pParent = NULL);`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L13) **declaration** `virtual ~CDlgUserCharacters();`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L20) **enumerator** `IDD = IDD_DLG_USER_CHARACTERS`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L23) **field_declaration** `virtual void DoDataExchange(CDataExchange* pDX);`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L24) **field_declaration** `virtual void PostNcDestroy();`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L25) **field_declaration** `virtual void OnOK();`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L26) **field_declaration** `virtual void OnCancel();`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L28) **declaration** `DECLARE_MESSAGE_MAP()`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L31) **field_declaration** `CWnd* m_pParentWnd;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L34) **field_declaration** `int m_nDialogID;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L35) **field_declaration** `DWORD m_dwID;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L36) **field_declaration** `std::string m_strNAME;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L39) **field_declaration** `CListCtrl m_List;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L42) **field_declaration** `void DataShow();`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L45) **field_declaration** `virtual BOOL OnInitDialog();`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L47) **field_declaration** `afx_msg void OnBnClickedCancel();`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L48) **field_declaration** `afx_msg void OnBnClickedUsercharactersButtonRead();`

## Function list
- [L15–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L15-L17) `BOOL Create(CWnd * pWnd)` → [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064)

### Create — [L15–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L15-L17)

`BOOL Create(CWnd * pWnd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L16) **call_expression** `CDialog::Create( CDlgUserCharacters::IDD, pWnd )`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L16) **return_statement** `return CDialog::Create( CDlgUserCharacters::IDD, pWnd );`

## Global, member initializer and inline expression evidence
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L11) **assignment_expression** `pParent = NULL`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L11) **binary_expression** `CWnd* pParent = NULL`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L11) **call_expression** `CDlgUserCharacters(CWnd* pParent = NULL)`

## Call-name cross-reference candidates
- [`CDlgUserCharacters`](../../symbols/d3.md#sym-d344e9bd3063dcf13b351b76f09940b9f0f3a7ed): [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L11)
- [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L16)

## Lexical fallback (review macro or parser coverage)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L12) `CDlgUserCharacters(int nDialogID, DWORD dwID, std::string strNAME, CWnd* pParent = NULL);`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L15) `BOOL Create(CWnd * pWnd){`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L20) `enum { IDD = IDD_DLG_USER_CHARACTERS };`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L23) `virtual void DoDataExchange(CDataExchange* pDX);`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L31) `CWnd* m_pParentWnd;`

## Parser issue locations
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L10) ERROR
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L47) ERROR
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserCharacters.h#L48) ERROR
