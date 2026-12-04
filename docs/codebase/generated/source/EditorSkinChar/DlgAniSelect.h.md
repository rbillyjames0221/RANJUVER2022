# RanSource/EditorSkinChar/DlgAniSelect.h

Source: [RanSource/EditorSkinChar/DlgAniSelect.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.h)

- Encoding: `utf-8-sig`; lines: 33
- Parsed function definitions: 0; syntax errors: 2
- Project membership: [RanSource/EditorSkinChar/EditorSkinChar.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.h#L2) `DxSkinChar.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/DxSkinChar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinChar.h)

## Types, fields, declarations, enumerators and macros
- [L7–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.h#L7-L33) **class_specifier** `CDlgAniSelect`
- [L9–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.h#L9-L12) **field_declaration** `DECLARE_DYNAMIC(CDlgAniSelect) public: CDlgAniSelect(CWnd* pParent = NULL, DxSkinChar* pSkin = NULL );`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.h#L13) **declaration** `virtual ~CDlgAniSelect();`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.h#L16) **enumerator** `IDD = IDD_DLG_ANI_SELECT`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.h#L19) **field_declaration** `virtual void DoDataExchange(CDataExchange* pDX);`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.h#L21) **declaration** `DECLARE_MESSAGE_MAP()`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.h#L24) **field_declaration** `CListCtrl m_List_Anim;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.h#L27) **field_declaration** `DxSkinChar* m_pSkin;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.h#L28) **field_declaration** `std::string m_strAni;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.h#L31) **field_declaration** `virtual BOOL OnInitDialog();`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.h#L32) **field_declaration** `afx_msg void OnBnClickedOk();`

## Global, member initializer and inline expression evidence
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.h#L12) **assignment_expression** `pParent = NULL`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.h#L12) **assignment_expression** `pSkin = NULL`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.h#L12) **binary_expression** `CWnd* pParent = NULL`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.h#L12) **binary_expression** `DxSkinChar* pSkin = NULL`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.h#L12) **call_expression** `CDlgAniSelect(CWnd* pParent = NULL, DxSkinChar* pSkin = NULL )`

## Call-name cross-reference candidates
- [`CDlgAniSelect`](../../symbols/46.md#sym-46de06ef6010907b71427689dfe8f81c537a1fc9): [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.h#L12)

## Lexical fallback (review macro or parser coverage)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.h#L16) `enum { IDD = IDD_DLG_ANI_SELECT };`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.h#L19) `virtual void DoDataExchange(CDataExchange* pDX);`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.h#L27) `DxSkinChar* m_pSkin;`

## Parser issue locations
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.h#L11) ERROR
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.h#L32) ERROR
