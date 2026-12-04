# RanSource/GMTool/PetEditTab.h

Source: [RanSource/GMTool/PetEditTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h)

- Encoding: `utf-8-sig`; lines: 63
- Parsed function definitions: 2; syntax errors: 2
- Project membership: [RanSource/GMTool/GMTool.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L5) `GMToolTab.h` — relative-exact: [RanSource/GMTool/GMToolTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolTab.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L9) `PetEditPageBasic.h` — relative-exact: [RanSource/GMTool/PetEditPageBasic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageBasic.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L11) `PetEditPageInven.h` — relative-exact: [RanSource/GMTool/PetEditPageInven.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageInven.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L12) `PetEditPageSkill.h` — relative-exact: [RanSource/GMTool/PetEditPageSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkill.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L13) `PetEditPageSkillSlot.h` — relative-exact: [RanSource/GMTool/PetEditPageSkillSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L2-L3) **preproc_def** `#define _GMTOOL_PETEDITTAB_H_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L4) **struct_specifier** `GLPET`
- [L15–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L15-L61) **class_specifier** `CPetEditTab`
- [L17–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L17-L20) **field_declaration** `DECLARE_DYNAMIC(CPetEditTab) public: CWnd* m_pWndParent;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L21) **field_declaration** `GLPET* m_pData;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L24) **field_declaration** `CPetEditPageBasic m_PageBasic;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L25) **field_declaration** `CPetEditPageInven m_PageInven;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L26) **field_declaration** `CPetEditPageSkill m_PageSkill;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L27) **field_declaration** `CPetEditPageSkillSlot m_PageSkillSlot;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L33) **declaration** `CPetEditTab(CWnd* pParentWnd = NULL);`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L34) **declaration** `CPetEditTab( GLPET* pData, CRect& rect, LOGFONT logfont, CWnd* pParentWnd = NULL );`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L35) **declaration** `virtual ~CPetEditTab();`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L39) **field_declaration** `CRect m_Rect;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L40) **field_declaration** `BOOL m_bNoTabs;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L41) **field_declaration** `int m_iDistanceFromTop;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L42) **field_declaration** `CFont* m_pFont;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L48) **field_declaration** `void ChangeDialogFont(CWnd* pWnd, CFont* pFont, int nFlag);`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L51) **field_declaration** `virtual BOOL OnInitDialog();`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L52) **field_declaration** `void InitPages();`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L53) **field_declaration** `BOOL SaveInfo();`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L57) **field_declaration** `afx_msg HBRUSH CtlColor(CDC* pDc, UINT uCtlColor);`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L58) **declaration** `DECLARE_MESSAGE_MAP()`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L60) **field_declaration** `virtual BOOL PreTranslateMessage(MSG* pMsg);`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L1) `#ifndef _GMTOOL_PETEDITTAB_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L2) `#define _GMTOOL_PETEDITTAB_H_`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L63) `#endif`

## Function list
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L46) `void NoTabs()` → [`NoTabs`](../../symbols/a1.md#sym-a11954afe2b647b58a508058485d34d994debc18)
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L47) `void SetDistanceFromTop( int iDistance )` → [`SetDistanceFromTop`](../../symbols/03.md#sym-03c418310634a177ce2cb5b75aef3e8ff18abe08)

### NoTabs — [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L46)

`void NoTabs()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L46) **assignment_expression** `m_bNoTabs = TRUE`

### SetDistanceFromTop — [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L47)

`void SetDistanceFromTop( int iDistance )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L47) **assignment_expression** `m_iDistanceFromTop = iDistance`

## Global, member initializer and inline expression evidence
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L20) **binary_expression** `CWnd* m_pWndParent`

## Lexical fallback (review macro or parser coverage)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L21) `GLPET* m_pData;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L33) `CPetEditTab(CWnd* pParentWnd = NULL);`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L34) `CPetEditTab( GLPET* pData, CRect& rect, LOGFONT logfont, CWnd* pParentWnd = NULL );`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L42) `CFont* m_pFont;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L48) `void ChangeDialogFont(CWnd* pWnd, CFont* pFont, int nFlag);`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L57) `afx_msg HBRUSH CtlColor(CDC* pDc, UINT uCtlColor);`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L60) `virtual BOOL PreTranslateMessage(MSG* pMsg);`

## Parser issue locations
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L19) ERROR
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h#L57) ERROR
