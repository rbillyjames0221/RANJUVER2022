# RanSource/EditorNpcAction/DlgQuest.h

Source: [RanSource/EditorNpcAction/DlgQuest.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h)

- Encoding: `utf-8-sig`; lines: 57
- Parsed function definitions: 1; syntax errors: 3
- Project membership: [RanSource/EditorNpcAction/EditorNpcAction.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcAction.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L2) `GLQUEST.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLQuest.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L4) `GLQuestMan.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLQuestMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestMan.h)

## Types, fields, declarations, enumerators and macros
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L6) **type_definition** `typedef GLQuestMan::SNODE QUESTNODE;`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L7) **type_definition** `typedef QUESTNODE* PQUESTNODE;`
- [L9–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L9-L21) **struct_specifier** `SQUESTDATA_DLG`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L11) **field_declaration** `DWORD dwQUESTID;`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L12) **field_declaration** `std::string strQUESTNAME;`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L13) **field_declaration** `std::string strQUESTFILE;`
- [L24–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L24-L57) **class_specifier** `CDlgQuest`
- [L26–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L26-L29) **field_declaration** `DECLARE_DYNAMIC(CDlgQuest) public: CDlgQuest(CWnd* pParent = NULL);`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L30) **declaration** `virtual ~CDlgQuest();`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L33) **enumerator** `IDD = IDD_DIALOG_QUEST`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L36) **field_declaration** `CListBox m_listSELECT;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L37) **field_declaration** `DWORD m_SelectedQuest;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L39) **field_declaration** `std::vector<SQUESTDATA_DLG> m_vecData;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L40) **field_declaration** `std::vector<SQUESTDATA_DLG> m_vecResult;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L43) **field_declaration** `void ReadData();`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L44) **field_declaration** `void ShowData();`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L45) **field_declaration** `void SelectionReset();`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L46) **field_declaration** `void SearchData();`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L49) **field_declaration** `virtual void DoDataExchange(CDataExchange* pDX);`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L51) **declaration** `DECLARE_MESSAGE_MAP()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L54) **field_declaration** `virtual BOOL OnInitDialog();`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L55) **field_declaration** `afx_msg void OnLbnSelchangeListSelect();`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L56) **field_declaration** `afx_msg void OnBnClickedButtonSearch();`

## Function list
- [L15–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L15-L20) `SQUESTDATA_DLG () : dwQUESTID( NULL )` → [`SQUESTDATA_DLG`](../../symbols/91.md#sym-916199f00bb700b71795f9b36762fd5ac92b2766)

### SQUESTDATA_DLG — [L15–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L15-L20)

`SQUESTDATA_DLG () : dwQUESTID( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L18) **assignment_expression** `strQUESTNAME = "<string>"`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L19) **assignment_expression** `strQUESTFILE = "<string>"`

## Global, member initializer and inline expression evidence
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L29) **assignment_expression** `pParent = NULL`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L29) **binary_expression** `CWnd* pParent = NULL`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L29) **call_expression** `CDlgQuest(CWnd* pParent = NULL)`

## Call-name cross-reference candidates
- [`CDlgQuest`](../../symbols/3e.md#sym-3e2459392c8dcba382e52c038e674792f3513e4f): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L29)

## Lexical fallback (review macro or parser coverage)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L7) `typedef QUESTNODE* PQUESTNODE;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L33) `enum { IDD = IDD_DIALOG_QUEST };`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L49) `virtual void DoDataExchange(CDataExchange* pDX);`

## Parser issue locations
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L28) ERROR
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L55) ERROR
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h#L56) ERROR
