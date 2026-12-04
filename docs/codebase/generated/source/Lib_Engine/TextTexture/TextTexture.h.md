# RanSource/Lib_Engine/TextTexture/TextTexture.h

Source: [RanSource/Lib_Engine/TextTexture/TextTexture.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h)

- Encoding: `utf-8-sig`; lines: 83
- Parsed function definitions: 4; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L2) `list` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L5) **class_specifier** `CD3DFontX`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L6) **class_specifier** `CTextObject`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L7) **class_specifier** `CTextPart`
- [L14–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L14-L83) **class_specifier** `CTextTexture`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L17) **type_definition** `typedef std::list< CTextPart* > PART_LIST;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L20) **field_declaration** `LPDIRECT3DDEVICEQ m_pd3dDevice;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L21) **field_declaration** `INT m_iHeight;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L22) **field_declaration** `INT m_iTextureSize;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L24) **field_declaration** `LPDIRECT3DTEXTUREQ m_pTexture;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L25) **field_declaration** `VOID* m_pTexData;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L26) **field_declaration** `DWORD m_dwTexSize;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L28) **field_declaration** `HDC m_hDC;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L29) **field_declaration** `HBITMAP m_hBitmap;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L30) **field_declaration** `HBITMAP m_hBitmapOld;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L31) **field_declaration** `DWORD* m_pBits;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L33) **field_declaration** `INT m_iLine;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L34) **field_declaration** `INT* m_pWidth;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L35) **field_declaration** `INT* m_pWidthTemp;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L36) **field_declaration** `INT m_iTopWidth;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L37) **field_declaration** `PART_LIST* m_pListPart;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L39) **field_declaration** `BOOL m_bDelete;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L40) **field_declaration** `BOOL m_bCreate;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L41) **field_declaration** `BOOL m_bCopy;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L44) **declaration** `CTextTexture();`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L45) **declaration** `virtual ~CTextTexture();`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L48) **field_declaration** `virtual BOOL InitDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L49) **field_declaration** `VOID RestoreDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L50) **field_declaration** `VOID FrameMove();`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L51) **field_declaration** `VOID InvalidateDeviceObjects();`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L52) **field_declaration** `virtual VOID DeleteDeviceObjects();`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L55) **field_declaration** `BOOL MarkTextPart( CTextObject* pObject );`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L56) **field_declaration** `VOID CheckTopLength( BOOL& bSucceed, CTextPart* pPart );`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L57) **field_declaration** `VOID MarkLength( BOOL& bSucceed, CTextPart* pPart );`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L59) **field_declaration** `BOOL IsEmpty();`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L62) **field_declaration** `virtual VOID CalcDelete() = 0;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L63) **field_declaration** `virtual VOID CalcTexData( CTextPart* pPart ) = 0;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L64) **field_declaration** `virtual VOID FilterTexture( CTextPart* pPart ) = 0;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L65) **field_declaration** `VOID CalcCreate();`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L66) **field_declaration** `VOID CopyTexture();`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L69) **field_declaration** `VOID SetTexture();`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L72) **field_declaration** `VOID SaveTextureToFile( const TCHAR* pszPath, D3DXIMAGE_FILEFORMAT eType = D3DXIFF_BMP );`

## Function list
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L75) `VOID SetHeight( INT iHeight )` → [`SetHeight`](../../../symbols/b1.md#sym-b1cf8a71c87a2a87fcc1e87d1202c07ce7b06667)
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L77) `VOID SetDelete()` → [`SetDelete`](../../../symbols/02.md#sym-02a326f391e877162cb5918e991fbe5bde5f6828)
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L80) `INT GetHeight()` → [`GetHeight`](../../../symbols/86.md#sym-869452f1b850ce6c1f8bb9ef1e140cfd74a2062d)
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L82) `LPDIRECT3DTEXTUREQ GetTexture()` → [`GetTexture`](../../../symbols/38.md#sym-384a329994743ba88df06334c666168473ee1391)

### SetHeight — [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L75)

`VOID SetHeight( INT iHeight )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L75) **assignment_expression** `m_iHeight = iHeight`

### SetDelete — [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L77)

`VOID SetDelete()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L77) **assignment_expression** `m_bDelete = TRUE`

### GetHeight — [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L80)

`INT GetHeight()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L80) **return_statement** `return m_iHeight;`

### GetTexture — [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L82)

`LPDIRECT3DTEXTUREQ GetTexture()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L82) **return_statement** `return m_pTexture;`

## Lexical fallback (review macro or parser coverage)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L17) `typedef std::list< CTextPart* > PART_LIST;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L25) `VOID* m_pTexData;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L31) `DWORD* m_pBits;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L34) `INT* m_pWidth;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L35) `INT* m_pWidthTemp;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L37) `PART_LIST* m_pListPart;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L55) `BOOL MarkTextPart( CTextObject* pObject );`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L56) `VOID CheckTopLength( BOOL& bSucceed, CTextPart* pPart );`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L57) `VOID MarkLength( BOOL& bSucceed, CTextPart* pPart );`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L62) `virtual VOID CalcDelete() = 0;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L63) `virtual VOID CalcTexData( CTextPart* pPart ) = 0;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L64) `virtual VOID FilterTexture( CTextPart* pPart ) = 0;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h#L72) `VOID SaveTextureToFile( const TCHAR* pszPath, D3DXIMAGE_FILEFORMAT eType = D3DXIFF_BMP );`
