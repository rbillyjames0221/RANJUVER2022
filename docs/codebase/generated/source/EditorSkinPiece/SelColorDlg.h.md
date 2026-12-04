# RanSource/EditorSkinPiece/SelColorDlg.h

Source: [RanSource/EditorSkinPiece/SelColorDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h)

- Encoding: `utf-8-sig`; lines: 183
- Parsed function definitions: 20; syntax errors: 13
- Project membership: [RanSource/EditorSkinPiece/EditorSkinPiece.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/EditorSkinPiece.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L5) `afxwin.h` — external/unresolved
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L6) `resource.h` — relative-exact: [RanSource/EditorSkinPiece/resource.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/resource.h)

## Types, fields, declarations, enumerators and macros
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L11-L12) **preproc_def** `#define COLORSET_TOTAL 20`
- [L12–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L12-L13) **preproc_def** `#define COLORSET_MAX COLORSET_TOTAL - 1`
- [L14–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L14-L62) **class_specifier** `CColorSet`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L60) **field_declaration** `COLORREF m_rgbColors[COLORSET_TOTAL];`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L61) **field_declaration** `POINT m_ptPos[COLORSET_TOTAL];`
- [L66–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L66-L69) **struct_specifier** `POINT_2F`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L67) **field_declaration** `float x;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L68) **field_declaration** `float y;`
- [L73–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L73-L183) **class_specifier** `CSelColorDlg`
- [L75–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L75-L79) **field_declaration** `DECLARE_DYNAMIC(CSelColorDlg) public: // classes constructor/deconstructor CSelColorDlg(CWnd* pParent = NULL);`
- [L80–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L80-L81) **declaration** `CSelColorDlg(BYTE nRedVal, BYTE nGreenVal, BYTE nBlueVal, CWnd *pParent = NULL);`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L82) **declaration** `virtual ~CSelColorDlg();`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L117) **field_declaration** `void RGBtoHLS(COLORREF lRGBColor, BYTE* H, BYTE* L, BYTE* S);`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L118) **field_declaration** `WORD HueToRGB(WORD n1, WORD n2, WORD hue);`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L119) **field_declaration** `DWORD HLStoRGB(WORD hue, WORD lum, WORD sat);`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L122) **field_declaration** `COLORREF GetCustomColor(char nPos);`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L123) **field_declaration** `void SetCustomColor(char nPos, COLORREF rgbColor);`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L126) **enumerator** `IDD = IDD_DLG_COLOR`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L129) **field_declaration** `virtual void DoDataExchange(CDataExchange* pDX);`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L131) **declaration** `DECLARE_MESSAGE_MAP()`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L133) **field_declaration** `afx_msg void OnPaint();`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L134) **field_declaration** `afx_msg BOOL OnSetCursor(CWnd* pWnd, UINT nHitTest, UINT message);`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L135) **field_declaration** `afx_msg void OnLButtonDown(UINT nFlags, CPoint point);`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L136) **field_declaration** `afx_msg void OnMouseMove(UINT nFlags, CPoint point);`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L137) **field_declaration** `afx_msg void OnLButtonUp(UINT nFlags, CPoint point);`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L138) **field_declaration** `afx_msg void OnRButtonDown(UINT nFlags, CPoint point);`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L139) **field_declaration** `afx_msg void OnEnChangeHue();`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L140) **field_declaration** `afx_msg void OnEnChangeSat();`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L141) **field_declaration** `afx_msg void OnEnChangeLum();`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L142) **field_declaration** `afx_msg void OnEnChangeColor();`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L143) **field_declaration** `afx_msg void OnEnChangeRef();`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L145) **field_declaration** `void DDX_TextEx(CDataExchange* pDX, UINT nID, BYTE nMin, BYTE nMax, BYTE &nValue);`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L148) **field_declaration** `void InitCustomColors(bool bMonochrome = false);`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L149) **field_declaration** `void InitColorSpectrum();`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L150) **field_declaration** `void GenColorBar();`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L152) **field_declaration** `void DrawGradBar(CDC* pDC);`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L153) **field_declaration** `void DrawFrameBorder(CDC* pDC, LPRECT rect);`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L154) **field_declaration** `void DrawColorSpectrum(CDC* pDC);`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L155) **field_declaration** `void DrawColorBar(CDC* pDC);`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L156) **field_declaration** `void DrawCurColorBox(CDC* pDC);`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L157) **field_declaration** `void DrawNewColorBox(CDC* pDC);`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L158) **field_declaration** `void DrawCustomColors(CDC* pDC);`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L159) **field_declaration** `void DrawCross(CDC* pDC, LPPOINT ptPos);`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L160) **field_declaration** `void DrawBarArrow(CDC* pDC, int nLum);`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L162) **field_declaration** `void SelectColor(BYTE nRed, BYTE nGreen, BYTE nBlue);`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L163) **field_declaration** `char GetCustomBox(LPPOINT ptPos);`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L165) **field_declaration** `CBitmap m_bmpSpectrum;`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L166) **field_declaration** `CBitmap m_bmpBar;`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L167) **field_declaration** `CPen m_tempPen;`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L168) **field_declaration** `CBrush m_tempBrush;`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L169) **field_declaration** `bool m_bMouseMove;`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L170) **field_declaration** `char nDragMode, nDragSrc;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L171) **field_declaration** `BYTE m_nDragRed, m_nDragGreen, m_nDragBlue;`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L172) **field_declaration** `POINT m_ptPos;`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L174) **field_declaration** `CString m_strRef;`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L175) **field_declaration** `BYTE m_nHue, m_nSat, m_nLum;`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L176) **field_declaration** `BYTE m_nRed, m_nGreen, m_nBlue;`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L177) **field_declaration** `BYTE m_nNewRed, m_nNewGreen, m_nNewBlue;`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L179) **field_declaration** `char m_nInsertPos;`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L182) **field_declaration** `afx_msg void OnBnClickedAddcolour();`

## Conditional compilation and directives
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L11) `#define COLORSET_TOTAL 20`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L12) `#define COLORSET_MAX COLORSET_TOTAL - 1`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L64) `#ifndef POINT_2F`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L71) `#endif`

## Function list
- [L18–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L18-L22) `CColorSet()` → [`CColorSet`](../../symbols/9c.md#sym-9c7193b0148bb53c0c928f5cf1f9c69f96862cdf)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L25) `char GetCount()` → [`GetCount`](../../symbols/81.md#sym-815299f7f5ebb4caa67d646212dcf8f0612c1862)
- [L26–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L26-L29) `void SetColor(int nPos, COLORREF rgbNewColor)` → [`SetColor`](../../symbols/96.md#sym-96a57c4b4e5d0abd3a57eb01b569860a764867d4)
- [L30–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L30-L33) `COLORREF GetColor(int nPos)` → [`GetColor`](../../symbols/3e.md#sym-3e022faf1c7aeb9464839c68e983c7aa24318558)
- [L34–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L34-L38) `void SetPos(int nPos, int nLeft, int nTop)` → [`SetPos`](../../symbols/f1.md#sym-f1f700cbb4241d2fef4f801e7e687f7f5159ed98)
- [L39–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L39-L42) `void SetLeft(int nPos, int nLeft)` → [`SetLeft`](../../symbols/3e.md#sym-3e657af598344b182a35fa8cefeb8a519e51b6ba)
- [L43–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L43-L46) `void SetTop(int nPos, int nTop)` → [`SetTop`](../../symbols/fc.md#sym-fc40433cfbf2ae0ded6cdaa8778522372c0ab03d)
- [L47–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L47-L49) `POINT GetPos(int nPos)` → [`GetPos`](../../symbols/61.md#sym-619d039126d25dda6691f70d5bbd1338b5b8bb0e)
- [L50–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L50-L53) `int GetLeft(int nPos)` → [`GetLeft`](../../symbols/88.md#sym-88f8bcb0037bb1afd4f4db7a63b1f69dbdccb4b3)
- [L54–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L54-L57) `int GetTop(int nPos)` → [`GetTop`](../../symbols/4a.md#sym-4ae2322319f44e6ff4733ecb2065ad9a70d57ad4)
- [L85–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L85-L90) `void SetHLSValue(BYTE hue, BYTE lum, BYTE sat)` → [`SetHLSValue`](../../symbols/25.md#sym-25e4f8b44e5582255fc92afc10c889d11d5bb270)
- [L91–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L91-L94) `void SetHueValue(BYTE hue)` → [`SetHueValue`](../../symbols/a0.md#sym-a04ae903d85848ef29246cf57b366c8e4c13c6d6)
- [L95–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L95-L98) `void SetLumValue(BYTE lum)` → [`SetLumValue`](../../symbols/20.md#sym-20ba1acd7af59da23c22aa967ef0c8cf4cf4e0fc)
- [L99–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L99-L103) `void SetSatValue(BYTE sat)` → [`SetSatValue`](../../symbols/3e.md#sym-3e6c2a9289a7f304dd15b8155010e82c8340c0af)
- [L104–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L104-L106) `void SetColor(COLORREF color)` → [`SetColor`](../../symbols/96.md#sym-96a57c4b4e5d0abd3a57eb01b569860a764867d4)
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L108) `BYTE GetHueValue() const` → [`GetHueValue`](../../symbols/de.md#sym-dec78c7290f266778496589dd5333a880d44541b)
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L109) `BYTE GetSatValue() const` → [`GetSatValue`](../../symbols/c2.md#sym-c23338f071524c046df834d1a6df06e762bb4391)
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L110) `BYTE GetLumValue() const` → [`GetLumValue`](../../symbols/cc.md#sym-cc64a6bb66d799e96edf72bc44f7df0abeddc4d9)
- [L111–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L111-L113) `COLORREF GetColor() const` → [`GetColor`](../../symbols/3e.md#sym-3e022faf1c7aeb9464839c68e983c7aa24318558)
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L114) `CString GetRefCode() const` → [`GetRefCode`](../../symbols/b8.md#sym-b890e6db20f45ae9a3dc8d4f8a949f0bd88f0c0f)

### CColorSet — [L18–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L18-L22)

`CColorSet()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L20) **binary_expression** `nPos < COLORSET_TOTAL`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L20) **for_statement** `for(int nPos = 0; nPos < COLORSET_TOTAL; nPos++)`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L20) **init_declarator** `nPos = 0`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L20) **update_expression** `nPos++`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L21) **assignment_expression** `m_rgbColors[nPos] = RGB(255, 255, 255)`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L21) **call_expression** `RGB(255, 255, 255)`

### GetCount — [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L25)

`char GetCount()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L25) **return_statement** `return COLORSET_TOTAL;`

### SetColor — [L26–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L26-L29)

`void SetColor(int nPos, COLORREF rgbNewColor)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L27) **binary_expression** `nPos < 0`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L27) **binary_expression** `nPos < 0 \|\| nPos > COLORSET_MAX`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L27) **binary_expression** `nPos > COLORSET_MAX`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L27) **if_statement** `if(nPos < 0 \|\| nPos > COLORSET_MAX)`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L27) **return_statement** `return;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L28) **assignment_expression** `m_rgbColors[nPos] = rgbNewColor`

### GetColor — [L30–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L30-L33)

`COLORREF GetColor(int nPos)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L31) **binary_expression** `nPos < 0`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L31) **binary_expression** `nPos < 0 \|\| nPos > COLORSET_MAX`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L31) **binary_expression** `nPos > COLORSET_MAX`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L31) **if_statement** `if(nPos < 0 \|\| nPos > COLORSET_MAX)`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L31) **return_statement** `return NULL;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L32) **return_statement** `return m_rgbColors[nPos];`

### SetPos — [L34–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L34-L38)

`void SetPos(int nPos, int nLeft, int nTop)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L35) **binary_expression** `nPos < 0`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L35) **binary_expression** `nPos < 0 \|\| nPos > COLORSET_MAX`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L35) **binary_expression** `nPos > COLORSET_MAX`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L35) **if_statement** `if(nPos < 0 \|\| nPos > COLORSET_MAX)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L35) **return_statement** `return;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L36) **assignment_expression** `m_ptPos[nPos].x = nLeft`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L37) **assignment_expression** `m_ptPos[nPos].y = nTop`

### SetLeft — [L39–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L39-L42)

`void SetLeft(int nPos, int nLeft)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L40) **binary_expression** `nPos < 0`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L40) **binary_expression** `nPos < 0 \|\| nPos > COLORSET_MAX`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L40) **binary_expression** `nPos > COLORSET_MAX`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L40) **if_statement** `if(nPos < 0 \|\| nPos > COLORSET_MAX)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L40) **return_statement** `return;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L41) **assignment_expression** `m_ptPos[nPos].x = nLeft`

### SetTop — [L43–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L43-L46)

`void SetTop(int nPos, int nTop)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L44) **binary_expression** `nPos < 0`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L44) **binary_expression** `nPos < 0 \|\| nPos > COLORSET_MAX`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L44) **binary_expression** `nPos > COLORSET_MAX`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L44) **if_statement** `if(nPos < 0 \|\| nPos > COLORSET_MAX)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L44) **return_statement** `return;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L45) **assignment_expression** `m_ptPos[nPos].y = nTop`

### GetPos — [L47–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L47-L49)

`POINT GetPos(int nPos)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L48) **return_statement** `return m_ptPos[nPos];`

### GetLeft — [L50–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L50-L53)

`int GetLeft(int nPos)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L51) **binary_expression** `nPos < 0`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L51) **binary_expression** `nPos < 0 \|\| nPos > COLORSET_MAX`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L51) **binary_expression** `nPos > COLORSET_MAX`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L51) **if_statement** `if(nPos < 0 \|\| nPos > COLORSET_MAX)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L51) **return_statement** `return NULL;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L52) **return_statement** `return m_ptPos[nPos].x;`

### GetTop — [L54–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L54-L57)

`int GetTop(int nPos)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L55) **binary_expression** `nPos < 0`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L55) **binary_expression** `nPos < 0 \|\| nPos > COLORSET_MAX`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L55) **binary_expression** `nPos > COLORSET_MAX`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L55) **if_statement** `if(nPos < 0 \|\| nPos > COLORSET_MAX)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L55) **return_statement** `return NULL;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L56) **return_statement** `return m_ptPos[nPos].y;`

### SetHLSValue — [L85–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L85-L90)

`void SetHLSValue(BYTE hue, BYTE lum, BYTE sat)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L86) **assignment_expression** `m_nHue = hue`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L87) **assignment_expression** `m_nLum = lum`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L88) **assignment_expression** `m_nSat = sat`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L89) **call_expression** `Invalidate(FALSE)`

### SetHueValue — [L91–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L91-L94)

`void SetHueValue(BYTE hue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L92) **assignment_expression** `m_nHue = hue`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L93) **call_expression** `Invalidate(FALSE)`

### SetLumValue — [L95–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L95-L98)

`void SetLumValue(BYTE lum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L96) **assignment_expression** `m_nLum = lum`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L97) **call_expression** `Invalidate(FALSE)`

### SetSatValue — [L99–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L99-L103)

`void SetSatValue(BYTE sat)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L101) **assignment_expression** `m_nSat = sat`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L102) **call_expression** `Invalidate(FALSE)`

### SetColor — [L104–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L104-L106)

`void SetColor(COLORREF color)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L105) **call_expression** `GetBValue(color)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L105) **call_expression** `GetGValue(color)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L105) **call_expression** `GetRValue(color)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L105) **call_expression** `SelectColor(GetRValue(color), GetGValue(color), GetBValue(color))`

### GetHueValue — [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L108)

`BYTE GetHueValue() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L108) **return_statement** `return m_nHue;`

### GetSatValue — [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L109)

`BYTE GetSatValue() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L109) **return_statement** `return m_nSat;`

### GetLumValue — [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L110)

`BYTE GetLumValue() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L110) **return_statement** `return m_nLum;`

### GetColor — [L111–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L111-L113)

`COLORREF GetColor() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L112) **call_expression** `RGB(m_nNewRed, m_nNewGreen, m_nNewBlue)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L112) **return_statement** `return RGB(m_nNewRed, m_nNewGreen, m_nNewBlue);`

### GetRefCode — [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L114)

`CString GetRefCode() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L114) **return_statement** `return m_strRef;`

## Global, member initializer and inline expression evidence
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L79) **assignment_expression** `pParent = NULL`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L79) **binary_expression** `CWnd* pParent = NULL`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L79) **call_expression** `CSelColorDlg(CWnd* pParent = NULL)`

## Call-name cross-reference candidates
- [`CSelColorDlg`](../../symbols/89.md#sym-892faefa55e0e42fcc760cdcea192cb13876836d): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L79)
- [`GetBValue`](../../symbols/c8.md#sym-c8e478c47f50c6f2edd200531d6a7ad9e5299b68): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L105)
- [`GetGValue`](../../symbols/56.md#sym-56244c902b933fb7df1a028077b7d5ed956b74e4): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L105)
- [`GetRValue`](../../symbols/3c.md#sym-3c87e04314c458251011b83faf4688ec0166b1b0): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L105)
- [`Invalidate`](../../symbols/0b.md#sym-0bde7e36163179ad70bc8cceff83e36a122cef08): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L89), [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L93), [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L97), [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L102)
- [`RGB`](../../symbols/df.md#sym-df447551b3bb65ff6caf663b288904709cbe550e): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L21), [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L112)
- [`SelectColor`](../../symbols/9f.md#sym-9f64be1d7af1076586fd9cb97333dbe56fd4b0b6): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L105)

## Lexical fallback (review macro or parser coverage)
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L81) `CWnd *pParent = NULL);`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L117) `void RGBtoHLS(COLORREF lRGBColor, BYTE* H, BYTE* L, BYTE* S);`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L126) `enum { IDD = IDD_DLG_COLOR };`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L129) `virtual void DoDataExchange(CDataExchange* pDX);`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L134) `afx_msg BOOL OnSetCursor(CWnd* pWnd, UINT nHitTest, UINT message);`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L145) `void DDX_TextEx(CDataExchange* pDX, UINT nID, BYTE nMin, BYTE nMax, BYTE &nValue);`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L148) `void InitCustomColors(bool bMonochrome = false);`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L152) `void DrawGradBar(CDC* pDC);`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L153) `void DrawFrameBorder(CDC* pDC, LPRECT rect);`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L154) `void DrawColorSpectrum(CDC* pDC);`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L155) `void DrawColorBar(CDC* pDC);`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L156) `void DrawCurColorBox(CDC* pDC);`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L157) `void DrawNewColorBox(CDC* pDC);`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L158) `void DrawCustomColors(CDC* pDC);`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L159) `void DrawCross(CDC* pDC, LPPOINT ptPos);`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L160) `void DrawBarArrow(CDC* pDC, int nLum);`

## Parser issue locations
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L77) ERROR
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L133) ERROR
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L134) ERROR
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L135) ERROR
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L136) ERROR
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L137) ERROR
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L138) ERROR
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L139) ERROR
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L140) ERROR
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L141) ERROR
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L142) ERROR
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L143) ERROR
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h#L182) ERROR
