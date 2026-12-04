# RanSource/GMTool/SelColorDlg.cpp — part 1

[Back to file index](SelColorDlg.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L14) `SelColorDlg.h` — relative-exact: [RanSource/GMTool/SelColorDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L15) `.\selcolordlg.h` — relative-casefold: [RanSource/GMTool/SelColorDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.h)


## Types, fields, declarations, enumerators and macros
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L18) **declaration** `CColorSet SetColorDlg_Custom;`
- [L160–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L160-L161) **preproc_def** `#define HLSMAX 240 // H,L, and S vary over 0-HLSMAX`
- [L161–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L161-L162) **preproc_def** `#define RGBMAX 255 // R,G, and B vary over 0-RGBMAX`
- [L168–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L168-L169) **preproc_def** `#define UNDEFINED (HLSMAX * 2 / 3)`


## Conditional compilation and directives
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L160) `#define HLSMAX 240`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L161) `#define RGBMAX 255`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L168) `#define UNDEFINED (HLSMAX * 2 / 3)`


## Function list
- [L23–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L23-L41) `CSelColorDlg::CSelColorDlg(CWnd* pParent /*=NULL*/) : CDialog(CSelColorDlg::IDD, pParent), nDragMode(-1), nDragSrc(-1), m_nHue(0), m_nSat(240), m_nLum(120), m_nRed(255), m_nGreen(0), m_nBlue(0), m_nNewRed(255), m_nNewGreen(0), m_nNewBlue(0), m_nInsertPos(0)` → [`CSelColorDlg`](../../symbols/89.md#sym-892faefa55e0e42fcc760cdcea192cb13876836d)
- [L43–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L43-L70) `CSelColorDlg::CSelColorDlg(BYTE nRedVal, BYTE nGreenVal, BYTE nBlueVal, CWnd *pParent /*=NULL*/) : CDialog(CSelColorDlg::IDD, pParent), nDragMode(-1), nDragSrc(-1), m_nHue(0), m_nSat(0), m_nLum(0), m_nRed(nRedVal), m_nGreen(nGreenVal), m_nBlue(nBlueVal), m_nNewRed(nRedVal), m_nNewGreen(nGreenVal), m_nNewBlue(nBlueVal), m_nInsertPos(0)` → [`CSelColorDlg`](../../symbols/89.md#sym-892faefa55e0e42fcc760cdcea192cb13876836d)
- [L72–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L72-L79) `CSelColorDlg::~CSelColorDlg()` → [`~CSelColorDlg`](../../symbols/54.md#sym-546bfed0dc0347ecb4ff2a316c9592202da290ad)
- [L81–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L81-L124) `void CSelColorDlg::DDX_TextEx(CDataExchange* pDX, UINT nID, BYTE nMin, BYTE nMax, BYTE &nValue)` → [`DDX_TextEx`](../../symbols/7c.md#sym-7c032238d2aaa903f2482dce7517fe2de891486d)
- [L126–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L126-L137) `void CSelColorDlg::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L170–217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L170-L217) `void CSelColorDlg::RGBtoHLS(COLORREF lRGBColor, BYTE* H, BYTE* L, BYTE* S)` → [`RGBtoHLS`](../../symbols/1b.md#sym-1bc9ab091a3f3632bdb8eac01d134c34b7ece248)
- [L219–237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L219-L237) `WORD CSelColorDlg::HueToRGB(WORD n1, WORD n2, WORD hue)` → [`HueToRGB`](../../symbols/35.md#sym-359d59544f4b9ab7f44e8c07ba0cea3fb6060e69)
- [L239–266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L239-L266) `DWORD CSelColorDlg::HLStoRGB(WORD hue, WORD lum, WORD sat)` → [`HLStoRGB`](../../symbols/9c.md#sym-9cbe872117f9b6125db22c630832e1a2634529b5)
- [L268–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L268-L289) `void CSelColorDlg::OnPaint()` → [`OnPaint`](../../symbols/84.md#sym-84e3dcb1fce4926a35d97c63ac37663200378fca)
- [L291–304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L291-L304) `BOOL CSelColorDlg::OnSetCursor(CWnd* pWnd, UINT nHitTest, UINT message)` → [`OnSetCursor`](../../symbols/f4.md#sym-f4fa4cbc679af9c7ec8345824d9e2c26fc47f246)
- [L306–452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L306-L452) `void CSelColorDlg::OnLButtonDown(UINT nFlags, CPoint point)` → [`OnLButtonDown`](../../symbols/3e.md#sym-3eebe818e6401b6b5488490a3ab7ec5d1caaf94e)
- [L454–534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L454-L534) `void CSelColorDlg::OnMouseMove(UINT nFlags, CPoint point)` → [`OnMouseMove`](../../symbols/8e.md#sym-8e355ca5ee4cc8298f634fa33c4d68201af06211)
- [L536–598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L536-L598) `void CSelColorDlg::OnLButtonUp(UINT nFlags, CPoint point)` → [`OnLButtonUp`](../../symbols/fd.md#sym-fdad8c702551068c02ee879bb2de18eb3dd1f267)
- [L600–610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L600-L610) `void CSelColorDlg::OnRButtonDown(UINT nFlags, CPoint point)` → [`OnRButtonDown`](../../symbols/95.md#sym-951709e931fc957f726d1dd964d439a3b94e69e3)
- [L612–635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L612-L635) `void CSelColorDlg::InitCustomColors(bool bMonochrome /*=false*/)` → [`InitCustomColors`](../../symbols/3c.md#sym-3c893107650652e065e42b572c1660a9dad40a28)
- [L637–699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L637-L699) `void CSelColorDlg::InitColorSpectrum()` → [`InitColorSpectrum`](../../symbols/75.md#sym-752a3285b6b78c31b92e0ffb39beaa2fd339f176)
- [L701–727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L701-L727) `void CSelColorDlg::DrawGradBar(CDC* pDC)` → [`DrawGradBar`](../../symbols/dc.md#sym-dc8689bafd8a83c30f7193370ab0e59254ca67f3)
- [L729–743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L729-L743) `void CSelColorDlg::DrawFrameBorder(CDC* pDC, LPRECT rect)` → [`DrawFrameBorder`](../../symbols/59.md#sym-597cde2799e11450f3c6b0529f78fa30a23c85b7)
- [L745–791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L745-L791) `void CSelColorDlg::GenColorBar()` → [`GenColorBar`](../../symbols/76.md#sym-763424a8f298f7ce1fed3cc327d3c7cc31794d26)
- [L793–805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L793-L805) `void CSelColorDlg::DrawColorSpectrum(CDC* pDC)` → [`DrawColorSpectrum`](../../symbols/8c.md#sym-8c6eaf8fa3ebba70985d2de1739b2ef4ad7175b6)
- [L807–819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L807-L819) `void CSelColorDlg::DrawColorBar(CDC* pDC)` → [`DrawColorBar`](../../symbols/81.md#sym-818b78a1fdeda66432d97d796933b1f04c7fa1b8)
- [L821–832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L821-L832) `void CSelColorDlg::DrawCurColorBox(CDC* pDC)` → [`DrawCurColorBox`](../../symbols/63.md#sym-6343189b52656c384778f54f8addf4fbe09fd154)
- [L834–845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L834-L845) `void CSelColorDlg::DrawNewColorBox(CDC* pDC)` → [`DrawNewColorBox`](../../symbols/32.md#sym-32549b770cadd7970022a5f35338dc87b4a62c07)
- [L847–876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L847-L876) `void CSelColorDlg::DrawCustomColors(CDC* pDC)` → [`DrawCustomColors`](../../symbols/37.md#sym-3737da394f728a42162d0f100a7872392abfbd3a)
- [L878–910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L878-L910) `void CSelColorDlg::DrawCross(CDC* pDC, LPPOINT ptPos)` → [`DrawCross`](../../symbols/3e.md#sym-3e1273249784c18fbb651001c6b1fe52a9ee0a8c)
- [L912–935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L912-L935) `void CSelColorDlg::DrawBarArrow(CDC* pDC, int nLum)` → [`DrawBarArrow`](../../symbols/d9.md#sym-d9bd8e67b10f0b177d7cbb78e0c04c0c693c6b37)
- [L937–973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L937-L973) `void CSelColorDlg::OnEnChangeHue()` → [`OnEnChangeHue`](../../symbols/27.md#sym-2712fa663046ca01ad39018a4747e11c80a560f0)
- [L975–1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L975-L1010) `void CSelColorDlg::OnEnChangeSat()` → [`OnEnChangeSat`](../../symbols/52.md#sym-521c2e340a814baf945ea587a8b0e3cb8a8b2660)
- [L1012–1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L1012-L1033) `void CSelColorDlg::OnEnChangeLum()` → [`OnEnChangeLum`](../../symbols/db.md#sym-db753fe86eee12ba1b81785c1043792c2414924f)
- [L1035–1071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L1035-L1071) `void CSelColorDlg::OnEnChangeColor()` → [`OnEnChangeColor`](../../symbols/b1.md#sym-b1eec588fe1c4614f26bbbee316ded66ebbea11c)
- [L1073–1081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L1073-L1081) `void CSelColorDlg::OnEnChangeRef()` → [`OnEnChangeRef`](../../symbols/af.md#sym-af5f7a985a4a564561f8bcb4aaec5304d532d249)
- [L1083–1117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L1083-L1117) `void CSelColorDlg::SelectColor(BYTE nRed, BYTE nGreen, BYTE nBlue)` → [`SelectColor`](../../symbols/9f.md#sym-9f64be1d7af1076586fd9cb97333dbe56fd4b0b6)
- [L1119–1134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L1119-L1134) `char CSelColorDlg::GetCustomBox(LPPOINT ptPos)` → [`GetCustomBox`](../../symbols/d9.md#sym-d916996351e1a649f5c677573e50578d7ded5ff8)
- [L1136–1140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L1136-L1140) `COLORREF CSelColorDlg::GetCustomColor(char nPos)` → [`GetCustomColor`](../../symbols/87.md#sym-87c00b10f9d9144900e5feccb92d58648ad34e78)
- [L1142–1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L1142-L1146) `void CSelColorDlg::SetCustomColor(char nPos, COLORREF rgbColor)` → [`SetCustomColor`](../../symbols/c3.md#sym-c384fd2ae51c733066c50e5dc284a81347b84224)
- [L1148–1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L1148-L1183) `void CSelColorDlg::OnBnClickedAddcolour()` → [`OnBnClickedAddcolour`](../../symbols/1d.md#sym-1deba0c435ea61b28bdc84365c726cf4575bf373)


### CSelColorDlg::CSelColorDlg — [L23–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L23-L41)

`CSelColorDlg::CSelColorDlg(CWnd* pParent /*=NULL*/) : CDialog(CSelColorDlg::IDD, pParent), nDragMode(-1), nDragSrc(-1), m_nHue(0), m_nSat(240), m_nLum(120), m_nRed(255), m_nGreen(0), m_nBlue(0), m_nNewRed(255), m_nNewGreen(0), m_nNewBlue(0), m_nInsertPos(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L30) **assignment_expression** `m_ptPos.x = m_ptPos.y = 0`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L30) **assignment_expression** `m_ptPos.y = 0`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L32) **call_expression** `m_strRef.Format("<string>", m_nNewRed, m_nNewGreen, m_nNewBlue)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L35) **call_expression** `InitCustomColors()`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L38) **call_expression** `InitColorSpectrum()`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L40) **call_expression** `GenColorBar()`


### CSelColorDlg::CSelColorDlg — [L43–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L43-L70)

`CSelColorDlg::CSelColorDlg(BYTE nRedVal, BYTE nGreenVal, BYTE nBlueVal, CWnd *pParent /*=NULL*/) : CDialog(CSelColorDlg::IDD, pParent), nDragMode(-1), nDragSrc(-1), m_nHue(0), m_nSat(0), m_nLum(0), m_nRed(nRedVal), m_nGreen(nGreenVal), m_nBlue(nBlueVal), m_nNewRed(nRedVal), m_nNewGreen(nGreenVal), m_nNewBlue(nBlueVal), m_nInsertPos(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L54) **call_expression** `RGB(nRedVal, nGreenVal, nBlueVal)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L54) **call_expression** `RGBtoHLS(RGB(nRedVal, nGreenVal, nBlueVal), &m_nHue, &m_nLum, &m_nSat)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L55) **assignment_expression** `m_ptPos.x = (long)(((float)m_nHue / 239.0f) * 190.0f)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L55) **binary_expression** `((float)m_nHue / 239.0f) * 190.0f`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L55) **binary_expression** `(float)m_nHue / 239.0f`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L55) **cast_expression** `(float)m_nHue`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L55) **cast_expression** `(long)(((float)m_nHue / 239.0f) * 190.0f)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L56) **assignment_expression** `m_ptPos.y = (long)(190.0f - (((float)m_nSat / 240.0f) * 190.0f))`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L56) **binary_expression** `((float)m_nSat / 240.0f) * 190.0f`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L56) **binary_expression** `(float)m_nSat / 240.0f`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L56) **binary_expression** `190.0f - (((float)m_nSat / 240.0f) * 190.0f)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L56) **cast_expression** `(float)m_nSat`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L56) **cast_expression** `(long)(190.0f - (((float)m_nSat / 240.0f) * 190.0f))`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L57) **assignment_expression** `m_ptPos.x = 0`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L57) **binary_expression** `m_ptPos.x < 0`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L57) **if_statement** `if(m_ptPos.x < 0)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L58) **assignment_expression** `m_ptPos.x = 190`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L58) **binary_expression** `m_ptPos.x > 190`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L58) **if_statement** `if(m_ptPos.x > 190)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L59) **assignment_expression** `m_ptPos.y = 0`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L59) **binary_expression** `m_ptPos.y < 0`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L59) **if_statement** `if(m_ptPos.y < 0)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L60) **assignment_expression** `m_ptPos.y = 190`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L60) **binary_expression** `m_ptPos.y > 190`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L60) **if_statement** `if(m_ptPos.y > 190)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L61) **call_expression** `m_strRef.Format("<string>", m_nNewRed, m_nNewGreen, m_nNewBlue)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L64) **call_expression** `InitCustomColors()`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L67) **call_expression** `InitColorSpectrum()`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L69) **call_expression** `GenColorBar()`


### CSelColorDlg::~CSelColorDlg — [L72–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L72-L79)

`CSelColorDlg::~CSelColorDlg()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L75) **call_expression** `m_bmpSpectrum.DeleteObject()`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L76) **call_expression** `m_bmpBar.DeleteObject()`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L77) **call_expression** `m_tempPen.DeleteObject()`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L78) **call_expression** `m_tempBrush.DeleteObject()`


### CSelColorDlg::DDX_TextEx — [L81–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L81-L124)

`void CSelColorDlg::DDX_TextEx(CDataExchange* pDX, UINT nID, BYTE nMin, BYTE nMax, BYTE &nValue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L83) **call_expression** `GetDlgItem(nID)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L83) **cast_expression** `(CEdit*)GetDlgItem(nID)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L83) **init_declarator** `* pCurEdit = (CEdit*)GetDlgItem(nID)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L85) **if_statement** `if(pDX->m_bSaveAndValidate)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L87) **call_expression** `pCurEdit->GetWindowText(strTemp)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L88) **call_expression** `strTemp.GetLength()`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L88) **init_declarator** `nLength = strTemp.GetLength()`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L88) **init_declarator** `nOffset = 0`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L89) **binary_expression** `nPos < nLength`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L89) **for_statement** `for(int nPos = 0; nPos < nLength; nPos++)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L89) **init_declarator** `nPos = 0`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L89) **update_expression** `nPos++`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L91) **binary_expression** `nPos - nOffset`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L91) **init_declarator** `nCurChar = strTemp[nPos - nOffset]`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L92) **binary_expression** `isalpha(nCurChar) \|\| !isalnum(nCurChar)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L92) **call_expression** `isalnum(nCurChar)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L92) **call_expression** `isalpha(nCurChar)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L92) **if_statement** `if(isalpha(nCurChar) \|\| !isalnum(nCurChar))`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L92) **unary_expression** `!isalnum(nCurChar)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L94) **call_expression** `strTemp.Delete(nPos)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L95) **update_expression** `nOffset++`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L98) **call_expression** `strTemp.IsEmpty()`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L98) **if_statement** `if(!strTemp.IsEmpty())`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L98) **unary_expression** `!strTemp.IsEmpty()`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L100) **call_expression** `atoi(strTemp)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L100) **init_declarator** `nVal = atoi(strTemp)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L101) **assignment_expression** `nVal = nMin`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L101) **binary_expression** `nVal < nMin`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L101) **if_statement** `if(nVal < nMin)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L102) **assignment_expression** `nVal = nMax`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L102) **binary_expression** `nVal > nMax`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L102) **if_statement** `if(nVal > nMax)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L103) **assignment_expression** `nValue = nVal`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L105) **call_expression** `itoa(nValue, szTemp, 10)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L106) **assignment_expression** `strTemp = szTemp`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L109) **call_expression** `pCurEdit->GetSel(nStart, nEnd)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L110) **call_expression** `pCurEdit->SetWindowText(strTemp)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L111) **call_expression** `pCurEdit->SetSel(nStart, nEnd)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L115) **assignment_expression** `nValue = nMin`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L115) **binary_expression** `nValue < nMin`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L115) **if_statement** `if(nValue < nMin)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L116) **assignment_expression** `nValue = nMax`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L116) **binary_expression** `nValue > nMax`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L116) **if_statement** `if(nValue > nMax)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L118) **call_expression** `pCurEdit->GetSel(nStart, nEnd)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L119) **assignment_expression** `nEnd = nStart`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L120) **call_expression** `strTemp.Format("<string>", nValue)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L121) **call_expression** `pCurEdit->SetWindowText(strTemp)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L122) **call_expression** `pCurEdit->SetSel(nStart, nEnd)`


### CSelColorDlg::DoDataExchange — [L126–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L126-L137)

`void CSelColorDlg::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L128) **call_expression** `CDialog::DoDataExchange(pDX)`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L129) **call_expression** `DDX_Text(pDX, IDC_REF, m_strRef)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L131) **call_expression** `DDX_TextEx(pDX, IDC_HUE, 0, 239, m_nHue)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L132) **call_expression** `DDX_TextEx(pDX, IDC_SAT, 0, 240, m_nSat)`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L133) **call_expression** `DDX_TextEx(pDX, IDC_LUM, 0, 240, m_nLum)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L134) **call_expression** `DDX_TextEx(pDX, IDC_RED, 0, 255, m_nNewRed)`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L135) **call_expression** `DDX_TextEx(pDX, IDC_GREEN, 0, 255, m_nNewGreen)`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L136) **call_expression** `DDX_TextEx(pDX, IDC_BLUE, 0, 255, m_nNewBlue)`


### CSelColorDlg::RGBtoHLS — [L170–217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L170-L217)

`void CSelColorDlg::RGBtoHLS(COLORREF lRGBColor, BYTE* H, BYTE* L, BYTE* S)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L177) **assignment_expression** `R = GetRValue(lRGBColor)`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L177) **call_expression** `GetRValue(lRGBColor)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L178) **assignment_expression** `G = GetGValue(lRGBColor)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L178) **call_expression** `GetGValue(lRGBColor)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L179) **assignment_expression** `B = GetBValue(lRGBColor)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L179) **call_expression** `GetBValue(lRGBColor)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L182) **assignment_expression** `cMax = (BYTE)max(max(R, G), B)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L182) **call_expression** `max(R, G)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L182) **call_expression** `max(max(R, G), B)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L182) **cast_expression** `(BYTE)max(max(R, G), B)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L183) **assignment_expression** `cMin = (BYTE)min(min(R, G), B)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L183) **call_expression** `min(R, G)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L183) **call_expression** `min(min(R, G), B)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L183) **cast_expression** `(BYTE)min(min(R, G), B)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L184) **assignment_expression** `*L = (((cMax + cMin) * HLSMAX) + RGBMAX) / (2 * RGBMAX)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L184) **binary_expression** `(((cMax + cMin) * HLSMAX) + RGBMAX) / (2 * RGBMAX)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L184) **binary_expression** `((cMax + cMin) * HLSMAX) + RGBMAX`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L184) **binary_expression** `(cMax + cMin) * HLSMAX`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L184) **binary_expression** `2 * RGBMAX`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L184) **binary_expression** `cMax + cMin`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L186) **binary_expression** `cMax == cMin`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L186) **if_statement** `if(cMax == cMin) // r = g = b --> achromatic case`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L188) **assignment_expression** `*S = 0`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L189) **assignment_expression** `*H = UNDEFINED`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L194) **binary_expression** `*L <= (HLSMAX / 2)`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L194) **binary_expression** `HLSMAX / 2`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L194) **if_statement** `if(*L <= (HLSMAX / 2))`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L195) **assignment_expression** `*S = (((cMax - cMin) * HLSMAX) + ((cMax + cMin) / 2)) / (cMax + cMin)`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L195) **binary_expression** `(((cMax - cMin) * HLSMAX) + ((cMax + cMin) / 2)) / (cMax + cMin)`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L195) **binary_expression** `((cMax - cMin) * HLSMAX) + ((cMax + cMin) / 2)`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L195) **binary_expression** `(cMax + cMin) / 2`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L195) **binary_expression** `(cMax - cMin) * HLSMAX`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L195) **binary_expression** `cMax + cMin`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L195) **binary_expression** `cMax - cMin`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L197) **binary_expression** `((cMax - cMin) * HLSMAX) + ((2 * RGBMAX - cMax - cMin) / 2)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L197) **binary_expression** `(2 * RGBMAX - cMax - cMin) / 2`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L197) **binary_expression** `(cMax - cMin) * HLSMAX`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L197) **binary_expression** `2 * RGBMAX`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L197) **binary_expression** `2 * RGBMAX - cMax`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L197) **binary_expression** `2 * RGBMAX - cMax - cMin`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L197) **binary_expression** `cMax - cMin`
- [L197–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L197-L198) **assignment_expression** `*S = (((cMax - cMin) * HLSMAX) + ((2 * RGBMAX - cMax - cMin) / 2)) / (2 * RGBMAX - cMax - cMin)`
- [L197–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L197-L198) **binary_expression** `(((cMax - cMin) * HLSMAX) + ((2 * RGBMAX - cMax - cMin) / 2)) / (2 * RGBMAX - cMax - cMin)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L198) **binary_expression** `2 * RGBMAX`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L198) **binary_expression** `2 * RGBMAX - cMax`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L198) **binary_expression** `2 * RGBMAX - cMax - cMin`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L201) **assignment_expression** `Rdelta = (((cMax - R) * (HLSMAX / 6)) + ((cMax - cMin) / 2)) / (cMax - cMin)`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L201) **binary_expression** `(((cMax - R) * (HLSMAX / 6)) + ((cMax - cMin) / 2)) / (cMax - cMin)`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L201) **binary_expression** `((cMax - R) * (HLSMAX / 6)) + ((cMax - cMin) / 2)`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L201) **binary_expression** `(cMax - R) * (HLSMAX / 6)`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L201) **binary_expression** `(cMax - cMin) / 2`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L201) **binary_expression** `HLSMAX / 6`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L201) **binary_expression** `cMax - R`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L201) **binary_expression** `cMax - cMin`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L202) **assignment_expression** `Gdelta = (((cMax - G) * (HLSMAX / 6)) + ((cMax - cMin) / 2)) / (cMax - cMin)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L202) **binary_expression** `(((cMax - G) * (HLSMAX / 6)) + ((cMax - cMin) / 2)) / (cMax - cMin)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L202) **binary_expression** `((cMax - G) * (HLSMAX / 6)) + ((cMax - cMin) / 2)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L202) **binary_expression** `(cMax - G) * (HLSMAX / 6)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L202) **binary_expression** `(cMax - cMin) / 2`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L202) **binary_expression** `HLSMAX / 6`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L202) **binary_expression** `cMax - G`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L202) **binary_expression** `cMax - cMin`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L203) **assignment_expression** `Bdelta = (((cMax - B) * (HLSMAX / 6)) + ((cMax - cMin) / 2)) / (cMax - cMin)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L203) **binary_expression** `(((cMax - B) * (HLSMAX / 6)) + ((cMax - cMin) / 2)) / (cMax - cMin)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L203) **binary_expression** `((cMax - B) * (HLSMAX / 6)) + ((cMax - cMin) / 2)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L203) **binary_expression** `(cMax - B) * (HLSMAX / 6)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L203) **binary_expression** `(cMax - cMin) / 2`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L203) **binary_expression** `HLSMAX / 6`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L203) **binary_expression** `cMax - B`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L203) **binary_expression** `cMax - cMin`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L205) **binary_expression** `R == cMax`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L205) **if_statement** `if(R == cMax)`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L206) **assignment_expression** `*H = Bdelta - Gdelta`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L206) **binary_expression** `Bdelta - Gdelta`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L207) **binary_expression** `G == cMax`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L207) **if_statement** `if(G == cMax)`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L208) **assignment_expression** `*H = (HLSMAX / 3) + Rdelta - Bdelta`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L208) **binary_expression** `(HLSMAX / 3) + Rdelta`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L208) **binary_expression** `(HLSMAX / 3) + Rdelta - Bdelta`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L208) **binary_expression** `HLSMAX / 3`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L210) **assignment_expression** `*H = ((2 * HLSMAX) / 3) + Gdelta - Rdelta`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L210) **binary_expression** `((2 * HLSMAX) / 3) + Gdelta`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L210) **binary_expression** `((2 * HLSMAX) / 3) + Gdelta - Rdelta`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L210) **binary_expression** `(2 * HLSMAX) / 3`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L210) **binary_expression** `2 * HLSMAX`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L212) **binary_expression** `*H < 0`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L212) **if_statement** `if(*H < 0)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L213) **assignment_expression** `*H += HLSMAX`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L214) **binary_expression** `*H > HLSMAX`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L214) **if_statement** `if(*H > HLSMAX)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L215) **assignment_expression** `*H -= HLSMAX`


### CSelColorDlg::HueToRGB — [L219–237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L219-L237)

`WORD CSelColorDlg::HueToRGB(WORD n1, WORD n2, WORD hue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L222) **binary_expression** `hue < 0`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L222) **if_statement** `if(hue < 0)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L223) **assignment_expression** `hue += HLSMAX`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L225) **binary_expression** `hue > HLSMAX`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L225) **if_statement** `if(hue > HLSMAX)`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L226) **assignment_expression** `hue -= HLSMAX`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L229) **binary_expression** `HLSMAX / 6`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L229) **binary_expression** `hue < (HLSMAX / 6)`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L229) **if_statement** `if(hue < (HLSMAX / 6))`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L230) **binary_expression** `((n2 - n1) * hue + (HLSMAX / 12)) / (HLSMAX / 6)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L230) **binary_expression** `(n2 - n1) * hue`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L230) **binary_expression** `(n2 - n1) * hue + (HLSMAX / 12)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L230) **binary_expression** `HLSMAX / 12`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L230) **binary_expression** `HLSMAX / 6`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L230) **binary_expression** `n1 + (((n2 - n1) * hue + (HLSMAX / 12)) / (HLSMAX / 6))`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L230) **binary_expression** `n2 - n1`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L230) **return_statement** `return (n1 + (((n2 - n1) * hue + (HLSMAX / 12)) / (HLSMAX / 6)));`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L231) **binary_expression** `HLSMAX / 2`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L231) **binary_expression** `hue < (HLSMAX / 2)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L231) **if_statement** `if(hue < (HLSMAX / 2))`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L232) **return_statement** `return (n2);`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L233) **binary_expression** `(HLSMAX * 2) / 3`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L233) **binary_expression** `HLSMAX * 2`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L233) **binary_expression** `hue < ((HLSMAX * 2) / 3)`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L233) **if_statement** `if(hue < ((HLSMAX * 2) / 3))`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L234) **binary_expression** `((HLSMAX * 2) / 3) - hue`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L234) **binary_expression** `((n2 - n1) * (((HLSMAX * 2) / 3) - hue) + (HLSMAX / 12)) / (HLSMAX / 6)`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L234) **binary_expression** `(HLSMAX * 2) / 3`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L234) **binary_expression** `(n2 - n1) * (((HLSMAX * 2) / 3) - hue)`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L234) **binary_expression** `(n2 - n1) * (((HLSMAX * 2) / 3) - hue) + (HLSMAX / 12)`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L234) **binary_expression** `HLSMAX * 2`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L234) **binary_expression** `HLSMAX / 12`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L234) **binary_expression** `HLSMAX / 6`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L234) **binary_expression** `n1 + (((n2 - n1) * (((HLSMAX * 2) / 3) - hue) + (HLSMAX / 12)) / (HLSMAX / 6))`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L234) **binary_expression** `n2 - n1`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L234) **return_statement** `return (n1 + (((n2 - n1) * (((HLSMAX * 2) / 3) - hue) + (HLSMAX / 12)) / (HLSMAX / 6)));`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L236) **return_statement** `return n1;`


### CSelColorDlg::HLStoRGB — [L239–266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L239-L266)

`DWORD CSelColorDlg::HLStoRGB(WORD hue, WORD lum, WORD sat)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L244) **binary_expression** `sat == 0`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L244) **if_statement** `if(sat == 0) // achromatic case`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L246) **assignment_expression** `B = (lum * RGBMAX) / HLSMAX`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L246) **assignment_expression** `G = B = (lum * RGBMAX) / HLSMAX`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L246) **assignment_expression** `R = G = B = (lum * RGBMAX) / HLSMAX`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L246) **binary_expression** `(lum * RGBMAX) / HLSMAX`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L246) **binary_expression** `lum * RGBMAX`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L247) **binary_expression** `hue != UNDEFINED`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L247) **if_statement** `if(hue != UNDEFINED)`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L254) **binary_expression** `HLSMAX / 2`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L254) **binary_expression** `lum <= (HLSMAX / 2)`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L254) **if_statement** `if (lum <= (HLSMAX / 2))`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L255) **assignment_expression** `Magic2 = (lum * (HLSMAX + sat) + (HLSMAX / 2)) / HLSMAX`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L255) **binary_expression** `(lum * (HLSMAX + sat) + (HLSMAX / 2)) / HLSMAX`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L255) **binary_expression** `HLSMAX + sat`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L255) **binary_expression** `HLSMAX / 2`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L255) **binary_expression** `lum * (HLSMAX + sat)`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L255) **binary_expression** `lum * (HLSMAX + sat) + (HLSMAX / 2)`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L257) **assignment_expression** `Magic2 = lum + sat - ((lum * sat) + (HLSMAX / 2)) / HLSMAX`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L257) **binary_expression** `((lum * sat) + (HLSMAX / 2)) / HLSMAX`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L257) **binary_expression** `(lum * sat) + (HLSMAX / 2)`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L257) **binary_expression** `HLSMAX / 2`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L257) **binary_expression** `lum * sat`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L257) **binary_expression** `lum + sat`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L257) **binary_expression** `lum + sat - ((lum * sat) + (HLSMAX / 2)) / HLSMAX`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L258) **assignment_expression** `Magic1 = 2 * lum - Magic2`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L258) **binary_expression** `2 * lum`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L258) **binary_expression** `2 * lum - Magic2`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L261) **assignment_expression** `R = (HueToRGB(Magic1, Magic2, hue + (HLSMAX / 3)) * RGBMAX + (HLSMAX / 2)) / HLSMAX`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L261) **binary_expression** `(HueToRGB(Magic1, Magic2, hue + (HLSMAX / 3)) * RGBMAX + (HLSMAX / 2)) / HLSMAX`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L261) **binary_expression** `HLSMAX / 2`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L261) **binary_expression** `HLSMAX / 3`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L261) **binary_expression** `HueToRGB(Magic1, Magic2, hue + (HLSMAX / 3)) * RGBMAX`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L261) **binary_expression** `HueToRGB(Magic1, Magic2, hue + (HLSMAX / 3)) * RGBMAX + (HLSMAX / 2)`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L261) **binary_expression** `hue + (HLSMAX / 3)`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L261) **call_expression** `HueToRGB(Magic1, Magic2, hue + (HLSMAX / 3))`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L262) **assignment_expression** `G = (HueToRGB(Magic1, Magic2, hue) * RGBMAX + (HLSMAX / 2)) / HLSMAX`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L262) **binary_expression** `(HueToRGB(Magic1, Magic2, hue) * RGBMAX + (HLSMAX / 2)) / HLSMAX`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L262) **binary_expression** `HLSMAX / 2`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L262) **binary_expression** `HueToRGB(Magic1, Magic2, hue) * RGBMAX`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L262) **binary_expression** `HueToRGB(Magic1, Magic2, hue) * RGBMAX + (HLSMAX / 2)`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L262) **call_expression** `HueToRGB(Magic1, Magic2, hue)`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L263) **assignment_expression** `B = (HueToRGB(Magic1, Magic2, hue - (HLSMAX / 3)) * RGBMAX + (HLSMAX / 2)) / HLSMAX`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L263) **binary_expression** `(HueToRGB(Magic1, Magic2, hue - (HLSMAX / 3)) * RGBMAX + (HLSMAX / 2)) / HLSMAX`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L263) **binary_expression** `HLSMAX / 2`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L263) **binary_expression** `HLSMAX / 3`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L263) **binary_expression** `HueToRGB(Magic1, Magic2, hue - (HLSMAX / 3)) * RGBMAX`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L263) **binary_expression** `HueToRGB(Magic1, Magic2, hue - (HLSMAX / 3)) * RGBMAX + (HLSMAX / 2)`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L263) **binary_expression** `hue - (HLSMAX / 3)`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L263) **call_expression** `HueToRGB(Magic1, Magic2, hue - (HLSMAX / 3))`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L265) **call_expression** `RGB(R, G, B)`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L265) **return_statement** `return(RGB(R, G, B));`


### CSelColorDlg::OnPaint — [L268–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L268-L289)

`void CSelColorDlg::OnPaint()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L270) **init_declarator** `dc(this)`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L273) **call_expression** `DrawGradBar(&dc)`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L275) **call_expression** `DrawColorSpectrum(&dc)`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L277) **call_expression** `DrawColorBar(&dc)`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L279) **call_expression** `DrawCross(&dc, &m_ptPos)`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L281) **call_expression** `DrawBarArrow(&dc, m_nLum)`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L283) **call_expression** `DrawCurColorBox(&dc)`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L284) **call_expression** `DrawNewColorBox(&dc)`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L286) **call_expression** `DrawCustomColors(&dc)`


### CSelColorDlg::OnSetCursor — [L291–304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L291-L304)

`BOOL CSelColorDlg::OnSetCursor(CWnd* pWnd, UINT nHitTest, UINT message)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L294) **binary_expression** `nDragMode != -1`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L294) **if_statement** `if(nDragMode != -1)`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L297) **call_expression** `AfxGetResourceHandle()`
- [L297–298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L297-L298) **call_expression** `LoadCursor(AfxGetResourceHandle(), MAKEINTRESOURCE(IDC_DRAGITEM))`
- [L297–298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L297-L298) **call_expression** `SetCursor(LoadCursor(AfxGetResourceHandle(), MAKEINTRESOURCE(IDC_DRAGITEM)))`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L298) **call_expression** `MAKEINTRESOURCE(IDC_DRAGITEM)`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L300) **return_statement** `return TRUE;`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L303) **call_expression** `CDialog::OnSetCursor(pWnd, nHitTest, message)`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L303) **return_statement** `return CDialog::OnSetCursor(pWnd, nHitTest, message);`


### CSelColorDlg::OnLButtonDown — [L306–452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L306-L452)

`void CSelColorDlg::OnLButtonDown(UINT nFlags, CPoint point)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L309) **binary_expression** `point.x <= 204`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L309) **binary_expression** `point.x >= 14`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L309) **binary_expression** `point.x >= 14 && point.x <= 204`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L309) **if_statement** `if(point.x >= 14 && point.x <= 204 && point.y >= 13 && point.y <= 203)`
- [L309–310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L309-L310) **binary_expression** `point.x >= 14 && point.x <= 204 && point.y >= 13`
- [L309–310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L309-L310) **binary_expression** `point.x >= 14 && point.x <= 204 && point.y >= 13 && point.y <= 203`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L310) **binary_expression** `point.y <= 203`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L310) **binary_expression** `point.y >= 13`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L313) **init_declarator** `dc(this)`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L316) **call_expression** `SetCapture()`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L319) **assignment_expression** `nDragMode = 0`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L322) **call_expression** `DrawColorSpectrum(&dc)`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L325) **assignment_expression** `m_ptPos.x = point.x - 14`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L325) **binary_expression** `point.x - 14`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L326) **assignment_expression** `m_ptPos.y = point.y - 13`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L326) **binary_expression** `point.y - 13`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L327) **assignment_expression** `m_ptPos.x = 0`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L327) **binary_expression** `m_ptPos.x < 0`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L327) **if_statement** `if(m_ptPos.x < 0)`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L328) **assignment_expression** `m_ptPos.x = 190`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L328) **binary_expression** `m_ptPos.x > 190`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L328) **if_statement** `if(m_ptPos.x > 190)`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L329) **assignment_expression** `m_ptPos.y = 0`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L329) **binary_expression** `m_ptPos.y < 0`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L329) **if_statement** `if(m_ptPos.y < 0)`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L330) **assignment_expression** `m_ptPos.y = 190`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L330) **binary_expression** `m_ptPos.y > 190`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L330) **if_statement** `if(m_ptPos.y > 190)`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L333) **call_expression** `DrawCross(&dc, &m_ptPos)`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L336) **assignment_expression** `m_nHue = (BYTE)(((float)m_ptPos.x / 190.0f) * 239.0f)`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L336) **binary_expression** `((float)m_ptPos.x / 190.0f) * 239.0f`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L336) **binary_expression** `(float)m_ptPos.x / 190.0f`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L336) **call_expression** `(BYTE)(((float)m_ptPos.x / 190.0f) * 239.0f)`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L336) **cast_expression** `(float)m_ptPos.x`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L337) **assignment_expression** `m_nSat = (BYTE)(240.0f - (((float)m_ptPos.y / 190.0f) * 240.0f))`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L337) **binary_expression** `((float)m_ptPos.y / 190.0f) * 240.0f`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L337) **binary_expression** `(float)m_ptPos.y / 190.0f`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L337) **binary_expression** `240.0f - (((float)m_ptPos.y / 190.0f) * 240.0f)`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L337) **call_expression** `(BYTE)(240.0f - (((float)m_ptPos.y / 190.0f) * 240.0f))`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L337) **cast_expression** `(float)m_ptPos.y`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L338) **call_expression** `HLStoRGB(m_nHue, m_nLum, m_nSat)`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L338) **init_declarator** `rgbColor = HLStoRGB(m_nHue, m_nLum, m_nSat)`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L339) **assignment_expression** `m_nNewRed = GetRValue(rgbColor)`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L339) **call_expression** `GetRValue(rgbColor)`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L340) **assignment_expression** `m_nNewGreen = GetGValue(rgbColor)`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L340) **call_expression** `GetGValue(rgbColor)`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L341) **assignment_expression** `m_nNewBlue = GetBValue(rgbColor)`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L341) **call_expression** `GetBValue(rgbColor)`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L342) **call_expression** `m_strRef.Format("<string>", m_nNewRed, m_nNewGreen, m_nNewBlue)`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L345) **call_expression** `GenColorBar()`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L347) **call_expression** `DrawColorBar(&dc)`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L349) **call_expression** `DrawNewColorBox(&dc)`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L352) **call_expression** `UpdateData(FALSE)`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L355) **binary_expression** `point.x <= 238`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L355) **binary_expression** `point.x >= 218`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L355) **binary_expression** `point.x >= 218 && point.x <= 238`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L355) **if_statement** `if(point.x >= 218 && point.x <= 238 && point.y >= 13 && point.y <= 203)`
- [L355–356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L355-L356) **binary_expression** `point.x >= 218 && point.x <= 238 && point.y >= 13`
- [L355–356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L355-L356) **binary_expression** `point.x >= 218 && point.x <= 238 && point.y >= 13 && point.y <= 203`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L356) **binary_expression** `point.y <= 203`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L356) **binary_expression** `point.y >= 13`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L359) **init_declarator** `dc(this)`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L362) **call_expression** `SetCapture()`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L365) **assignment_expression** `nDragMode = 1`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L368) **assignment_expression** `m_nLum = (BYTE)(((point.y - 13.0f) / 190.0f) * 240.0f)`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L368) **binary_expression** `((point.y - 13.0f) / 190.0f) * 240.0f`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L368) **binary_expression** `(point.y - 13.0f) / 190.0f`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L368) **binary_expression** `point.y - 13.0f`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L368) **call_expression** `(BYTE)(((point.y - 13.0f) / 190.0f) * 240.0f)`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L369) **assignment_expression** `m_nLum = 0`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L369) **binary_expression** `point.y < 13`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L369) **if_statement** `if(point.y < 13)`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L370) **assignment_expression** `m_nLum = 240`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L370) **binary_expression** `point.y > 203`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L370) **if_statement** `if(point.y > 203)`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L371) **assignment_expression** `m_nLum = 240 - m_nLum`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L371) **binary_expression** `240 - m_nLum`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L374) **call_expression** `DrawBarArrow(&dc, m_nLum)`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L377) **assignment_expression** `m_nHue = (BYTE)((m_ptPos.x / 190.0f) * 239.0f)`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L377) **binary_expression** `(m_ptPos.x / 190.0f) * 239.0f`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L377) **binary_expression** `m_ptPos.x / 190.0f`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L377) **call_expression** `(BYTE)((m_ptPos.x / 190.0f) * 239.0f)`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L378) **assignment_expression** `m_nSat = (BYTE)(240.0f - ((m_ptPos.y / 190.0f) * 240.0f))`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L378) **binary_expression** `(m_ptPos.y / 190.0f) * 240.0f`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L378) **binary_expression** `240.0f - ((m_ptPos.y / 190.0f) * 240.0f)`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L378) **binary_expression** `m_ptPos.y / 190.0f`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L378) **call_expression** `(BYTE)(240.0f - ((m_ptPos.y / 190.0f) * 240.0f))`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L379) **call_expression** `HLStoRGB(m_nHue, m_nLum, m_nSat)`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L379) **init_declarator** `rgbColor = HLStoRGB(m_nHue, m_nLum, m_nSat)`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L380) **assignment_expression** `m_nNewRed = GetRValue(rgbColor)`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L380) **call_expression** `GetRValue(rgbColor)`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L381) **assignment_expression** `m_nNewGreen = GetGValue(rgbColor)`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L381) **call_expression** `GetGValue(rgbColor)`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L382) **assignment_expression** `m_nNewBlue = GetBValue(rgbColor)`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L382) **call_expression** `GetBValue(rgbColor)`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L383) **call_expression** `m_strRef.Format("<string>", m_nNewRed, m_nNewGreen, m_nNewBlue)`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L386) **call_expression** `DrawNewColorBox(&dc)`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L389) **call_expression** `UpdateData(FALSE)`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L392) **binary_expression** `point.x <= 316`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L392) **binary_expression** `point.x >= 272`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L392) **binary_expression** `point.x >= 272 && point.x <= 316`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L392) **if_statement** `if(point.x >= 272 && point.x <= 316 && point.y >= 30 && point.y <= 49)`
- [L392–393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L392-L393) **binary_expression** `point.x >= 272 && point.x <= 316 && point.y >= 30`
- [L392–393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L392-L393) **binary_expression** `point.x >= 272 && point.x <= 316 && point.y >= 30 && point.y <= 49`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L393) **binary_expression** `point.y <= 49`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L393) **binary_expression** `point.y >= 30`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L396) **assignment_expression** `nDragMode = 2`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L398) **assignment_expression** `nDragSrc = -3`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L401) **assignment_expression** `m_bMouseMove = false`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L404) **assignment_expression** `m_nDragRed = m_nRed`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L405) **assignment_expression** `m_nDragGreen = m_nGreen`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L406) **assignment_expression** `m_nDragBlue = m_nBlue`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L409) **call_expression** `SendMessage(WM_SETCURSOR)`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L412) **binary_expression** `point.x <= 403`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L412) **binary_expression** `point.x >= 359`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L412) **binary_expression** `point.x >= 359 && point.x <= 403`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L412) **if_statement** `if(point.x >= 359 && point.x <= 403 && point.y >= 30 && point.y <= 49)`
- [L412–413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L412-L413) **binary_expression** `point.x >= 359 && point.x <= 403 && point.y >= 30`
- [L412–413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L412-L413) **binary_expression** `point.x >= 359 && point.x <= 403 && point.y >= 30 && point.y <= 49`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L413) **binary_expression** `point.y <= 49`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L413) **binary_expression** `point.y >= 30`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L416) **assignment_expression** `nDragMode = 2`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L418) **assignment_expression** `nDragSrc = -2`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L421) **assignment_expression** `m_bMouseMove = false`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L424) **assignment_expression** `m_nDragRed = m_nNewRed`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L425) **assignment_expression** `m_nDragGreen = m_nNewGreen`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L426) **assignment_expression** `m_nDragBlue = m_nNewBlue`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L431) **call_expression** `GetCustomBox(&point)`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L431) **init_declarator** `nCustomBox = GetCustomBox(&point)`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L432) **binary_expression** `nCustomBox != -1`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L432) **if_statement** `if(nCustomBox != -1)`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L435) **assignment_expression** `nDragMode = 2`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L437) **assignment_expression** `nDragSrc = nCustomBox`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L440) **assignment_expression** `m_bMouseMove = false`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L443) **call_expression** `SetColorDlg_Custom.GetColor(nCustomBox)`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L443) **init_declarator** `rgbColor = SetColorDlg_Custom.GetColor(nCustomBox)`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L445) **assignment_expression** `m_nDragRed = GetRValue(rgbColor)`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L445) **call_expression** `GetRValue(rgbColor)`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L446) **assignment_expression** `m_nDragGreen = GetGValue(rgbColor)`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L446) **call_expression** `GetGValue(rgbColor)`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L447) **assignment_expression** `m_nDragBlue = GetBValue(rgbColor)`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L447) **call_expression** `GetBValue(rgbColor)`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L451) **call_expression** `CDialog::OnLButtonDown(nFlags, point)`


### CSelColorDlg::OnMouseMove — [L454–534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L454-L534)

`void CSelColorDlg::OnMouseMove(UINT nFlags, CPoint point)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L457) **binary_expression** `nDragMode == 0`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L457) **if_statement** `if(nDragMode == 0)`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L460) **init_declarator** `dc(this)`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L463) **call_expression** `DrawColorSpectrum(&dc)`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L466) **assignment_expression** `m_ptPos.x = point.x - 14`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L466) **binary_expression** `point.x - 14`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L467) **assignment_expression** `m_ptPos.y = point.y - 13`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L467) **binary_expression** `point.y - 13`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L468) **assignment_expression** `m_ptPos.x = 0`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L468) **binary_expression** `m_ptPos.x < 0`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L468) **if_statement** `if(m_ptPos.x < 0)`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L469) **assignment_expression** `m_ptPos.x = 190`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L469) **binary_expression** `m_ptPos.x > 190`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L469) **if_statement** `if(m_ptPos.x > 190)`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L470) **assignment_expression** `m_ptPos.y = 0`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L470) **binary_expression** `m_ptPos.y < 0`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L470) **if_statement** `if(m_ptPos.y < 0)`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L471) **assignment_expression** `m_ptPos.y = 190`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L471) **binary_expression** `m_ptPos.y > 190`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L471) **if_statement** `if(m_ptPos.y > 190)`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L474) **call_expression** `DrawCross(&dc, &m_ptPos)`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L477) **assignment_expression** `m_nHue = (BYTE)((m_ptPos.x / 190.0f) * 239.0f)`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L477) **binary_expression** `(m_ptPos.x / 190.0f) * 239.0f`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L477) **binary_expression** `m_ptPos.x / 190.0f`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L477) **call_expression** `(BYTE)((m_ptPos.x / 190.0f) * 239.0f)`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L478) **assignment_expression** `m_nSat = (BYTE)(240.0f - ((m_ptPos.y / 190.0f) * 240.0f))`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L478) **binary_expression** `(m_ptPos.y / 190.0f) * 240.0f`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L478) **binary_expression** `240.0f - ((m_ptPos.y / 190.0f) * 240.0f)`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L478) **binary_expression** `m_ptPos.y / 190.0f`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L478) **call_expression** `(BYTE)(240.0f - ((m_ptPos.y / 190.0f) * 240.0f))`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L479) **call_expression** `HLStoRGB(m_nHue, m_nLum, m_nSat)`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L479) **init_declarator** `rgbColor = HLStoRGB(m_nHue, m_nLum, m_nSat)`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L480) **assignment_expression** `m_nNewRed = GetRValue(rgbColor)`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L480) **call_expression** `GetRValue(rgbColor)`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L481) **assignment_expression** `m_nNewGreen = GetGValue(rgbColor)`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L481) **call_expression** `GetGValue(rgbColor)`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L482) **assignment_expression** `m_nNewBlue = GetBValue(rgbColor)`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L482) **call_expression** `GetBValue(rgbColor)`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L483) **call_expression** `m_strRef.Format("<string>", m_nNewRed, m_nNewGreen, m_nNewBlue)`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L486) **call_expression** `GenColorBar()`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L488) **call_expression** `DrawColorBar(&dc)`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L490) **call_expression** `DrawNewColorBox(&dc)`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L493) **call_expression** `UpdateData(FALSE)`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L495) **binary_expression** `nDragMode == 1`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L495) **if_statement** `if(nDragMode == 1)`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L498) **init_declarator** `dc(this)`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L501) **assignment_expression** `m_nLum = (BYTE)(((point.y - 13.0f) / 190.0f) * 240.0f)`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L501) **binary_expression** `((point.y - 13.0f) / 190.0f) * 240.0f`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L501) **binary_expression** `(point.y - 13.0f) / 190.0f`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L501) **binary_expression** `point.y - 13.0f`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L501) **call_expression** `(BYTE)(((point.y - 13.0f) / 190.0f) * 240.0f)`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L502) **assignment_expression** `m_nLum = 0`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L502) **binary_expression** `point.y < 13`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L502) **if_statement** `if(point.y < 13)`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L503) **assignment_expression** `m_nLum = 240`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L503) **binary_expression** `point.y > 203`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L503) **if_statement** `if(point.y > 203)`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L504) **assignment_expression** `m_nLum = 240 - m_nLum`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L504) **binary_expression** `240 - m_nLum`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L507) **call_expression** `DrawBarArrow(&dc, m_nLum)`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L510) **assignment_expression** `m_nHue = (BYTE)((m_ptPos.x / 190.0f) * 239.0f)`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L510) **binary_expression** `(m_ptPos.x / 190.0f) * 239.0f`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L510) **binary_expression** `m_ptPos.x / 190.0f`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L510) **call_expression** `(BYTE)((m_ptPos.x / 190.0f) * 239.0f)`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L511) **assignment_expression** `m_nSat = (BYTE)(240.0f - ((m_ptPos.y / 190.0f) * 240.0f))`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L511) **binary_expression** `(m_ptPos.y / 190.0f) * 240.0f`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L511) **binary_expression** `240.0f - ((m_ptPos.y / 190.0f) * 240.0f)`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L511) **binary_expression** `m_ptPos.y / 190.0f`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L511) **call_expression** `(BYTE)(240.0f - ((m_ptPos.y / 190.0f) * 240.0f))`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L512) **call_expression** `HLStoRGB(m_nHue, m_nLum, m_nSat)`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L512) **init_declarator** `rgbColor = HLStoRGB(m_nHue, m_nLum, m_nSat)`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L513) **assignment_expression** `m_nNewRed = GetRValue(rgbColor)`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L513) **call_expression** `GetRValue(rgbColor)`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L514) **assignment_expression** `m_nNewGreen = GetGValue(rgbColor)`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L514) **call_expression** `GetGValue(rgbColor)`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L515) **assignment_expression** `m_nNewBlue = GetBValue(rgbColor)`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L515) **call_expression** `GetBValue(rgbColor)`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L516) **call_expression** `m_strRef.Format("<string>", m_nNewRed, m_nNewGreen, m_nNewBlue)`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L519) **call_expression** `DrawNewColorBox(&dc)`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L522) **call_expression** `UpdateData(FALSE)`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L524) **binary_expression** `nDragMode == 2`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L524) **binary_expression** `nDragMode == 2 && !m_bMouseMove`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L524) **if_statement** `if(nDragMode == 2 && !m_bMouseMove)`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L524) **unary_expression** `!m_bMouseMove`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L527) **call_expression** `SendMessage(WM_SETCURSOR)`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L531) **assignment_expression** `m_bMouseMove = true`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L533) **call_expression** `CDialog::OnMouseMove(nFlags, point)`


### CSelColorDlg::OnLButtonUp — [L536–598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L536-L598)

`void CSelColorDlg::OnLButtonUp(UINT nFlags, CPoint point)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L539) **binary_expression** `nDragMode == 2`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L539) **if_statement** `if(nDragMode == 2)`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L542) **binary_expression** `point.x <= 242`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L542) **binary_expression** `point.x >= 11`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L542) **binary_expression** `point.x >= 11 && point.x <= 242`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L542) **if_statement** `if(point.x >= 11 && point.x <= 242 && point.y >= 216 && point.y <= 260)`
- [L542–543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L542-L543) **binary_expression** `point.x >= 11 && point.x <= 242 && point.y >= 216`
- [L542–543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L542-L543) **binary_expression** `point.x >= 11 && point.x <= 242 && point.y >= 216 && point.y <= 260`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L543) **binary_expression** `point.y <= 260`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L543) **binary_expression** `point.y >= 216`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L546) **call_expression** `GetCustomBox(&point)`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L546) **init_declarator** `nColorBox = GetCustomBox(&point)`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L549) **binary_expression** `!m_bMouseMove \|\| nColorBox == nDragSrc`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L549) **binary_expression** `nColorBox == nDragSrc`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L549) **if_statement** `if(!m_bMouseMove \|\| nColorBox == nDragSrc)`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L549) **unary_expression** `!m_bMouseMove`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L552) **call_expression** `SelectColor(m_nDragRed, m_nDragGreen, m_nDragBlue)`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L555) **if_statement** `if(m_bMouseMove)`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L558) **init_declarator** `dc(this)`
- [L561–562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L561-L562) **call_expression** `SetColorDlg_Custom.SetColor(nColorBox, RGB(m_nDragRed, m_nDragGreen, m_nDragBlue))`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L562) **call_expression** `RGB(m_nDragRed, m_nDragGreen, m_nDragBlue)`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L564) **call_expression** `DrawCustomColors(&dc)`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L567) **binary_expression** `nColorBox > m_nInsertPos`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L567) **if_statement** `if(nColorBox > m_nInsertPos)`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L570) **assignment_expression** `m_nInsertPos = nColorBox + 1`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L570) **binary_expression** `nColorBox + 1`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L572) **binary_expression** `m_nInsertPos >= SetColorDlg_Custom.GetCount()`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L572) **call_expression** `SetColorDlg_Custom.GetCount()`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L572) **if_statement** `if(m_nInsertPos >= SetColorDlg_Custom.GetCount())`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L573) **assignment_expression** `m_nInsertPos = 0`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L578) **binary_expression** `nDragSrc == -3`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L578) **binary_expression** `nDragSrc == -3 && !m_bMouseMove`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L578) **if_statement** `if((nDragSrc == -3 && !m_bMouseMove) \|\| (point.x >= 359 && point.x <= 403 && point.y >= 30 && point.y <= 49))`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L578) **unary_expression** `!m_bMouseMove`
- [L578–580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L578-L580) **binary_expression** `(nDragSrc == -3 && !m_bMouseMove) \|\| (point.x >= 359 && point.x <= 403 && point.y >= 30 && point.y <= 49)`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L579) **binary_expression** `point.x <= 403`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L579) **binary_expression** `point.x >= 359`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L579) **binary_expression** `point.x >= 359 && point.x <= 403`
- [L579–580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L579-L580) **binary_expression** `point.x >= 359 && point.x <= 403 && point.y >= 30`
- [L579–580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L579-L580) **binary_expression** `point.x >= 359 && point.x <= 403 && point.y >= 30 && point.y <= 49`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L580) **binary_expression** `point.y <= 49`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L580) **binary_expression** `point.y >= 30`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L583) **call_expression** `SelectColor(m_nDragRed, m_nDragGreen, m_nDragBlue)`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L588) **assignment_expression** `m_bMouseMove = false`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L589) **assignment_expression** `nDragMode = -1`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L592) **call_expression** `SendMessage(WM_SETCURSOR)`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L595) **call_expression** `ReleaseCapture()`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L597) **call_expression** `CDialog::OnLButtonUp(nFlags, point)`


### CSelColorDlg::OnRButtonDown — [L600–610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L600-L610)

`void CSelColorDlg::OnRButtonDown(UINT nFlags, CPoint point)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L603) **assignment_expression** `nDragMode = -1`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L604) **assignment_expression** `nDragSrc = -1`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L607) **call_expression** `SendMessage(WM_SETCURSOR)`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L609) **call_expression** `CDialog::OnRButtonDown(nFlags, point)`


### CSelColorDlg::InitCustomColors — [L612–635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L612-L635)

`void CSelColorDlg::InitCustomColors(bool bMonochrome /*=false*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L615) **binary_expression** `SetColorDlg_Custom.GetCount() / 2`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L615) **call_expression** `SetColorDlg_Custom.GetCount()`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L615) **init_declarator** `nHalfWay = SetColorDlg_Custom.GetCount() / 2`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L617) **binary_expression** `nColor < nHalfWay`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L617) **for_statement** `for(int nColor = 0; nColor < nHalfWay; nColor++)`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L617) **init_declarator** `nColor = 0`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L617) **update_expression** `nColor++`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L619) **assignment_expression** `nCurColor = nColor`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L620) **assignment_expression** `nNewLeft = (nCurColor * 13) + ((nCurColor + 1) * 11)`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L620) **binary_expression** `(nCurColor * 13) + ((nCurColor + 1) * 11)`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L620) **binary_expression** `(nCurColor + 1) * 11`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L620) **binary_expression** `nCurColor * 13`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L620) **binary_expression** `nCurColor + 1`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L621) **assignment_expression** `nNewTop = 216`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L622) **binary_expression** `nCycle < 2`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L622) **for_statement** `for(int nCycle = 0; nCycle < 2; nCycle++)`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L622) **init_declarator** `nCycle = 0`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L622) **update_expression** `nCycle++`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L624) **call_expression** `SetColorDlg_Custom.SetPos(nCurColor, nNewLeft, nNewTop)`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L625) **if_statement** `if(bMonochrome)`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L627) **binary_expression** `255 - (nCurColor * 13)`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L627) **binary_expression** `nCurColor * 13`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L627) **init_declarator** `nColorVal = 255 - (nCurColor * 13)`
- [L628–629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L628-L629) **call_expression** `SetColorDlg_Custom.SetColor(nCurColor, RGB(nColorVal, nColorVal, nColorVal))`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L629) **call_expression** `RGB(nColorVal, nColorVal, nColorVal)`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L631) **assignment_expression** `nNewTop = 243`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L632) **assignment_expression** `nCurColor += nHalfWay`


### CSelColorDlg::InitColorSpectrum — [L637–699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L637-L699)

`void CSelColorDlg::InitColorSpectrum()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L651) **binary_expression** `(190*3+2)*190`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L651) **binary_expression** `190*3`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L651) **binary_expression** `190*3+2`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L652) **init_declarator** `*temp=bits`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L655) **binary_expression** `y < 190`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L655) **for_statement** `for(int y = 0; y < 190; y++)`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L655) **init_declarator** `y = 0`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L655) **update_expression** `y++`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L657) **binary_expression** `x < 190`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L657) **for_statement** `for(int x = 0; x < 190; x++)`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L657) **init_declarator** `x = 0`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L657) **update_expression** `x++`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L662) **assignment_expression** `rgb = HLStoRGB(239 * x / 189, 120, 240 * y / 189)`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L662) **binary_expression** `239 * x`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L662) **binary_expression** `239 * x / 189`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L662) **binary_expression** `240 * y`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L662) **binary_expression** `240 * y / 189`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L662) **call_expression** `HLStoRGB(239 * x / 189, 120, 240 * y / 189)`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L663) **assignment_expression** `r = GetRValue(rgb)`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L663) **call_expression** `GetRValue(rgb)`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L664) **assignment_expression** `g = GetGValue(rgb)`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L664) **call_expression** `GetGValue(rgb)`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L665) **assignment_expression** `b = GetBValue(rgb)`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L665) **call_expression** `GetBValue(rgb)`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L667) **assignment_expression** `*temp++ = b`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L667) **update_expression** `temp++`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L668) **assignment_expression** `*temp++ = g`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L668) **update_expression** `temp++`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L669) **assignment_expression** `*temp++ = r`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L669) **update_expression** `temp++`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L672) **assignment_expression** `temp+=2`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L676) **call_expression** `m_bmpSpectrum.DeleteObject()`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L679) **init_declarator** `pDC(NULL)`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L681) **call_expression** `memDC.CreateCompatibleDC(&pDC)`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L684) **init_declarator** `&bih = bi.bmiHeader`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L685) **assignment_expression** `bih.biBitCount = 24`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L686) **assignment_expression** `bih.biClrImportant = 0`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L687) **assignment_expression** `bih.biClrUsed = 0`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L688) **assignment_expression** `bih.biCompression = 0`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L689) **assignment_expression** `bih.biHeight = 190`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L690) **assignment_expression** `bih.biPlanes = 1`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L691) **assignment_expression** `bih.biSize = 40`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L692) **assignment_expression** `bih.biSizeImage = (190 * 3 + 2) * 190`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L692) **binary_expression** `(190 * 3 + 2) * 190`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L692) **binary_expression** `190 * 3`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L692) **binary_expression** `190 * 3 + 2`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L693) **assignment_expression** `bih.biWidth = 190`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L694) **assignment_expression** `bih.biXPelsPerMeter = 0`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L695) **assignment_expression** `bih.biYPelsPerMeter = 0`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L697) **call_expression** `CreateDIBitmap(pDC, &bih, CBM_INIT, bits, &bi, DIB_RGB_COLORS)`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L697) **init_declarator** `bmp = CreateDIBitmap(pDC, &bih, CBM_INIT, bits, &bi, DIB_RGB_COLORS)`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L698) **call_expression** `m_bmpSpectrum.Attach(bmp)`


### CSelColorDlg::DrawGradBar — [L701–727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L701-L727)

`void CSelColorDlg::DrawGradBar(CDC* pDC)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L705) **call_expression** `GetClientRect(&rectClient)`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L706) **binary_expression** `i < 31`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L706) **for_statement** `for(int i = 0; i < 31; i++)`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L706) **init_declarator** `i = 0`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L706) **update_expression** `i++`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L709) **call_expression** `m_tempPen.DeleteObject()`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L710) **binary_expression** `(91 / 32) * i`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L710) **binary_expression** `255 - ((91 / 32) * i)`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L710) **binary_expression** `91 / 32`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L710) **call_expression** `RGB(255 - ((91 / 32) * i), 255 - ((91 / 32) * i), 255 - ((91 / 32) * i))`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L710) **call_expression** `m_tempPen.CreatePen(PS_SOLID, 1, RGB(255 - ((91 / 32) * i), 255 - ((91 / 32) * i), 255 - ((91 / 32) * i)))`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L711) **call_expression** `pDC->SelectObject(&m_tempPen)`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L712) **binary_expression** `rectClient.bottom - i`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L712) **call_expression** `pDC->MoveTo(0, rectClient.bottom - i)`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L713) **binary_expression** `rectClient.bottom - i`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L713) **call_expression** `pDC->LineTo(rectClient.right, rectClient.bottom - i)`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L715) **call_expression** `m_tempPen.DeleteObject()`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L716) **call_expression** `GetSysColor(COLOR_BTNSHADOW)`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L716) **call_expression** `m_tempPen.CreatePen(PS_SOLID, 1, GetSysColor(COLOR_BTNSHADOW))`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L717) **call_expression** `pDC->SelectObject(&m_tempPen)`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L718) **binary_expression** `rectClient.bottom - 34`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L718) **call_expression** `pDC->MoveTo(3, rectClient.bottom - 34)`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L719) **binary_expression** `rectClient.bottom - 34`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L719) **binary_expression** `rectClient.right - 3`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L719) **call_expression** `pDC->LineTo(rectClient.right - 3, rectClient.bottom - 34)`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L720) **call_expression** `m_tempPen.DeleteObject()`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L721) **call_expression** `GetSysColor(COLOR_BTNHIGHLIGHT)`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L721) **call_expression** `m_tempPen.CreatePen(PS_SOLID, 1, GetSysColor(COLOR_BTNHIGHLIGHT))`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L722) **call_expression** `pDC->SelectObject(&m_tempPen)`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L723) **binary_expression** `rectClient.bottom - 33`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L723) **call_expression** `pDC->MoveTo(3, rectClient.bottom - 33)`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L724) **binary_expression** `rectClient.bottom - 33`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L724) **binary_expression** `rectClient.right - 3`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L724) **call_expression** `pDC->LineTo(rectClient.right - 3, rectClient.bottom - 33)`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L726) **call_expression** `m_tempPen.DeleteObject()`


### CSelColorDlg::DrawFrameBorder — [L729–743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L729-L743)

`void CSelColorDlg::DrawFrameBorder(CDC* pDC, LPRECT rect)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L732) **call_expression** `RGB(255, 255, 255)`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L732) **init_declarator** `rgbBtnHigh = RGB(255, 255, 255)`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L733) **call_expression** `RGB(160, 160, 160)`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L733) **init_declarator** `rgbBtnShdw = RGB(160, 160, 160)`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L734) **call_expression** `RGB(120, 120, 120)`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L734) **init_declarator** `rgbDark = RGB(120, 120, 120)`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L737) **call_expression** `pDC->Draw3dRect(rect, rgbDark, rgbDark)`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L738) **update_expression** `rect->left--`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L739) **update_expression** `rect->right++`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L740) **update_expression** `rect->top--`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L741) **update_expression** `rect->bottom++`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L742) **call_expression** `pDC->Draw3dRect(rect, rgbBtnShdw, rgbBtnHigh)`


### CSelColorDlg::GenColorBar — [L745–791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L745-L791)

`void CSelColorDlg::GenColorBar()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L747) **binary_expression** `(1*3+2)*190`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L747) **binary_expression** `1*3`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L747) **binary_expression** `1*3+2`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L748) **init_declarator** `*temp=bits`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L752) **binary_expression** `(m_ptPos.x / 190.0f) * 239.0f`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L752) **binary_expression** `m_ptPos.x / 190.0f`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L752) **call_expression** `(BYTE)((m_ptPos.x / 190.0f) * 239.0f)`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L752) **init_declarator** `hue = (BYTE)((m_ptPos.x / 190.0f) * 239.0f)`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L753) **binary_expression** `(m_ptPos.y / 190.0f) * 240.0f`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L753) **binary_expression** `240.0f - ((m_ptPos.y / 190.0f) * 240.0f)`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L753) **binary_expression** `m_ptPos.y / 190.0f`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L753) **call_expression** `(BYTE)(240.0f - ((m_ptPos.y / 190.0f) * 240.0f))`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L753) **init_declarator** `sat = (BYTE)(240.0f - ((m_ptPos.y / 190.0f) * 240.0f))`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L754) **binary_expression** `l < 190`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L754) **for_statement** `for(int l = 0; l < 190; l++)`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L754) **init_declarator** `l = 0`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L754) **update_expression** `l++`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L756) **assignment_expression** `lum = (l / 190.0f) * 240.0f`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L756) **binary_expression** `(l / 190.0f) * 240.0f`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L756) **binary_expression** `l / 190.0f`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L757) **call_expression** `HLStoRGB(hue, (WORD)lum, sat)`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L757) **cast_expression** `(WORD)lum`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L757) **init_declarator** `rgb = HLStoRGB(hue, (WORD)lum, sat)`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L758) **assignment_expression** `*temp = GetBValue(rgb)`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L758) **call_expression** `GetBValue(rgb)`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L759) **update_expression** `temp++`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L760) **assignment_expression** `*temp = GetGValue(rgb)`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L760) **call_expression** `GetGValue(rgb)`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L761) **update_expression** `temp++`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L762) **assignment_expression** `*temp = GetRValue(rgb)`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L762) **call_expression** `GetRValue(rgb)`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L763) **update_expression** `temp++`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L765) **assignment_expression** `temp+=1`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L769) **call_expression** `m_bmpBar.DeleteObject()`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L771) **init_declarator** `pDC(NULL)`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L773) **call_expression** `memDC.CreateCompatibleDC(&pDC)`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L776) **init_declarator** `&bih = bi.bmiHeader`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L777) **assignment_expression** `bih.biBitCount = 24`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L778) **assignment_expression** `bih.biClrImportant = 0`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L779) **assignment_expression** `bih.biClrUsed = 0`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L780) **assignment_expression** `bih.biCompression = 0`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L781) **assignment_expression** `bih.biHeight = 190`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L782) **assignment_expression** `bih.biPlanes = 1`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L783) **assignment_expression** `bih.biSize = 40`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L784) **assignment_expression** `bih.biSizeImage = (1 * 3 + 2) * 190`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L784) **binary_expression** `(1 * 3 + 2) * 190`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L784) **binary_expression** `1 * 3`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L784) **binary_expression** `1 * 3 + 2`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L785) **assignment_expression** `bih.biWidth = 1`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L786) **assignment_expression** `bih.biXPelsPerMeter = 0`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L787) **assignment_expression** `bih.biYPelsPerMeter = 0`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L789) **call_expression** `CreateDIBitmap(pDC, &bih, CBM_INIT, bits, &bi, DIB_RGB_COLORS)`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L789) **init_declarator** `bmp = CreateDIBitmap(pDC, &bih, CBM_INIT, bits, &bi, DIB_RGB_COLORS)`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L790) **call_expression** `m_bmpBar.Attach(bmp)`


### CSelColorDlg::DrawColorSpectrum — [L793–805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L793-L805)

`void CSelColorDlg::DrawColorSpectrum(CDC* pDC)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L797) **call_expression** `memDC.CreateCompatibleDC(pDC)`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L798) **call_expression** `memDC.SelectObject(&m_bmpSpectrum)`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L799) **call_expression** `pDC->BitBlt(14, 13, 250, 250, &memDC, 0, 0, SRCCOPY)`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L801) **init_declarator** `rectBorder = { 13, 12, 205, 204 }`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L802) **call_expression** `DrawFrameBorder(pDC, &rectBorder)`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L804) **call_expression** `memDC.DeleteDC()`


### CSelColorDlg::DrawColorBar — [L807–819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L807-L819)

`void CSelColorDlg::DrawColorBar(CDC* pDC)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L811) **call_expression** `memDC.CreateCompatibleDC(pDC)`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L812) **call_expression** `memDC.SelectObject(&m_bmpBar)`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L813) **call_expression** `pDC->StretchBlt(218, 13, 20, 190, &memDC, 0, 0, 1, 190, SRCCOPY)`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L815) **init_declarator** `rectBorder = { 217, 12, 239, 204 }`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L816) **call_expression** `DrawFrameBorder(pDC, &rectBorder)`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L818) **call_expression** `memDC.DeleteDC()`


### CSelColorDlg::DrawCurColorBox — [L821–832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L821-L832)

`void CSelColorDlg::DrawCurColorBox(CDC* pDC)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L824) **call_expression** `RGB(m_nRed, m_nGreen, m_nBlue)`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L824) **call_expression** `m_tempBrush.CreateSolidBrush(RGB(m_nRed, m_nGreen, m_nBlue))`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L825) **init_declarator** `rectBox = { 272, 30, 316, 49 }`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L826) **call_expression** `pDC->FillRect(&rectBox, &m_tempBrush)`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L828) **init_declarator** `rectBorder = { 271, 29, 317, 50 }`
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L829) **call_expression** `DrawFrameBorder(pDC, &rectBorder)`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L831) **call_expression** `m_tempBrush.DeleteObject()`


### CSelColorDlg::DrawNewColorBox — [L834–845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L834-L845)

`void CSelColorDlg::DrawNewColorBox(CDC* pDC)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L837) **call_expression** `RGB(m_nNewRed, m_nNewGreen, m_nNewBlue)`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L837) **call_expression** `m_tempBrush.CreateSolidBrush(RGB(m_nNewRed, m_nNewGreen, m_nNewBlue))`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L838) **init_declarator** `rectBox = { 359, 30, 403, 49 }`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L839) **call_expression** `pDC->FillRect(&rectBox, &m_tempBrush)`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L841) **init_declarator** `rectBorder = { 358, 29, 404, 50 }`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L842) **call_expression** `DrawFrameBorder(pDC, &rectBorder)`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L844) **call_expression** `m_tempBrush.DeleteObject()`


### CSelColorDlg::DrawCustomColors — [L847–876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L847-L876)

`void CSelColorDlg::DrawCustomColors(CDC* pDC)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L850) **init_declarator** `nXPos = 11`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L851) **init_declarator** `nYPos = 216`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L852) **call_expression** `SetColorDlg_Custom.GetCount()`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L852) **init_declarator** `nTotalColors = SetColorDlg_Custom.GetCount()`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L853) **binary_expression** `nTotalColors / 2`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L853) **init_declarator** `nHalfWay = nTotalColors / 2`
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L854) **binary_expression** `nColor < nTotalColors`
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L854) **for_statement** `for(int nColor = 0; nColor < nTotalColors; nColor++)`
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L854) **init_declarator** `nColor = 0`
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L854) **update_expression** `nColor++`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L857) **binary_expression** `nColor >= nHalfWay`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L857) **if_statement** `if(nColor >= nHalfWay)`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L859) **assignment_expression** `nHalfWay = nTotalColors`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L860) **assignment_expression** `nXPos = 11`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L861) **assignment_expression** `nYPos += 25`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L863) **call_expression** `m_tempBrush.DeleteObject()`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L864) **call_expression** `SetColorDlg_Custom.GetColor(nColor)`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L864) **call_expression** `m_tempBrush.CreateSolidBrush(SetColorDlg_Custom.GetColor(nColor))`
- [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L866) **binary_expression** `nXPos + 14`
- [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L866) **binary_expression** `nYPos + 13`
- [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L866) **init_declarator** `rectSquare = { nXPos, nYPos, nXPos + 14, nYPos + 13 }`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L867) **call_expression** `pDC->FillRect(&rectSquare, &m_tempBrush)`
- [L869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L869) **binary_expression** `nXPos + 15`
- [L869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L869) **binary_expression** `nXPos - 1`
- [L869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L869) **binary_expression** `nYPos + 14`
- [L869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L869) **binary_expression** `nYPos - 1`
- [L869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L869) **init_declarator** `rectBorder = { nXPos - 1, nYPos - 1, nXPos + 15, nYPos + 14 }`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L870) **call_expression** `DrawFrameBorder(pDC, &rectBorder)`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L872) **assignment_expression** `nXPos += 24`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L875) **call_expression** `m_tempBrush.DeleteObject()`


### CSelColorDlg::DrawCross — [L878–910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L878-L910)

`void CSelColorDlg::DrawCross(CDC* pDC, LPPOINT ptPos)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.cpp#L881) **call_expression** `RGB(0, 0, 0)`
