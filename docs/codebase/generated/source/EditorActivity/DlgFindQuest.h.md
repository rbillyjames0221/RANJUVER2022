# RanSource/EditorActivity/DlgFindQuest.h

Source: [RanSource/EditorActivity/DlgFindQuest.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h)

- Encoding: `utf-8-sig`; lines: 60
- Parsed function definitions: 1; syntax errors: 3
- Project membership: [RanSource/EditorActivity/EditorActivity.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/EditorActivity.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L2) `GLQuestMan.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLQuestMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestMan.h)

## Types, fields, declarations, enumerators and macros
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L6) **type_definition** `typedef GLQuestMan::SNODE QUESTNODE;`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L7) **type_definition** `typedef QUESTNODE* PQUESTNODE;`
- [L9–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L9-L21) **struct_specifier** `SQUESTDATA`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L11) **field_declaration** `DWORD dwQUESTID;`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L12) **field_declaration** `std::string strQUESTNAME;`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L13) **field_declaration** `std::string strQUESTFILE;`
- [L25–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L25-L60) **class_specifier** `CDlgFindQuest`
- [L27–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L27-L30) **field_declaration** `DECLARE_DYNAMIC(CDlgFindQuest) public: CDlgFindQuest(CWnd* pParent = NULL);`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L31) **declaration** `virtual ~CDlgFindQuest();`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L34) **enumerator** `IDD = IDD_DLG_FIND_QUEST`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L37) **field_declaration** `virtual void DoDataExchange(CDataExchange* pDX);`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L39) **declaration** `DECLARE_MESSAGE_MAP()`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L42) **field_declaration** `CListCtrl m_List;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L43) **field_declaration** `std::vector<SQUESTDATA> m_vecData;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L44) **field_declaration** `std::vector<SQUESTDATA> m_vecResult;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L47) **field_declaration** `SQUESTDATA m_sSelected;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L50) **field_declaration** `void ReadQuests();`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L51) **field_declaration** `void ShowResults();`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L52) **field_declaration** `void DataSearch();`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L54) **field_declaration** `SQUESTDATA* GetQuestData( DWORD dwQUESTID );`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L57) **field_declaration** `virtual BOOL OnInitDialog();`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L58) **field_declaration** `afx_msg void OnBnClickedButtonOk();`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L59) **field_declaration** `afx_msg void OnBnClickedButtonHelperSearch();`

## Function list
- [L15–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L15-L20) `SQUESTDATA () : dwQUESTID( NULL )` → [`SQUESTDATA`](../../symbols/7a.md#sym-7ab5a6c80f7413c8863d0ede54900c21a724523c)

### SQUESTDATA — [L15–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L15-L20)

`SQUESTDATA () : dwQUESTID( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L18) **assignment_expression** `strQUESTNAME = "<string>"`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L19) **assignment_expression** `strQUESTFILE = "<string>"`

## Global, member initializer and inline expression evidence
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L30) **assignment_expression** `pParent = NULL`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L30) **binary_expression** `CWnd* pParent = NULL`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L30) **call_expression** `CDlgFindQuest(CWnd* pParent = NULL)`

## Call-name cross-reference candidates
- [`CDlgFindQuest`](../../symbols/d9.md#sym-d964ff55d8a1d030dc922b4711aa34a76827e770): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L30)

## Lexical fallback (review macro or parser coverage)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L7) `typedef QUESTNODE* PQUESTNODE;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L34) `enum { IDD = IDD_DLG_FIND_QUEST };`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L37) `virtual void DoDataExchange(CDataExchange* pDX);`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L54) `SQUESTDATA* GetQuestData( DWORD dwQUESTID );`

## Parser issue locations
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L29) ERROR
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L58) ERROR
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/DlgFindQuest.h#L59) ERROR
