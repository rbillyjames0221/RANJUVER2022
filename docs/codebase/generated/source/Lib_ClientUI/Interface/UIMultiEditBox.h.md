# RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h

Source: [RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h)

- Encoding: `utf-8-sig`; lines: 43
- Parsed function definitions: 1; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L2) `UIGroup.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/UIGroup.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIGroup.h)

## Types, fields, declarations, enumerators and macros
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L5) **class_specifier** `CUIEditBox`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L6) **class_specifier** `CD3DFontPar`
- [L8–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L8-L43) **class_specifier** `CUIMultiEditBox`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L10) **field_declaration** `static const INT nDEFAULT_INDEX;`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L12) **field_declaration** `CUIEditBox * m_pEditBox;`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L13) **field_declaration** `INT m_nCurIndex;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L14) **field_declaration** `bool m_bNativeMode;`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L17) **field_declaration** `void Init();`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L18) **field_declaration** `void BeginEdit();`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L19) **field_declaration** `void EndEdit();`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L20) **field_declaration** `void ClearEdit();`
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L22-L23) **field_declaration** `void CreateEditBox ( UIGUID WndID, char* szEditBox, char* szCarrat, BOOL bCarratUseRender, DWORD dwDiffuse, CD3DFontPar* pFont );`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L25) **field_declaration** `void SetText( CString & strText );`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L26) **field_declaration** `INT GetText( CString & strText );`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L28) **field_declaration** `void GoLineUp();`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L29) **field_declaration** `void GoLineDown();`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L30) **field_declaration** `void SetLimitInput( int nLimitInput );`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L34) **field_declaration** `BOOL FindIndexControl();`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L38) **field_declaration** `virtual void TranslateUIMessage ( UIGUID ControlID, DWORD dwMsg );`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L41) **declaration** `CUIMultiEditBox(void);`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L42) **declaration** `virtual ~CUIMultiEditBox(void);`

## Function list
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L33) `void SetEditBox ( CUIEditBox* pEditBox )` → [`SetEditBox`](../../../symbols/81.md#sym-81897619f3cae2200c2de13f898de99f42d8a3b1)

### SetEditBox — [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L33)

`void SetEditBox ( CUIEditBox* pEditBox )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L33) **assignment_expression** `m_pEditBox = pEditBox`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L33) **call_expression** `GASSERT( pEditBox )`

## Call-name cross-reference candidates
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L33)

## Lexical fallback (review macro or parser coverage)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L12) `CUIEditBox * m_pEditBox;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L22) `void CreateEditBox ( UIGUID WndID, char* szEditBox, char* szCarrat, BOOL bCarratUseRender,`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIMultiEditBox.h#L23) `DWORD dwDiffuse, CD3DFontPar* pFont );`
