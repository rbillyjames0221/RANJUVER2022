# RanSource/GMTool/DlgCharCopy.h

Source: [RanSource/GMTool/DlgCharCopy.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h)

- Encoding: `utf-8-sig`; lines: 43
- Parsed function definitions: 0; syntax errors: 3
- Project membership: [RanSource/GMTool/GMTool.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L2) `GLDefine.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)

## Types, fields, declarations, enumerators and macros
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L5) **struct_specifier** `SCHARDATA2`
- [L9–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L9-L43) **class_specifier** `CDlgCharCopy`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L11) **field_declaration** `DECLARE_DYNAMIC(CDlgCharCopy)`
- [L14–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L14-L17) **declaration** `CDlgCharCopy(CWnd* pParent = NULL, DWORD dwCHARID = SNATIVEID::ID_NULL, DWORD dwUSERID = SNATIVEID::ID_NULL, std::string strNAME = "<string>" );`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L18) **declaration** `virtual ~CDlgCharCopy();`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L21) **enumerator** `IDD = IDD_DLG_CHARCOPY`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L24) **field_declaration** `virtual void DoDataExchange(CDataExchange* pDX);`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L26) **declaration** `DECLARE_MESSAGE_MAP()`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L29) **field_declaration** `SCHARDATA2* m_pData;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L30) **field_declaration** `DWORD m_dwCHARID;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L31) **field_declaration** `DWORD m_dwUSERID;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L32) **field_declaration** `std::string m_strNAME;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L35) **field_declaration** `BOOL CheckUser();`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L36) **field_declaration** `BOOL CheckName();`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L39) **field_declaration** `virtual BOOL OnInitDialog();`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L40) **field_declaration** `afx_msg void OnBnClickedCopyButtonCheckuser();`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L41) **field_declaration** `afx_msg void OnBnClickedCopyButtonCheckname();`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L42) **field_declaration** `afx_msg void OnBnClickedCopyButtonCopy();`

## Lexical fallback (review macro or parser coverage)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L14) `CDlgCharCopy(CWnd* pParent = NULL,`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L15) `DWORD dwCHARID = SNATIVEID::ID_NULL,`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L16) `DWORD dwUSERID = SNATIVEID::ID_NULL,`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L17) `std::string strNAME = "<string>" );`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L21) `enum { IDD = IDD_DLG_CHARCOPY };`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L24) `virtual void DoDataExchange(CDataExchange* pDX);`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L29) `SCHARDATA2* m_pData;`

## Parser issue locations
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L40) ERROR
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L41) ERROR
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h#L42) ERROR
