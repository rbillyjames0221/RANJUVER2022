# RanSource/BugTrap/ImageView.h

Source: [RanSource/BugTrap/ImageView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h)

- Encoding: `utf-8-sig`; lines: 110
- Parsed function definitions: 3; syntax errors: 1
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L18–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L18-L92) **class_specifier** `CImageView`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L22) **declaration** `CImageView(void);`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L24) **declaration** `~CImageView(void);`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L26) **field_declaration** `void Attach(HWND hwnd);`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L28) **field_declaration** `void Detach(void);`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L30) **field_declaration** `void SetImage(HBITMAP hBitmap);`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L32) **field_declaration** `void ResetImage(void);`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L34) **field_declaration** `HBITMAP GetImageHandle(void) const;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L36) **field_declaration** `void FitImage(void);`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L38) **field_declaration** `void ResetSize(void);`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L40) **field_declaration** `void ZoomIn(void);`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L42) **field_declaration** `void ZoomOut(void);`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L47) **enumerator** `LINE_WIDTH = 16`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L49) **enumerator** `NUMBER_OF_CACHED_LINES = 2000`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L51) **enumerator** `CACHE_SIZE = LINE_WIDTH * NUMBER_OF_CACHED_LINES`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L56) **declaration** `CImageView(const CImageView& rImageView);`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L58) **field_declaration** `CImageView& operator=(const CImageView& rImageView);`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L60) **field_declaration** `static LRESULT CALLBACK ImageViewWndProc(HWND hwnd, UINT uMsg, WPARAM wParam, LPARAM lParam);`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L62) **field_declaration** `void DrawImageView(HDC hdc, const RECT* prcPaint);`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L64) **field_declaration** `void ResizeImageView(BOOL bIgnoreScrollPos);`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L66) **field_declaration** `void ScrollImageView(int nScrollBarType, int nScrollCode);`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L68) **field_declaration** `void ResizeImage(void);`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L70) **field_declaration** `void InitVars(void);`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L72) **field_declaration** `void GetBiggestClientRect(RECT* prcClient);`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L75) **field_declaration** `HBITMAP m_hBitmap;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L77) **field_declaration** `SIZE m_szBitmapSize;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L79) **field_declaration** `HBITMAP m_hAdjustedBitmap;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L81) **field_declaration** `SIZE m_szAjustedBitmapSize;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L83) **field_declaration** `HWND m_hwnd;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L85) **field_declaration** `WNDPROC m_pfnOldImageViewWndProc;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L87) **field_declaration** `DWORD m_dwFirstCachedLine;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L89) **field_declaration** `LONG m_lOldStyle;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L91) **field_declaration** `int m_nWheelLines;`

## Function list
- [L94–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L94-L97) `inline CImageView::CImageView(void) : m_hAdjustedBitmap(NULL)` → [`CImageView`](../../symbols/b8.md#sym-b8f4adcaeceb4aa4e92ac713de8efa0be43ba9ad)
- [L99–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L99-L102) `inline CImageView::~CImageView(void)` → [`~CImageView`](../../symbols/98.md#sym-98cf2386e48c786d695b76204d1e3dbc6765bbc4)
- [L107–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L107-L110) `inline HBITMAP CImageView::GetImageHandle(void) const` → [`GetImageHandle`](../../symbols/d0.md#sym-d095dfdfe3f4b900d1722809a92084ce469f4ae5)

### CImageView::CImageView — [L94–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L94-L97)

`inline CImageView::CImageView(void) : m_hAdjustedBitmap(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L96) **call_expression** `InitVars()`

### CImageView::~CImageView — [L99–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L99-L102)

`inline CImageView::~CImageView(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L101) **call_expression** `ResetImage()`

### CImageView::GetImageHandle — [L107–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L107-L110)

`inline HBITMAP CImageView::GetImageHandle(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L109) **return_statement** `return m_hBitmap;`

## Global, member initializer and inline expression evidence
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L51) **binary_expression** `LINE_WIDTH * NUMBER_OF_CACHED_LINES`

## Call-name cross-reference candidates
- [`InitVars`](../../symbols/e8.md#sym-e85898c23538114de12aeb023964b1c62e9a900e): [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L96)
- [`ResetImage`](../../symbols/1d.md#sym-1d05e7d251755c1163ca0fe450c3c88dbc24a131): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L101)

## Lexical fallback (review macro or parser coverage)
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L47) `LINE_WIDTH = 16,`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L49) `NUMBER_OF_CACHED_LINES = 2000,`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L62) `void DrawImageView(HDC hdc, const RECT* prcPaint);`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L72) `void GetBiggestClientRect(RECT* prcClient);`

## Parser issue locations
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h#L60) ERROR
