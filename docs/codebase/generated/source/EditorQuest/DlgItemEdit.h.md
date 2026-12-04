# RanSource/EditorQuest/DlgItemEdit.h

Source: [RanSource/EditorQuest/DlgItemEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.h)

- Encoding: `utf-8-sig`; lines: 31
- Parsed function definitions: 0; syntax errors: 3
- Project membership: [RanSource/EditorQuest/EditorQuest.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/EditorQuest.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.h#L2) `GLItem.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.h)

## Types, fields, declarations, enumerators and macros
- [L7–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.h#L7-L31) **class_specifier** `CDlgItemEdit`
- [L9–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.h#L9-L12) **field_declaration** `DECLARE_DYNAMIC(CDlgItemEdit) public: CDlgItemEdit(CWnd* pParent = NULL);`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.h#L13) **declaration** `virtual ~CDlgItemEdit();`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.h#L16) **enumerator** `IDD = IDD_DIALOG_ITEMEDIT`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.h#L19) **field_declaration** `SITEMCUSTOM m_sITEMCUSTOM;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.h#L22) **field_declaration** `virtual void DoDataExchange(CDataExchange* pDX);`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.h#L24) **declaration** `DECLARE_MESSAGE_MAP()`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.h#L27) **field_declaration** `virtual BOOL OnInitDialog();`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.h#L29) **field_declaration** `afx_msg void OnBnClickedOk();`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.h#L30) **field_declaration** `afx_msg void OnBnClickedCancel();`

## Global, member initializer and inline expression evidence
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.h#L12) **assignment_expression** `pParent = NULL`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.h#L12) **binary_expression** `CWnd* pParent = NULL`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.h#L12) **call_expression** `CDlgItemEdit(CWnd* pParent = NULL)`

## Call-name cross-reference candidates
- [`CDlgItemEdit`](../../symbols/05.md#sym-05e4817645a452e7ee2f0212281ae7de946772e1): [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.h#L12)

## Lexical fallback (review macro or parser coverage)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.h#L16) `enum { IDD = IDD_DIALOG_ITEMEDIT };`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.h#L22) `virtual void DoDataExchange(CDataExchange* pDX);`

## Parser issue locations
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.h#L11) ERROR
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.h#L29) ERROR
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.h#L30) ERROR
