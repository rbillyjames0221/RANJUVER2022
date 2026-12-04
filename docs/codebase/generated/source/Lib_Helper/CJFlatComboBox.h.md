# RanSource/Lib_Helper/CJFlatComboBox.h

Source: [RanSource/Lib_Helper/CJFlatComboBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h)

- Encoding: `cp1252`; lines: 190
- Parsed function definitions: 1; syntax errors: 10
- Project membership: [RanSource/Lib_Helper/Lib_Helper.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Lib_Helper.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L106–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L106-L107) **preproc_def** `#define __CJFLATCOMBOBOX_H__`
- [L114–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L114-L178) **class_specifier** `CCJFlatComboBox`
- [L116–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L116-L122) **field_declaration** `DECLARE_DYNAMIC(CCJFlatComboBox) public: // Default constructor // CCJFlatComboBox();`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L126) **declaration** `virtual ~CCJFlatComboBox();`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L130) **field_declaration** `int m_nOffset;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L131) **field_declaration** `BOOL m_bLBtnDown;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L132) **field_declaration** `BOOL m_bPainted;`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L133) **field_declaration** `BOOL m_bHasFocus;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L134) **field_declaration** `BOOL m_bAutoComp;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L135) **field_declaration** `COLORREF m_clrBtnHilite;`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L136) **field_declaration** `COLORREF m_clrBtnShadow;`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L137) **field_declaration** `COLORREF m_clrBtnFace;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L141) **enum_specifier** `STATE`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L141) **enumerator** `normal = 1`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L141) **enumerator** `pressed = 3`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L141) **enumerator** `raised = 2`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L147) **field_declaration** `void EnableAutoCompletion(BOOL bEnable=TRUE);`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L154) **field_declaration** `void DrawCombo(STATE eState, COLORREF clrTopLeft, COLORREF clrBottomRight);`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L160) **field_declaration** `virtual BOOL PreTranslateMessage(MSG* pMsg);`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L166) **field_declaration** `afx_msg void OnMouseMove(UINT nFlags, CPoint point);`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L167) **field_declaration** `afx_msg void OnLButtonDown(UINT nFlags, CPoint point);`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L168) **field_declaration** `afx_msg void OnLButtonUp(UINT nFlags, CPoint point);`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L169) **field_declaration** `afx_msg void OnTimer(UINT nIDEvent);`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L170) **field_declaration** `afx_msg void OnPaint();`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L171) **field_declaration** `afx_msg void OnSetFocus();`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L172) **field_declaration** `afx_msg void OnKillFocus();`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L173) **field_declaration** `afx_msg void OnEditUpdate();`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L174) **field_declaration** `afx_msg void OnSysColorChange();`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L177) **declaration** `DECLARE_MESSAGE_MAP()`

## Conditional compilation and directives
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L105) `#ifndef __CJFLATCOMBOBOX_H__`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L106) `#define __CJFLATCOMBOBOX_H__`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L108) `#if _MSC_VER > 1000`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L110) `#endif`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L190) `#endif`

## Function list
- [L184–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L184-L185) `inline void CCJFlatComboBox::EnableAutoCompletion(BOOL bEnable/*=TRUE*/)` → [`EnableAutoCompletion`](../../symbols/02.md#sym-02e1ebcb1baf2df34cc574c96ac4e0e4c4dd912e)

### CCJFlatComboBox::EnableAutoCompletion — [L184–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L184-L185)

`inline void CCJFlatComboBox::EnableAutoCompletion(BOOL bEnable/*=TRUE*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L185) **assignment_expression** `m_bAutoComp = bEnable`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L185) **call_expression** `::IsWindow(m_hWnd)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L185) **call_expression** `ASSERT(::IsWindow(m_hWnd))`

## Global, member initializer and inline expression evidence
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L108) **binary_expression** `_MSC_VER > 1000`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L122) **call_expression** `CCJFlatComboBox()`

## Call-name cross-reference candidates
- [`ASSERT`](../../symbols/a3.md#sym-a3a5eee11eff02ce7d4eb6baf308a0819841a071): [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L185)
- [`CCJFlatComboBox`](../../symbols/2f.md#sym-2fdf9804bb2d41fa1149700ec895785a740fef0d): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L122)
- [`IsWindow`](../../symbols/47.md#sym-479815d152ad101a76e515f09ffeddae1f0f2a0d): [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L185)

## Lexical fallback (review macro or parser coverage)
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L141) `enum STATE { normal = 1, raised = 2, pressed = 3 };`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L160) `virtual BOOL PreTranslateMessage(MSG* pMsg);`

## Parser issue locations
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L118) ERROR
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L166) ERROR
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L167) ERROR
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L168) ERROR
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L169) ERROR
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L170) ERROR
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L171) ERROR
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L172) ERROR
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L173) ERROR
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CJFlatComboBox.h#L174) ERROR
