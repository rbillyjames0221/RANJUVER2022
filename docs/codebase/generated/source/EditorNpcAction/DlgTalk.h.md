# RanSource/EditorNpcAction/DlgTalk.h

Source: [RanSource/EditorNpcAction/DlgTalk.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h)

- Encoding: `utf-8-sig`; lines: 35
- Parsed function definitions: 1; syntax errors: 2
- Project membership: [RanSource/EditorNpcAction/EditorNpcAction.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcAction.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h#L2) `NpcDialogueSet.h` — basename-candidate: [RanSource/Lib_Client/NpcTalk/NpcDialogueSet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogueSet.h)

## Types, fields, declarations, enumerators and macros
- [L6–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h#L6-L35) **class_specifier** `CDlgTalk`
- [L8–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h#L8-L11) **field_declaration** `DECLARE_DYNAMIC(CDlgTalk) public: CDlgTalk(CWnd* pParent = NULL);`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h#L12) **declaration** `CDlgTalk(CNpcDialogueSet* pNpcDialogueSet, CWnd* pParent = NULL);`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h#L13) **declaration** `virtual ~CDlgTalk();`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h#L16) **enumerator** `IDD = IDD_DIALOG_TALK`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h#L19) **field_declaration** `virtual void DoDataExchange(CDataExchange* pDX);`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h#L22) **field_declaration** `CListBox m_listNpcTalk;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h#L23) **field_declaration** `DWORD m_dwNpcID;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h#L24) **field_declaration** `CNpcDialogueSet* m_pNpcDialogueSet;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h#L29) **declaration** `DECLARE_MESSAGE_MAP()`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h#L32) **field_declaration** `virtual BOOL OnInitDialog();`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h#L34) **field_declaration** `afx_msg void OnLbnSelchangeListSelect();`

## Function list
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h#L27) `void SetDialogueSet( CNpcDialogueSet* pNpcDialogueSet )` → [`SetDialogueSet`](../../symbols/a9.md#sym-a991b298ed3f72fc50495fa974ad6703970732f2)

### SetDialogueSet — [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h#L27)

`void SetDialogueSet( CNpcDialogueSet* pNpcDialogueSet )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h#L27) **assignment_expression** `m_pNpcDialogueSet = pNpcDialogueSet`

## Global, member initializer and inline expression evidence
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h#L11) **assignment_expression** `pParent = NULL`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h#L11) **binary_expression** `CWnd* pParent = NULL`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h#L11) **call_expression** `CDlgTalk(CWnd* pParent = NULL)`

## Call-name cross-reference candidates
- [`CDlgTalk`](../../symbols/75.md#sym-75583b3f34cf1f52bef20721b3cb1a91d5479ce5): [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h#L11)

## Lexical fallback (review macro or parser coverage)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h#L12) `CDlgTalk(CNpcDialogueSet* pNpcDialogueSet, CWnd* pParent = NULL);`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h#L16) `enum { IDD = IDD_DIALOG_TALK };`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h#L19) `virtual void DoDataExchange(CDataExchange* pDX);`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h#L24) `CNpcDialogueSet* m_pNpcDialogueSet;`

## Parser issue locations
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h#L10) ERROR
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h#L34) ERROR
