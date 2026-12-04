# RanSource/Lib_Helper/DIB.cpp — part 1

[Back to file index](DIB.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L2) `math.h` — external/unresolved
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L3) `DIB.h` — relative-exact: [RanSource/Lib_Helper/DIB.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.h)


## Types, fields, declarations, enumerators and macros
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L6-L7) **preproc_def** `#define new DEBUG_NEW`
- [L9–10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L9-L10) **preproc_def** `#define BIG_DISTANCE 10000000L`
- [L11–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L11-L15) **preproc_function_def** `#define DIST(r1,g1,b1,r2,g2,b2) \ (long) (3L*(long)((r1)-(r2))*(long)((r1)-(r2)) + \ 4L*(long)((g1)-(g2))*(long)((g1)-(g2)) + \ 2L*(long)((b1)-(b2))*(long)((b1)-(b2)))`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L17) **declaration** `static unsigned char masktable[] = { 0x80,0x40,0x20,0x10,0x08,0x04,0x02,0x01 };`


## Conditional compilation and directives
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L5) `#ifdef _DEBUG`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L6) `#define new DEBUG_NEW`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L7) `#endif`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L9) `#define BIG_DISTANCE 10000000L`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L11) `#define DIST(r1,g1,b1,r2,g2,b2) \`


## Function list
- [L21–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L21-L31) `CDIB::CDIB(HANDLE hDib,int nBits)` → [`CDIB`](../../symbols/5a.md#sym-5a3454f69474a208f621025da40d3785e62cb5dd)
- [L33–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L33-L36) `CDIB::~CDIB()` → [`~CDIB`](../../symbols/c2.md#sym-c20661173a306cb5e71fd8465731d251ad05f7ce)
- [L38–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L38-L44) `void CDIB::DestroyDIB()` → [`DestroyDIB`](../../symbols/8b.md#sym-8b45b38b20ed22c35e9f59903979854a1deb6a26)
- [L47–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L47-L62) `BOOL CDIB::Create(int width,int height,int bits)` → [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064)
- [L64–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L64-L94) `BOOL CDIB::Create(BITMAPINFOHEADER& bmInfo)` → [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064)
- [L96–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L96-L118) `void CDIB::SetPalette(unsigned char *palette)` → [`SetPalette`](../../symbols/ec.md#sym-ec9938e5e9cb64d429a2b5a21ba30f792af8051e)
- [L120–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L120-L126) `void CDIB::SetPalette(RGBQUAD *pRGB)` → [`SetPalette`](../../symbols/ec.md#sym-ec9938e5e9cb64d429a2b5a21ba30f792af8051e)
- [L129–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L129-L132) `int CDIB::GetPaletteSize()` → [`GetPaletteSize`](../../symbols/7e.md#sym-7e8a0492e35ff852023a0c31b57fb36ead132234)
- [L135–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L135-L148) `int CDIB::GetPaletteSize(BITMAPINFOHEADER& bmInfo)` → [`GetPaletteSize`](../../symbols/7e.md#sym-7e8a0492e35ff852023a0c31b57fb36ead132234)
- [L151–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L151-L163) `void CDIB::SetPixel(int x,int y,COLORREF color)` → [`SetPixel`](../../symbols/44.md#sym-44f48b916b13246272ecf50534460cf65fb54dd0)
- [L165–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L165-L177) `void CDIB::SetPixel8(int x,int y,unsigned char color)` → [`SetPixel8`](../../symbols/5d.md#sym-5d6d48d819e9dbd4d86cb6aa4d2cf97360920414)
- [L180–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L180-L192) `COLORREF CDIB::GetPixel(int x,int y)` → [`GetPixel`](../../symbols/45.md#sym-4579e8505d9e7e0b12625cc16bb94fefb6214b21)
- [L194–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L194-L209) `CBitmap *CDIB::GetTempBitmap(CDC& dc)` → [`GetTempBitmap`](../../symbols/a3.md#sym-a3bdc332db54b1906a5816e0fb53191f6a3ff3d3)
- [L211–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L211-L241) `CBitmap *CDIB::GetBitmap(CDC& dc)` → [`GetBitmap`](../../symbols/53.md#sym-534febeac0fcc9ff7edfc6eb7737abee3d7e18a6)
- [L243–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L243-L252) `void CDIB::CopyLine(int source,int dest)` → [`CopyLine`](../../symbols/93.md#sym-93d9ee3ec7740592a8b51b9ae717e2389c89158a)
- [L254–281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L254-L281) `void CDIB::InitDIB(COLORREF color)` → [`InitDIB`](../../symbols/d1.md#sym-d19f0f79d26bc139214e8ae335fa4afc59ccdd0a)
- [L284–287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L284-L287) `void CDIB::BitBlt(HDC hDest,int nXDest,int nYDest,int nWidth,int nHeight,int xSrc,int ySrc)` → [`BitBlt`](../../symbols/ef.md#sym-ef04d99519f916726cba31d88e4525ee1ceb8a90)
- [L289–293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L289-L293) `void CDIB::StretchBlt(HDC hDest,int nXDest,int nYDest,int nDWidth,int nDHeight,int xSrc,int ySrc,int nSWidth,int nSHeight)` → [`StretchBlt`](../../symbols/27.md#sym-2732dbdff721f9eb0aff6515aae83e1764ecfc80)
- [L295–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L295-L303) `void CDIB::ExpandBlt(int nXDest,int nYDest,int xRatio,int yRatio,CDIB& dibSrc,int xSrc,int ySrc,int nSWidth,int nSHeight)` → [`ExpandBlt`](../../symbols/a3.md#sym-a31c6ba5a59edcfc6e7ca870eda8ac55a10114fb)
- [L305–349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L305-L349) `void CDIB::Expand(int nXDest,int nYDest,int xRatio,int yRatio,CDIB& dibSrc,int xSrc,int ySrc,int nSWidth,int nSHeight)` → [`Expand`](../../symbols/98.md#sym-9869e506c38f643f1fe985347c015deace6baa22)
- [L351–428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L351-L428) `void CDIB::StretchBlt(int nXDest,int nYDest,int nDWidth,int nDHeight,CDIB& dibSrc,int xSrc,int ySrc,int nSWidth,int nSHeight)` → [`StretchBlt`](../../symbols/27.md#sym-2732dbdff721f9eb0aff6515aae83e1764ecfc80)
- [L430–502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L430-L502) `void CDIB::BitBlt(int nXDest,int nYDest,int nWidth,int nHeight,CDIB& dibSrc,int nSrcX,int nSrcY,BYTE *colors)` → [`BitBlt`](../../symbols/ef.md#sym-ef04d99519f916726cba31d88e4525ee1ceb8a90)
- [L504–510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L504-L510) `unsigned char *CDIB::GetLinePtr(int line)` → [`GetLinePtr`](../../symbols/fb.md#sym-fb439b26ac0b224575a72cfe8a7609165154e5db)
- [L512–521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L512-L521) `BOOL CDIB::CopyDIB(CDIB& dib)` → [`CopyDIB`](../../symbols/ca.md#sym-ca1f0597f53ecd98c1eb1aad0bde4b038cc27757)
- [L523–535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L523-L535) `void CDIB::ReplaceColor(unsigned char oldColor,unsigned char newColor)` → [`ReplaceColor`](../../symbols/a0.md#sym-a07aa08cdcb892aaa04eda027156a0c1a36642c0)
- [L538–542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L538-L542) `CDIB& CDIB::operator=(CDIB& dib)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L544–558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L544-L558) `HANDLE CDIB::GetDIBits(int nStartX,int nStartY,int nCx,int nCy)` → [`GetDIBits`](../../symbols/d5.md#sym-d5b99b164cbfb44b9c7799fdffe7ef2654372848)
- [L560–563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L560-L563) `DWORD CDIB::GetDIBSize()` → [`GetDIBSize`](../../symbols/ba.md#sym-ba7480b2b526359928dc997ae9d17156b7e64ec9)
- [L565–584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L565-L584) `HANDLE CDIB::DIBHandle()` → [`DIBHandle`](../../symbols/72.md#sym-724cc6f460cb8b6d3fe421f8fa6fe0950cc60450)
- [L586–621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L586-L621) `BOOL CDIB::CreateFromHandle(HANDLE hMem,int bits)` → [`CreateFromHandle`](../../symbols/7c.md#sym-7cc1488e93289f43691a3af9b2758254849f42c2)
- [L623–629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L623-L629) `void CDIB::UseGamma(float fg,BOOL bUse)` → [`UseGamma`](../../symbols/98.md#sym-98b38f8dcb26646bd67c6833aa6f3d5932c33c7b)
- [L632–639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L632-L639) `void CDIB::CreateGammaCurve()` → [`CreateGammaCurve`](../../symbols/f0.md#sym-f09166d716664513c7c632b860672be722675510)
- [L643–650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L643-L650) `void CDIB::GetPixel(UINT x,UINT y,int& pixel)` → [`GetPixel`](../../symbols/45.md#sym-4579e8505d9e7e0b12625cc16bb94fefb6214b21)
- [L652–676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L652-L676) `BOOL CDIB::Make8Bit(CDIB& dib)` → [`Make8Bit`](../../symbols/97.md#sym-979dd8da86b587935ffc01a236ce0867c6502b6d)
- [L700–722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L700-L722) `BOOL CDIB::SwitchFromOne(CDIB& dib)` → [`SwitchFromOne`](../../symbols/4f.md#sym-4f947f24035259e3c3fbe7802a055218b8fe513f)
- [L724–752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L724-L752) `BOOL CDIB::SwitchFromFour(CDIB& dib)` → [`SwitchFromFour`](../../symbols/55.md#sym-55f9c9d7b63864000e4a23c92684ece0b670560b)
- [L754–776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L754-L776) `BOOL CDIB::SwitchPalette(CDIB& dib)` → [`SwitchPalette`](../../symbols/0b.md#sym-0be191a18eae4f2ad3693cdb0aeba7abd265256c)
- [L779–814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L779-L814) `int CDIB::ClosestColor(RGBQUAD *pRgb)` → [`ClosestColor`](../../symbols/65.md#sym-65942b7df5bda6ab7994e5c232f88b7b3d43dd07)
- [L816–823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L816-L823) `unsigned int CDIB::Distance(RGBQUAD& rgb1,RGBQUAD& rgb2)` → [`Distance`](../../symbols/42.md#sym-423208095dd7fc394399b8c356f8f00cd260869b)
- [L825–835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L825-L835) `BOOL CDIB::OpenDIB(CString& csFileName)` → [`OpenDIB`](../../symbols/20.md#sym-2014adccbca3a6c019dcae8a83173a6e1d7a6038)
- [L839–855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L839-L855) `BOOL CDIB::SaveDIB(CString& csFileName,BitmapType type)` → [`SaveDIB`](../../symbols/61.md#sym-6163e8fab3834395fa30b800ef61c4f0dd0a6661)
- [L857–874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L857-L874) `BOOL CDIB::SaveBMP(CString& csFileName)` → [`SaveBMP`](../../symbols/d7.md#sym-d73b4c7bce7aa495663231d1b410a2829b279344)
- [L876–903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L876-L903) `BOOL CDIB::OpenBMP(CString& csFileName)` → [`OpenBMP`](../../symbols/c6.md#sym-c688264bd4bd70f44b1a7a3c8ffe4e45da43e4ed)
- [L906–927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L906-L927) `int CDIB::CountColors()` → [`CountColors`](../../symbols/e6.md#sym-e6eb2fdc8a9b74383c84252128f799dd679a78be)
- [L929–950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L929-L950) `int CDIB::EnumColors(BYTE *array)` → [`EnumColors`](../../symbols/1e.md#sym-1eade8b1b5c1029d4864733b2f2909d9288dad7f)
- [L952–957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L952-L957) `COLORREF CDIB::PaletteColor(int nIndex)` → [`PaletteColor`](../../symbols/2e.md#sym-2e12dadd4eddba1b8395fe603400c54d0019023b)
- [L959–989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L959-L989) `BOOL CDIB::SwitchFrom24(CDIB& dib)` → [`SwitchFrom24`](../../symbols/ee.md#sym-ee46c773dbc91cceb79306eb6cfedc4963f79a5e)


### CDIB::CDIB — [L21–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L21-L31)

`CDIB::CDIB(HANDLE hDib,int nBits)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L23) **assignment_expression** `m_pVoid = NULL`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L24) **assignment_expression** `m_pLinePtr = NULL`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L25) **assignment_expression** `m_bUseGamma=FALSE`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L26) **assignment_expression** `height=0`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L26) **assignment_expression** `width=height=0`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L27) **if_statement** `if(hDib)`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L29) **call_expression** `CreateFromHandle(hDib,nBits)`


### CDIB::~CDIB — [L33–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L33-L36)

`CDIB::~CDIB()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L35) **call_expression** `DestroyDIB()`


### CDIB::DestroyDIB — [L38–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L38-L44)

`void CDIB::DestroyDIB()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L40) **call_expression** `free(m_pVoid)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L40) **if_statement** `if(m_pVoid)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L41) **assignment_expression** `m_pVoid = NULL`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L42) **call_expression** `free(m_pLinePtr)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L42) **if_statement** `if(m_pLinePtr)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L43) **assignment_expression** `m_pLinePtr = NULL`


### CDIB::Create — [L47–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L47-L62)

`BOOL CDIB::Create(int width,int height,int bits)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L50) **call_expression** `DestroyDIB()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L54) **call_expression** `memset(&bmInfo,0,sizeof(BITMAPINFOHEADER))`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L54) **sizeof_expression** `sizeof(BITMAPINFOHEADER)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L55) **assignment_expression** `bmInfo.biSize = sizeof(BITMAPINFOHEADER)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L55) **sizeof_expression** `sizeof(BITMAPINFOHEADER)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L56) **assignment_expression** `bmInfo.biWidth = width`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L57) **assignment_expression** `bmInfo.biHeight = height`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L58) **assignment_expression** `bmInfo.biPlanes = 1`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L59) **assignment_expression** `bmInfo.biBitCount = bits`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L60) **assignment_expression** `bmInfo.biCompression = BI_RGB`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L61) **call_expression** `Create(bmInfo)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L61) **return_statement** `return Create(bmInfo);`


### CDIB::Create — [L64–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L64-L94)

`BOOL CDIB::Create(BITMAPINFOHEADER& bmInfo)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L66) **assignment_expression** `bytes = (bmInfo.biBitCount*bmInfo.biWidth)>>3`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L66) **binary_expression** `(bmInfo.biBitCount*bmInfo.biWidth)>>3`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L66) **binary_expression** `bmInfo.biBitCount*bmInfo.biWidth`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L67) **assignment_expression** `height = bmInfo.biHeight`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L68) **assignment_expression** `width = bmInfo.biWidth`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L70) **binary_expression** `bytes%4`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L70) **update_expression** `bytes++`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L70) **while_statement** `while(bytes%4)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L73) **assignment_expression** `size = sizeof(BITMAPINFOHEADER) + sizeof(RGBQUAD)*GetPaletteSize(bmInfo) + bytes*height`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L73) **binary_expression** `bytes*height`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L73) **binary_expression** `sizeof(BITMAPINFOHEADER) + sizeof(RGBQUAD)*GetPaletteSize(bmInfo)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L73) **binary_expression** `sizeof(BITMAPINFOHEADER) + sizeof(RGBQUAD)*GetPaletteSize(bmInfo) + bytes*height`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L73) **binary_expression** `sizeof(RGBQUAD)*GetPaletteSize(bmInfo)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L73) **call_expression** `GetPaletteSize(bmInfo)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L73) **sizeof_expression** `sizeof(BITMAPINFOHEADER)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L73) **sizeof_expression** `sizeof(RGBQUAD)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L74) **assignment_expression** `m_pVoid = (void *)malloc(size)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L74) **call_expression** `malloc(size)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L74) **cast_expression** `(void *)malloc(size)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L75) **if_statement** `if(!m_pVoid)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L75) **return_statement** `return FALSE;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L75) **unary_expression** `!m_pVoid`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L77) **assignment_expression** `m_pInfo = (PBITMAPINFO )m_pVoid`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L77) **cast_expression** `(PBITMAPINFO )m_pVoid`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L78) **call_expression** `memcpy((void *)&m_pInfo->bmiHeader,(void *)&bmInfo,sizeof(BITMAPINFOHEADER))`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L78) **cast_expression** `(void *)&bmInfo`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L78) **cast_expression** `(void *)&m_pInfo->bmiHeader`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L78) **sizeof_expression** `sizeof(BITMAPINFOHEADER)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L79) **assignment_expression** `m_pRGB = (RGBQUAD *)((unsigned char *)m_pVoid + sizeof(BITMAPINFOHEADER))`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L79) **binary_expression** `(unsigned char *)m_pVoid + sizeof(BITMAPINFOHEADER)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L79) **cast_expression** `(RGBQUAD *)((unsigned char *)m_pVoid + sizeof(BITMAPINFOHEADER))`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L79) **cast_expression** `(unsigned char *)m_pVoid`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L79) **sizeof_expression** `sizeof(BITMAPINFOHEADER)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L80) **assignment_expression** `m_pBits = (unsigned char *)(m_pVoid) + sizeof(BITMAPINFOHEADER) + sizeof(RGBQUAD)*GetPaletteSize()`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L80) **binary_expression** `(unsigned char *)(m_pVoid) + sizeof(BITMAPINFOHEADER)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L80) **binary_expression** `(unsigned char *)(m_pVoid) + sizeof(BITMAPINFOHEADER) + sizeof(RGBQUAD)*GetPaletteSize()`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L80) **binary_expression** `sizeof(RGBQUAD)*GetPaletteSize()`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L80) **call_expression** `GetPaletteSize()`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L80) **cast_expression** `(unsigned char *)(m_pVoid)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L80) **sizeof_expression** `sizeof(BITMAPINFOHEADER)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L80) **sizeof_expression** `sizeof(RGBQUAD)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L84) **assignment_expression** `m_pLinePtr = (BYTE **)malloc(sizeof(BYTE *)*height)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L84) **binary_expression** `sizeof(BYTE *)*height`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L84) **call_expression** `malloc(sizeof(BYTE *)*height)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L84) **cast_expression** `(BYTE **)malloc(sizeof(BYTE *)*height)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L84) **sizeof_expression** `sizeof(BYTE *)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L85) **if_statement** `if(!m_pLinePtr)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L85) **return_statement** `return FALSE;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L85) **unary_expression** `!m_pLinePtr`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L86) **assignment_expression** `i=0`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L86) **assignment_expression** `ptr=m_pLinePtr`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L86) **binary_expression** `i < height`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L86) **for_statement** `for(i=0,ptr=m_pLinePtr; i < height; i++,ptr++)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L86) **update_expression** `i++`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L86) **update_expression** `ptr++`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L90) **assignment_expression** `*ptr = m_pBits + (height-i-1)*bytes`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L90) **binary_expression** `(height-i-1)*bytes`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L90) **binary_expression** `height-i`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L90) **binary_expression** `height-i-1`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L90) **binary_expression** `m_pBits + (height-i-1)*bytes`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L92) **assignment_expression** `m_nFlags = 0`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L93) **return_statement** `return TRUE;`


### CDIB::SetPalette — [L96–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L96-L118)

`void CDIB::SetPalette(unsigned char *palette)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L100) **if_statement** `if(!palette)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L100) **return_statement** `return;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L100) **unary_expression** `!palette`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L101) **assignment_expression** `size = GetPaletteSize()`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L101) **call_expression** `GetPaletteSize()`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L102) **assignment_expression** `i=0`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L102) **assignment_expression** `palette+=3`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L102) **assignment_expression** `rgb = m_pRGB`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L102) **binary_expression** `i < size`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L102) **for_statement** `for(i=0,rgb = m_pRGB; i < size; i++,rgb++,palette+=3)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L102) **update_expression** `i++`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L102) **update_expression** `rgb++`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L104) **if_statement** `if(m_bUseGamma)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L106) **assignment_expression** `rgb->rgbRed = Gamma[palette[0]]`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L107) **assignment_expression** `rgb->rgbGreen = Gamma[palette[1]]`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L108) **assignment_expression** `rgb->rgbBlue = Gamma[palette[2]]`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L112) **assignment_expression** `rgb->rgbRed = palette[0]`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L113) **assignment_expression** `rgb->rgbGreen = palette[1]`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L114) **assignment_expression** `rgb->rgbBlue = palette[2]`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L116) **assignment_expression** `rgb->rgbReserved = (BYTE)0`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L116) **cast_expression** `(BYTE)0`


### CDIB::SetPalette — [L120–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L120-L126)

`void CDIB::SetPalette(RGBQUAD *pRGB)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L123) **if_statement** `if(!pRGB)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L123) **return_statement** `return;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L123) **unary_expression** `!pRGB`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L124) **assignment_expression** `size = GetPaletteSize()`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L124) **call_expression** `GetPaletteSize()`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L125) **binary_expression** `size*sizeof(RGBQUAD)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L125) **call_expression** `memcpy(m_pRGB,pRGB,size*sizeof(RGBQUAD))`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L125) **sizeof_expression** `sizeof(RGBQUAD)`


### CDIB::GetPaletteSize — [L129–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L129-L132)

`int CDIB::GetPaletteSize()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L131) **call_expression** `GetPaletteSize(m_pInfo->bmiHeader)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L131) **return_statement** `return GetPaletteSize(m_pInfo->bmiHeader);`


### CDIB::GetPaletteSize — [L135–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L135-L148)

`int CDIB::GetPaletteSize(BITMAPINFOHEADER& bmInfo)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L137) **switch_statement** `switch(bmInfo.biBitCount)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L139) **case_statement** `case 1`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L140) **return_statement** `return 2;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L141) **case_statement** `case 4`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L142) **return_statement** `return 16;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L143) **case_statement** `case 8`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L144) **return_statement** `return 256;`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L145) **case_statement** `default`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L146) **return_statement** `return 0;`


### CDIB::SetPixel — [L151–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L151-L163)

`void CDIB::SetPixel(int x,int y,COLORREF color)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L154) **binary_expression** `x >= 0`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L154) **binary_expression** `x >= 0 && y >=0`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L154) **binary_expression** `y >=0`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L154) **call_expression** `ASSERT(x >= 0 && y >=0)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L155) **binary_expression** `x < width`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L155) **binary_expression** `x < width && y < height`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L155) **binary_expression** `y < height`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L155) **call_expression** `ASSERT(x < width && y < height)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L158) **assignment_expression** `ptr = (unsigned char *)m_pLinePtr[y]`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L158) **cast_expression** `(unsigned char *)m_pLinePtr[y]`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L159) **assignment_expression** `ptr += x*3`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L159) **binary_expression** `x*3`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L160) **assignment_expression** `*ptr++ = (unsigned char)GetBValue(color)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L160) **call_expression** `GetBValue(color)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L160) **cast_expression** `(unsigned char)GetBValue(color)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L160) **update_expression** `ptr++`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L161) **assignment_expression** `*ptr++ = (unsigned char)GetGValue(color)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L161) **call_expression** `GetGValue(color)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L161) **cast_expression** `(unsigned char)GetGValue(color)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L161) **update_expression** `ptr++`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L162) **assignment_expression** `*ptr++ = (unsigned char)GetRValue(color)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L162) **call_expression** `GetRValue(color)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L162) **cast_expression** `(unsigned char)GetRValue(color)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L162) **update_expression** `ptr++`


### CDIB::SetPixel8 — [L165–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L165-L177)

`void CDIB::SetPixel8(int x,int y,unsigned char color)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L168) **binary_expression** `x >= 0`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L168) **binary_expression** `x >= 0 && y >=0`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L168) **binary_expression** `y >=0`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L168) **call_expression** `ASSERT(x >= 0 && y >=0)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L169) **binary_expression** `x < width`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L169) **binary_expression** `x < width && y < height`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L169) **binary_expression** `y < height`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L169) **call_expression** `ASSERT(x < width && y < height)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L173) **assignment_expression** `ptr = GetLinePtr(y)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L173) **call_expression** `GetLinePtr(y)`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L174) **assignment_expression** `aptr = ptr`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L175) **assignment_expression** `ptr += x`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L176) **assignment_expression** `*ptr = color`


### CDIB::GetPixel — [L180–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L180-L192)

`COLORREF CDIB::GetPixel(int x,int y)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L184) **binary_expression** `x >= 0`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L184) **binary_expression** `x >= 0 && y >=0`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L184) **binary_expression** `y >=0`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L184) **call_expression** `ASSERT(x >= 0 && y >=0)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L185) **binary_expression** `x < width`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L185) **binary_expression** `x < width && y < height`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L185) **binary_expression** `y < height`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L185) **call_expression** `ASSERT(x < width && y < height)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L188) **assignment_expression** `ptr = GetLinePtr(y)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L188) **call_expression** `GetLinePtr(y)`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L189) **assignment_expression** `ptr += (x*3)`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L189) **binary_expression** `x*3`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L190) **assignment_expression** `color = RGB(*(ptr+2),*(ptr+1),*ptr)`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L190) **binary_expression** `ptr+1`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L190) **binary_expression** `ptr+2`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L190) **call_expression** `RGB(*(ptr+2),*(ptr+1),*ptr)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L191) **return_statement** `return color;`


### CDIB::GetTempBitmap — [L194–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L194-L209)

`CBitmap *CDIB::GetTempBitmap(CDC& dc)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L198) **binary_expression** `m_pVoid != NULL`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L198) **call_expression** `ASSERT(m_pVoid != NULL)`
- [L199–204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L199-L204) **assignment_expression** `hBitmap = CreateDIBitmap(dc.m_hDC, (PBITMAPINFOHEADER)m_pInfo, CBM_INIT, (const void *)m_pBits, m_pInfo, DIB_RGB_COLORS)`
- [L199–204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L199-L204) **call_expression** `CreateDIBitmap(dc.m_hDC, (PBITMAPINFOHEADER)m_pInfo, CBM_INIT, (const void *)m_pBits, m_pInfo, DIB_RGB_COLORS)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L200) **cast_expression** `(PBITMAPINFOHEADER)m_pInfo`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L202) **cast_expression** `(const void *)m_pBits`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L206) **binary_expression** `hBitmap == NULL`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L206) **if_statement** `if(hBitmap == NULL)`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L206) **return_statement** `return NULL;`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L207) **assignment_expression** `temp = CBitmap::FromHandle(hBitmap)`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L207) **call_expression** `CBitmap::FromHandle(hBitmap)`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L208) **return_statement** `return temp;`


### CDIB::GetBitmap — [L211–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L211-L241)

`CBitmap *CDIB::GetBitmap(CDC& dc)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L215) **binary_expression** `m_pVoid != NULL`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L215) **call_expression** `ASSERT(m_pVoid != NULL)`
- [L216–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L216-L221) **assignment_expression** `hBitmap = CreateDIBitmap(dc.m_hDC, (PBITMAPINFOHEADER)m_pInfo, CBM_INIT, (const void *)m_pBits, m_pInfo, DIB_RGB_COLORS)`
- [L216–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L216-L221) **call_expression** `CreateDIBitmap(dc.m_hDC, (PBITMAPINFOHEADER)m_pInfo, CBM_INIT, (const void *)m_pBits, m_pInfo, DIB_RGB_COLORS)`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L217) **cast_expression** `(PBITMAPINFOHEADER)m_pInfo`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L219) **cast_expression** `(const void *)m_pBits`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L223) **binary_expression** `hBitmap == NULL`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L223) **if_statement** `if(hBitmap == NULL)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L223) **return_statement** `return NULL;`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L224) **assignment_expression** `temp = CBitmap::FromHandle(hBitmap)`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L224) **call_expression** `CBitmap::FromHandle(hBitmap)`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L225) **if_statement** `if(temp)`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L229) **call_expression** `temp->GetBitmap(&bmp)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L230) **assignment_expression** `lpVoid = malloc(bmp.bmWidthBytes*bmp.bmHeight)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L230) **binary_expression** `bmp.bmWidthBytes*bmp.bmHeight`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L230) **call_expression** `malloc(bmp.bmWidthBytes*bmp.bmHeight)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L231) **if_statement** `if(!lpVoid)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L231) **return_statement** `return NULL;`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L231) **unary_expression** `!lpVoid`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L232) **binary_expression** `bmp.bmWidthBytes*bmp.bmHeight`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L232) **call_expression** `temp->GetBitmapBits(bmp.bmWidthBytes*bmp.bmHeight,lpVoid)`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L233) **init_declarator** `*newBmp = new CBitmap`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L233) **new_expression** `new CBitmap`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L234) **call_expression** `newBmp->CreateBitmapIndirect(&bmp)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L235) **binary_expression** `bmp.bmWidthBytes*bmp.bmHeight`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L235) **call_expression** `newBmp->SetBitmapBits(bmp.bmWidthBytes*bmp.bmHeight,lpVoid)`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L236) **call_expression** `free(lpVoid)`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L237) **return_statement** `return newBmp;`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L239) **return_statement** `return NULL;`


### CDIB::CopyLine — [L243–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L243-L252)

`void CDIB::CopyLine(int source,int dest)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L246) **binary_expression** `source <= height`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L246) **binary_expression** `source <= height && source >= 0`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L246) **binary_expression** `source >= 0`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L246) **call_expression** `ASSERT(source <= height && source >= 0)`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L247) **binary_expression** `dest <= height`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L247) **binary_expression** `dest <= height && dest >= 0`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L247) **binary_expression** `dest >= 0`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L247) **call_expression** `ASSERT(dest <= height && dest >= 0)`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L248) **binary_expression** `source == dest`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L248) **if_statement** `if(source == dest)`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L248) **return_statement** `return;`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L249) **assignment_expression** `src = GetLinePtr(source)`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L249) **call_expression** `GetLinePtr(source)`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L250) **assignment_expression** `dst = GetLinePtr(dest)`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L250) **call_expression** `GetLinePtr(dest)`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L251) **call_expression** `memcpy(dst,src,bytes)`


### CDIB::InitDIB — [L254–281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L254-L281)

`void CDIB::InitDIB(COLORREF color)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L259) **binary_expression** `m_pInfo->bmiHeader.biBitCount == 24`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L259) **if_statement** `if(m_pInfo->bmiHeader.biBitCount == 24)`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L262) **assignment_expression** `col[0]=GetBValue(color)`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L262) **call_expression** `GetBValue(color)`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L263) **assignment_expression** `col[1]=GetGValue(color)`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L263) **call_expression** `GetGValue(color)`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L264) **assignment_expression** `col[2]=GetRValue(color)`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L264) **call_expression** `GetRValue(color)`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L265) **assignment_expression** `i=0`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L265) **assignment_expression** `ptr = m_pBits`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L265) **binary_expression** `i < height`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L265) **for_statement** `for(i=0,ptr = m_pBits; i < height; i++)`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L265) **update_expression** `i++`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L267) **assignment_expression** `ptr = m_pBits + i*bytes`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L267) **binary_expression** `i*bytes`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L267) **binary_expression** `m_pBits + i*bytes`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L268) **assignment_expression** `j=0`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L268) **assignment_expression** `ptr+=3`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L268) **binary_expression** `j < width`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L268) **for_statement** `for(j=0; j < width ; j++,ptr+=3)`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L268) **update_expression** `j++`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L270) **call_expression** `memcpy(ptr,col,3)`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L276) **assignment_expression** `i=0`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L276) **assignment_expression** `ptr = m_pBits`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L276) **assignment_expression** `ptr+=bytes`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L276) **binary_expression** `i < height`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L276) **for_statement** `for(i=0,ptr = m_pBits; i < height; i++,ptr+=bytes)`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L276) **update_expression** `i++`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L278) **call_expression** `memset(ptr,(BYTE)color,bytes)`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L278) **cast_expression** `(BYTE)color`


### CDIB::BitBlt — [L284–287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L284-L287)

`void CDIB::BitBlt(HDC hDest,int nXDest,int nYDest,int nWidth,int nHeight,int xSrc,int ySrc)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L286) **binary_expression** `Height()-ySrc`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L286) **binary_expression** `Height()-ySrc-nHeight`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L286) **call_expression** `Height()`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L286) **call_expression** `SetDIBitsToDevice(hDest,nXDest,nYDest,nWidth,nHeight,xSrc,Height()-ySrc-nHeight,0,Height(),m_pBits,m_pInfo,DIB_RGB_COLORS)`


### CDIB::StretchBlt — [L289–293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L289-L293)

`void CDIB::StretchBlt(HDC hDest,int nXDest,int nYDest,int nDWidth,int nDHeight,int xSrc,int ySrc,int nSWidth,int nSHeight)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L292) **assignment_expression** `err = StretchDIBits(hDest,nXDest,nYDest,nDWidth,nDHeight,xSrc,ySrc,nSWidth,nSHeight,m_pBits,(CONST BITMAPINFO * )&m_pInfo->bmiHeader,DIB_RGB_COLORS,SRCCOPY)`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L292) **call_expression** `StretchDIBits(hDest,nXDest,nYDest,nDWidth,nDHeight,xSrc,ySrc,nSWidth,nSHeight,m_pBits,(CONST BITMAPINFO * )&m_pInfo->bmiHeader,DIB_RGB_COLORS,SRCCOPY)`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L292) **cast_expression** `(CONST BITMAPINFO * )&m_pInfo->bmiHeader`


### CDIB::ExpandBlt — [L295–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L295-L303)

`void CDIB::ExpandBlt(int nXDest,int nYDest,int xRatio,int yRatio,CDIB& dibSrc,int xSrc,int ySrc,int nSWidth,int nSHeight)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L297) **call_expression** `SetPalette(dibSrc.m_pRGB)`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L299) **assignment_expression** `nSWidth = xSrc+nSWidth > dibSrc.width ? dibSrc.width-xSrc : nSWidth`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L299) **binary_expression** `dibSrc.width-xSrc`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L299) **binary_expression** `xSrc+nSWidth`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L299) **binary_expression** `xSrc+nSWidth > dibSrc.width`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L299) **conditional_expression** `xSrc+nSWidth > dibSrc.width ? dibSrc.width-xSrc : nSWidth`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L300) **assignment_expression** `nSHeight = ySrc+nSHeight > dibSrc.height? dibSrc.height-ySrc : nSHeight`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L300) **binary_expression** `dibSrc.height-ySrc`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L300) **binary_expression** `ySrc+nSHeight`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L300) **binary_expression** `ySrc+nSHeight > dibSrc.height`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L300) **conditional_expression** `ySrc+nSHeight > dibSrc.height? dibSrc.height-ySrc : nSHeight`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L302) **call_expression** `Expand(nXDest,nYDest,xRatio,yRatio,dibSrc,xSrc,ySrc,nSWidth,nSHeight)`


### CDIB::Expand — [L305–349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L305-L349)

`void CDIB::Expand(int nXDest,int nYDest,int xRatio,int yRatio,CDIB& dibSrc,int xSrc,int ySrc,int nSWidth,int nSHeight)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L310) **assignment_expression** `nDWidth = nSWidth*xRatio`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L310) **binary_expression** `nSWidth*xRatio`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L311) **assignment_expression** `nDHeight = nSHeight*yRatio`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L311) **binary_expression** `nSHeight*yRatio`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L313) **assignment_expression** `nDWidth = nXDest+nDWidth > width ? width-nXDest : nDWidth`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L313) **binary_expression** `nXDest+nDWidth`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L313) **binary_expression** `nXDest+nDWidth > width`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L313) **binary_expression** `width-nXDest`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L313) **conditional_expression** `nXDest+nDWidth > width ? width-nXDest : nDWidth`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L314) **assignment_expression** `nDHeight = nYDest+nDHeight > height ? height-nYDest : nDHeight`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L314) **binary_expression** `height-nYDest`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L314) **binary_expression** `nYDest+nDHeight`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L314) **binary_expression** `nYDest+nDHeight > height`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L314) **conditional_expression** `nYDest+nDHeight > height ? height-nYDest : nDHeight`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L316) **assignment_expression** `xNum = nDWidth/xRatio`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L316) **binary_expression** `nDWidth/xRatio`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L317) **assignment_expression** `yNum = nDHeight/yRatio`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L317) **binary_expression** `nDHeight/yRatio`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L318) **assignment_expression** `xErr = nDWidth%xRatio`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L318) **binary_expression** `nDWidth%xRatio`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L319) **assignment_expression** `yErr = nDHeight%yRatio`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L319) **binary_expression** `nDHeight%yRatio`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L324) **assignment_expression** `buffer = (unsigned char *)malloc(nDWidth+20)`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L324) **binary_expression** `nDWidth+20`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L324) **call_expression** `malloc(nDWidth+20)`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L324) **cast_expression** `(unsigned char *)malloc(nDWidth+20)`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L325) **if_statement** `if(!buffer)`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L325) **return_statement** `return;`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L325) **unary_expression** `!buffer`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L327) **assignment_expression** `i=0`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L327) **binary_expression** `i < yNum`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L327) **for_statement** `for(i=0; i < yNum; i++,ySrc++)`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L327) **update_expression** `i++`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L327) **update_expression** `ySrc++`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L329) **assignment_expression** `srcPtr = dibSrc.GetLinePtr(ySrc) + xSrc`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L329) **binary_expression** `dibSrc.GetLinePtr(ySrc) + xSrc`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L329) **call_expression** `dibSrc.GetLinePtr(ySrc)`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L330) **assignment_expression** `ptr = buffer`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L331) **assignment_expression** `j=0`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L331) **assignment_expression** `ptr+=xRatio`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L331) **binary_expression** `j < xNum`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L331) **for_statement** `for(j=0; j < xNum; j++,ptr+=xRatio)`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L331) **update_expression** `j++`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L333) **binary_expression** `srcPtr+j`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L333) **call_expression** `memset(ptr,*(srcPtr+j),xRatio)`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L334) **assignment_expression** `k=*(srcPtr+j)`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L334) **binary_expression** `srcPtr+j`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L336) **call_expression** `memset(ptr,(unsigned char)k,xErr)`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L336) **cast_expression** `(unsigned char)k`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L337) **assignment_expression** `j=0`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L337) **binary_expression** `j < yRatio`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L337) **for_statement** `for(j=0; j < yRatio ; j++,nYDest++)`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L337) **update_expression** `j++`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L337) **update_expression** `nYDest++`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L339) **assignment_expression** `destPtr = GetLinePtr(nYDest) + nXDest`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L339) **binary_expression** `GetLinePtr(nYDest) + nXDest`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L339) **call_expression** `GetLinePtr(nYDest)`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L340) **call_expression** `memcpy(destPtr,buffer,nDWidth)`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L343) **assignment_expression** `j=0`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L343) **binary_expression** `j < yErr`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L343) **for_statement** `for(j=0; j < yErr; j++,nYDest++)`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L343) **update_expression** `j++`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L343) **update_expression** `nYDest++`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L345) **assignment_expression** `destPtr = GetLinePtr(nYDest) + nXDest`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L345) **binary_expression** `GetLinePtr(nYDest) + nXDest`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L345) **call_expression** `GetLinePtr(nYDest)`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L346) **call_expression** `memcpy(destPtr,buffer,nDWidth)`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L348) **call_expression** `free(buffer)`


### CDIB::StretchBlt — [L351–428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L351-L428)

`void CDIB::StretchBlt(int nXDest,int nYDest,int nDWidth,int nDHeight,CDIB& dibSrc,int xSrc,int ySrc,int nSWidth,int nSHeight)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L353) **call_expression** `SetPalette(dibSrc.m_pRGB)`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L354) **assignment_expression** `nDWidth = nXDest+nDWidth > width ? width-nXDest : nDWidth`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L354) **binary_expression** `nXDest+nDWidth`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L354) **binary_expression** `nXDest+nDWidth > width`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L354) **binary_expression** `width-nXDest`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L354) **conditional_expression** `nXDest+nDWidth > width ? width-nXDest : nDWidth`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L355) **assignment_expression** `nDHeight = nYDest+nDHeight > height ? height-nYDest : nDHeight`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L355) **binary_expression** `height-nYDest`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L355) **binary_expression** `nYDest+nDHeight`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L355) **binary_expression** `nYDest+nDHeight > height`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L355) **conditional_expression** `nYDest+nDHeight > height ? height-nYDest : nDHeight`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L357) **assignment_expression** `nSWidth = xSrc+nSWidth > dibSrc.width ? dibSrc.width-xSrc : nSWidth`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L357) **binary_expression** `dibSrc.width-xSrc`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L357) **binary_expression** `xSrc+nSWidth`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L357) **binary_expression** `xSrc+nSWidth > dibSrc.width`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L357) **conditional_expression** `xSrc+nSWidth > dibSrc.width ? dibSrc.width-xSrc : nSWidth`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L358) **assignment_expression** `nSHeight = ySrc+nSHeight > dibSrc.height? dibSrc.height-ySrc : nSHeight`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L358) **binary_expression** `dibSrc.height-ySrc`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L358) **binary_expression** `ySrc+nSHeight`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L358) **binary_expression** `ySrc+nSHeight > dibSrc.height`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L358) **conditional_expression** `ySrc+nSHeight > dibSrc.height? dibSrc.height-ySrc : nSHeight`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L363) **assignment_expression** `xDiv = nDWidth/nSWidth`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L363) **binary_expression** `nDWidth/nSWidth`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L364) **assignment_expression** `xMod = nDWidth%nSWidth`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L364) **binary_expression** `nDWidth%nSWidth`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L366) **assignment_expression** `yDiv = nDHeight/nSHeight`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L366) **binary_expression** `nDHeight/nSHeight`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L367) **assignment_expression** `yMod = nDHeight%nSHeight`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L367) **binary_expression** `nDHeight%nSHeight`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L369) **binary_expression** `!xMod && !yMod`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L369) **binary_expression** `!xMod && !yMod && xDiv > 0`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L369) **binary_expression** `!xMod && !yMod && xDiv > 0 && yDiv > 0`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L369) **binary_expression** `xDiv > 0`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L369) **binary_expression** `yDiv > 0`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L369) **if_statement** `if(!xMod && !yMod && xDiv > 0 && yDiv > 0)`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L369) **unary_expression** `!xMod`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L369) **unary_expression** `!yMod`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L371) **call_expression** `ExpandBlt(nXDest,nYDest,xDiv,yDiv,dibSrc,xSrc,ySrc,nSWidth,nSHeight)`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L372) **return_statement** `return;`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L376) **assignment_expression** `tempPtr = (unsigned char *)malloc(nDWidth+20)`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L376) **binary_expression** `nDWidth+20`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L376) **call_expression** `malloc(nDWidth+20)`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L376) **cast_expression** `(unsigned char *)malloc(nDWidth+20)`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L379) **assignment_expression** `i=yErr=m=0`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L379) **assignment_expression** `m=0`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L379) **assignment_expression** `yErr=m=0`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L379) **binary_expression** `i < nSHeight`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L379) **for_statement** `for(i=yErr=m=0; i < nSHeight; i++)`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L379) **update_expression** `i++`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L381) **assignment_expression** `srcPix = dibSrc.GetLinePtr(i+ySrc) + xSrc`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L381) **binary_expression** `dibSrc.GetLinePtr(i+ySrc) + xSrc`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L381) **binary_expression** `i+ySrc`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L381) **call_expression** `dibSrc.GetLinePtr(i+ySrc)`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L382) **assignment_expression** `q = tempPtr`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L383) **assignment_expression** `j=l=xErr=0`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L383) **assignment_expression** `l=xErr=0`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L383) **assignment_expression** `xErr=0`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L383) **binary_expression** `j < nSWidth`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L383) **for_statement** `for(j=l=xErr=0; j < nSWidth; j++,srcPix++)`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L383) **update_expression** `j++`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L383) **update_expression** `srcPix++`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L385) **assignment_expression** `k = xDiv`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L386) **assignment_expression** `xErr += xMod`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L387) **binary_expression** `xErr >= nSWidth`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L387) **if_statement** `if(xErr >= nSWidth)`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L389) **update_expression** `k++`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L390) **assignment_expression** `xErr%=nSWidth`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L392) **assignment_expression** `x=0`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L393) **binary_expression** `l < nDWidth`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L393) **binary_expression** `l < nDWidth && x < k`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L393) **binary_expression** `x < k`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L393) **while_statement** `while(l < nDWidth && x < k)`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L395) **assignment_expression** `*q++ = *srcPix`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L395) **update_expression** `q++`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L396) **update_expression** `l++`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L397) **update_expression** `x++`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L400) **binary_expression** `l < nDWidth`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L400) **while_statement** `while(l < nDWidth)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L402) **assignment_expression** `*q++=*srcPix`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L402) **update_expression** `q++`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L403) **update_expression** `l++`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L405) **assignment_expression** `k= yDiv`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L406) **assignment_expression** `yErr += yMod`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L407) **binary_expression** `yErr >= nSHeight`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L407) **if_statement** `if(yErr >= nSHeight)`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L409) **update_expression** `k++`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L410) **assignment_expression** `yErr%=nSHeight`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L412) **assignment_expression** `y=0`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L413) **binary_expression** `m < nDHeight`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L413) **binary_expression** `m < nDHeight && y < k`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L413) **binary_expression** `y < k`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L413) **while_statement** `while(m < nDHeight && y < k)`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L415) **assignment_expression** `destPix = GetLinePtr(m+nYDest) + nXDest`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L415) **binary_expression** `GetLinePtr(m+nYDest) + nXDest`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L415) **binary_expression** `m+nYDest`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L415) **call_expression** `GetLinePtr(m+nYDest)`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L416) **call_expression** `memcpy(destPix,tempPtr,nDWidth)`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L417) **update_expression** `m++`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L418) **update_expression** `y++`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L421) **binary_expression** `m < nDHeight`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L421) **while_statement** `while(m < nDHeight )`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L423) **assignment_expression** `destPix = GetLinePtr(m+nYDest) + nXDest`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L423) **binary_expression** `GetLinePtr(m+nYDest) + nXDest`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L423) **binary_expression** `m+nYDest`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L423) **call_expression** `GetLinePtr(m+nYDest)`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L424) **call_expression** `memcpy(destPix,tempPtr,nDWidth)`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L425) **update_expression** `m++`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L427) **call_expression** `free(tempPtr)`


### CDIB::BitBlt — [L430–502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L430-L502)

`void CDIB::BitBlt(int nXDest,int nYDest,int nWidth,int nHeight,CDIB& dibSrc,int nSrcX,int nSrcY,BYTE *colors)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L432) **call_expression** `SetPalette(dibSrc.m_pRGB)`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L433) **binary_expression** `nXDest < 0`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L433) **if_statement** `if(nXDest < 0)`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L435) **assignment_expression** `nSrcX -= nXDest`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L436) **assignment_expression** `nWidth += nXDest`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L437) **assignment_expression** `nXDest=0`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L439) **binary_expression** `nYDest < 0`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L439) **if_statement** `if(nYDest < 0)`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L441) **assignment_expression** `nSrcY -= nYDest`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L442) **assignment_expression** `nHeight += nYDest`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L443) **assignment_expression** `nYDest=0`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L445) **binary_expression** `nSrcX < 0`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L445) **if_statement** `if(nSrcX < 0)`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L447) **assignment_expression** `nXDest -= nSrcX`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L448) **assignment_expression** `nWidth += nSrcX`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L449) **assignment_expression** `nSrcX=0`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L451) **binary_expression** `nSrcY < 0`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L451) **if_statement** `if(nSrcY < 0)`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L453) **assignment_expression** `nYDest -= nSrcY`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L454) **assignment_expression** `nHeight += nSrcY`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L455) **assignment_expression** `nSrcY=0`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L457) **assignment_expression** `nWidth = nXDest+nWidth > width ? width-nXDest : nWidth`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L457) **binary_expression** `nXDest+nWidth`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L457) **binary_expression** `nXDest+nWidth > width`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L457) **binary_expression** `width-nXDest`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L457) **conditional_expression** `nXDest+nWidth > width ? width-nXDest : nWidth`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L458) **assignment_expression** `nHeight = nYDest+nHeight > height ? height-nYDest : nHeight`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L458) **binary_expression** `height-nYDest`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L458) **binary_expression** `nYDest+nHeight`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L458) **binary_expression** `nYDest+nHeight > height`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L458) **conditional_expression** `nYDest+nHeight > height ? height-nYDest : nHeight`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L460) **assignment_expression** `nWidth = nSrcX+nWidth > dibSrc.width ? dibSrc.width-nSrcX : nWidth`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L460) **binary_expression** `dibSrc.width-nSrcX`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L460) **binary_expression** `nSrcX+nWidth`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L460) **binary_expression** `nSrcX+nWidth > dibSrc.width`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L460) **conditional_expression** `nSrcX+nWidth > dibSrc.width ? dibSrc.width-nSrcX : nWidth`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L461) **assignment_expression** `nHeight = nSrcY+nHeight > dibSrc.height? dibSrc.height-nSrcY : nHeight`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L461) **binary_expression** `dibSrc.height-nSrcY`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L461) **binary_expression** `nSrcY+nHeight`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L461) **binary_expression** `nSrcY+nHeight > dibSrc.height`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L461) **conditional_expression** `nSrcY+nHeight > dibSrc.height? dibSrc.height-nSrcY : nHeight`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L463) **assignment_expression** `nWidth = __max(0,nWidth)`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L463) **call_expression** `__max(0,nWidth)`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L464) **assignment_expression** `nHeight = __max(0,nHeight)`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L464) **call_expression** `__max(0,nHeight)`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L467) **if_statement** `if(!colors)`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L467) **unary_expression** `!colors`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L469) **assignment_expression** `i=0`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L469) **assignment_expression** `k=nSrcY`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L469) **assignment_expression** `l=nYDest`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L469) **binary_expression** `i < nHeight`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L469) **for_statement** `for(i=0,k=nSrcY,l=nYDest; i < nHeight; i++,k++,l++)`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L469) **update_expression** `i++`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L469) **update_expression** `k++`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L469) **update_expression** `l++`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L471) **binary_expression** `k < 0`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L471) **binary_expression** `k < 0 \|\| l < 0`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L471) **binary_expression** `l < 0`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L471) **if_statement** `if(k < 0 \|\| l < 0)`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L473) **continue_statement** `continue;`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L477) **assignment_expression** `srcPtr = dibSrc.GetLinePtr(k)`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L477) **call_expression** `dibSrc.GetLinePtr(k)`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L478) **assignment_expression** `destPtr = GetLinePtr(l)`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L478) **call_expression** `GetLinePtr(l)`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L479) **binary_expression** `destPtr+nXDest`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L479) **binary_expression** `srcPtr+nSrcX`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L479) **call_expression** `memcpy(destPtr+nXDest,srcPtr+nSrcX,nWidth)`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L485) **assignment_expression** `i=0`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L485) **assignment_expression** `k=nSrcY`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L485) **assignment_expression** `l=nYDest`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L485) **binary_expression** `i < nHeight`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L485) **for_statement** `for(i=0,k=nSrcY,l=nYDest; i < nHeight; i++,k++,l++)`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L485) **update_expression** `i++`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L485) **update_expression** `k++`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L485) **update_expression** `l++`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L487) **binary_expression** `k < 0`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L487) **binary_expression** `k < 0 \|\| l < 0`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L487) **binary_expression** `l < 0`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L487) **if_statement** `if(k < 0 \|\| l < 0)`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L489) **continue_statement** `continue;`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L493) **assignment_expression** `srcPtr = dibSrc.GetLinePtr(k)+nXDest`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L493) **binary_expression** `dibSrc.GetLinePtr(k)+nXDest`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L493) **call_expression** `dibSrc.GetLinePtr(k)`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L494) **assignment_expression** `destPtr = GetLinePtr(l)+nSrcX`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L494) **binary_expression** `GetLinePtr(l)+nSrcX`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L494) **call_expression** `GetLinePtr(l)`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L495) **assignment_expression** `j=0`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L495) **binary_expression** `j < nWidth`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L495) **for_statement** `for(j=0; j < nWidth; j++,srcPtr++,destPtr++)`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L495) **update_expression** `destPtr++`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L495) **update_expression** `j++`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L495) **update_expression** `srcPtr++`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L497) **assignment_expression** `*destPtr=*srcPtr`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L497) **if_statement** `if(colors[*srcPtr])`


### CDIB::GetLinePtr — [L504–510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L504-L510)

`unsigned char *CDIB::GetLinePtr(int line)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L509) **return_statement** `return m_pLinePtr[line];`


### CDIB::CopyDIB — [L512–521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L512-L521)

`BOOL CDIB::CopyDIB(CDIB& dib)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L514) **call_expression** `Create(dib.m_pInfo->bmiHeader)`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L514) **if_statement** `if(Create(dib.m_pInfo->bmiHeader))`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L516) **call_expression** `SetPalette(dib.m_pRGB)`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L517) **binary_expression** `height*bytes`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L517) **call_expression** `memcpy(m_pBits,dib.m_pBits,height*bytes)`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L518) **return_statement** `return TRUE;`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L520) **return_statement** `return FALSE;`


### CDIB::ReplaceColor — [L523–535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L523-L535)

`void CDIB::ReplaceColor(unsigned char oldColor,unsigned char newColor)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L527) **assignment_expression** `i=0`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L527) **binary_expression** `i < height`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L527) **for_statement** `for(i=0; i < height; i++)`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L527) **update_expression** `i++`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L529) **assignment_expression** `ptr = GetLinePtr(i)`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L529) **call_expression** `GetLinePtr(i)`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L530) **assignment_expression** `j=0`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L530) **binary_expression** `j < width`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L530) **for_statement** `for(j=0; j < width; j++)`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L530) **update_expression** `j++`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L532) **assignment_expression** `ptr[j] = newColor`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L532) **binary_expression** `ptr[j] == oldColor`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L532) **if_statement** `if(ptr[j] == oldColor)`


### CDIB::operator= — [L538–542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L538-L542)

`CDIB& CDIB::operator=(CDIB& dib)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L540) **call_expression** `CopyDIB(dib)`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L541) **return_statement** `return *this;`


### CDIB::GetDIBits — [L544–558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L544-L558)

`HANDLE CDIB::GetDIBits(int nStartX,int nStartY,int nCx,int nCy)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L546) **binary_expression** `nStartX == -1`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L546) **if_statement** `if(nStartX == -1)`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L548) **assignment_expression** `nStartX = nStartY=0`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L548) **assignment_expression** `nStartY=0`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L549) **assignment_expression** `nCx = width`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L550) **assignment_expression** `nCy = height`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L552) **call_expression** `dib.Create(nCx,nCy,8)`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L553) **call_expression** `dib.BitBlt(0,0,nCx,nCy,*this,0,0)`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L554) **call_expression** `dib.SetPalette(m_pRGB)`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L555) **call_expression** `dib.DIBHandle()`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L555) **return_statement** `return dib.DIBHandle();`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L557) **call_expression** `DIBHandle()`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L557) **return_statement** `return DIBHandle();`


### CDIB::GetDIBSize — [L560–563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L560-L563)

`DWORD CDIB::GetDIBSize()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L562) **binary_expression** `bytes*height`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L562) **binary_expression** `sizeof(BITMAPINFOHEADER) + sizeof(RGBQUAD)*GetPaletteSize()`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L562) **binary_expression** `sizeof(BITMAPINFOHEADER) + sizeof(RGBQUAD)*GetPaletteSize() + bytes*height`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L562) **binary_expression** `sizeof(RGBQUAD)*GetPaletteSize()`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L562) **call_expression** `GetPaletteSize()`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L562) **return_statement** `return sizeof(BITMAPINFOHEADER) + sizeof(RGBQUAD)*GetPaletteSize() + bytes*height;`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L562) **sizeof_expression** `sizeof(BITMAPINFOHEADER)`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L562) **sizeof_expression** `sizeof(RGBQUAD)`


### CDIB::DIBHandle — [L565–584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L565-L584)

`HANDLE CDIB::DIBHandle()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L569) **assignment_expression** `nSize = sizeof(BITMAPINFOHEADER) + sizeof(RGBQUAD)*GetPaletteSize() + bytes*height`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L569) **binary_expression** `bytes*height`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L569) **binary_expression** `sizeof(BITMAPINFOHEADER) + sizeof(RGBQUAD)*GetPaletteSize()`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L569) **binary_expression** `sizeof(BITMAPINFOHEADER) + sizeof(RGBQUAD)*GetPaletteSize() + bytes*height`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L569) **binary_expression** `sizeof(RGBQUAD)*GetPaletteSize()`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L569) **call_expression** `GetPaletteSize()`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L569) **sizeof_expression** `sizeof(BITMAPINFOHEADER)`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L569) **sizeof_expression** `sizeof(RGBQUAD)`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L570) **assignment_expression** `hMem = GlobalAlloc(GMEM_DDESHARE \| GMEM_MOVEABLE,nSize)`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L570) **binary_expression** `GMEM_DDESHARE \| GMEM_MOVEABLE`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L570) **call_expression** `GlobalAlloc(GMEM_DDESHARE \| GMEM_MOVEABLE,nSize)`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L571) **binary_expression** `hMem == NULL`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L571) **if_statement** `if(hMem == NULL)`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L571) **return_statement** `return NULL;`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L575) **assignment_expression** `lpVoid = (UCHAR *)GlobalLock(hMem)`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L575) **call_expression** `GlobalLock(hMem)`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L575) **cast_expression** `(UCHAR *)GlobalLock(hMem)`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L576) **assignment_expression** `pHead = (LPBITMAPINFOHEADER )lpVoid`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L576) **cast_expression** `(LPBITMAPINFOHEADER )lpVoid`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L577) **call_expression** `memcpy(pHead,&m_pInfo->bmiHeader,sizeof(BITMAPINFOHEADER))`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L577) **sizeof_expression** `sizeof(BITMAPINFOHEADER)`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L578) **assignment_expression** `pRgb = (RGBQUAD *)(lpVoid + sizeof(BITMAPINFOHEADER) )`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L578) **binary_expression** `lpVoid + sizeof(BITMAPINFOHEADER)`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L578) **cast_expression** `(RGBQUAD *)(lpVoid + sizeof(BITMAPINFOHEADER) )`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L578) **sizeof_expression** `sizeof(BITMAPINFOHEADER)`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L579) **binary_expression** `sizeof(RGBQUAD)*GetPaletteSize()`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L579) **call_expression** `GetPaletteSize()`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L579) **call_expression** `memcpy(pRgb,m_pRGB,sizeof(RGBQUAD)*GetPaletteSize())`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L579) **sizeof_expression** `sizeof(RGBQUAD)`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L580) **assignment_expression** `pBits = lpVoid + sizeof(BITMAPINFOHEADER) + sizeof(RGBQUAD)*GetPaletteSize()`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L580) **binary_expression** `lpVoid + sizeof(BITMAPINFOHEADER)`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L580) **binary_expression** `lpVoid + sizeof(BITMAPINFOHEADER) + sizeof(RGBQUAD)*GetPaletteSize()`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L580) **binary_expression** `sizeof(RGBQUAD)*GetPaletteSize()`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L580) **call_expression** `GetPaletteSize()`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L580) **sizeof_expression** `sizeof(BITMAPINFOHEADER)`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L580) **sizeof_expression** `sizeof(RGBQUAD)`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L581) **binary_expression** `height*bytes`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L581) **call_expression** `memcpy(pBits,m_pBits,height*bytes)`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L582) **call_expression** `GlobalUnlock(lpVoid)`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L583) **return_statement** `return hMem;`


### CDIB::CreateFromHandle — [L586–621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L586-L621)

`BOOL CDIB::CreateFromHandle(HANDLE hMem,int bits)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L588) **call_expression** `DestroyDIB()`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L592) **assignment_expression** `lpVoid = (UCHAR *)GlobalLock(hMem)`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L592) **call_expression** `GlobalLock(hMem)`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L592) **cast_expression** `(UCHAR *)GlobalLock(hMem)`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L593) **assignment_expression** `pHead = (LPBITMAPINFOHEADER )lpVoid`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L593) **cast_expression** `(LPBITMAPINFOHEADER )lpVoid`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L594) **assignment_expression** `width = pHead->biWidth`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L595) **assignment_expression** `height = pHead->biHeight`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L596) **assignment_expression** `m_nBits = pHead->biBitCount`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L597) **binary_expression** `pHead->biCompression != BI_RGB`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L597) **if_statement** `if(pHead->biCompression != BI_RGB)`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L599) **call_expression** `GlobalUnlock(lpVoid)`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L600) **return_statement** `return FALSE;`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L602) **binary_expression** `pHead->biBitCount >= 15`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L602) **if_statement** `if(pHead->biBitCount >= 15)`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L604) **binary_expression** `pHead->biBitCount != 24`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L604) **if_statement** `if(pHead->biBitCount != 24)`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L606) **call_expression** `GlobalUnlock(lpVoid)`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L607) **return_statement** `return FALSE;`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L610) **call_expression** `Create(*pHead)`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L610) **if_statement** `if(!Create(*pHead))`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L610) **unary_expression** `!Create(*pHead)`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L612) **call_expression** `GlobalUnlock(lpVoid)`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L613) **return_statement** `return FALSE;`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L615) **assignment_expression** `pRgb = (RGBQUAD *)(lpVoid + sizeof(BITMAPINFOHEADER) )`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L615) **binary_expression** `lpVoid + sizeof(BITMAPINFOHEADER)`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L615) **cast_expression** `(RGBQUAD *)(lpVoid + sizeof(BITMAPINFOHEADER) )`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L615) **sizeof_expression** `sizeof(BITMAPINFOHEADER)`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L616) **binary_expression** `sizeof(RGBQUAD)*GetPaletteSize()`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L616) **call_expression** `GetPaletteSize()`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L616) **call_expression** `memcpy(m_pRGB,pRgb,sizeof(RGBQUAD)*GetPaletteSize())`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L616) **sizeof_expression** `sizeof(RGBQUAD)`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L617) **assignment_expression** `pBits = lpVoid + sizeof(BITMAPINFOHEADER) + sizeof(RGBQUAD)*GetPaletteSize()`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L617) **binary_expression** `lpVoid + sizeof(BITMAPINFOHEADER)`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L617) **binary_expression** `lpVoid + sizeof(BITMAPINFOHEADER) + sizeof(RGBQUAD)*GetPaletteSize()`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L617) **binary_expression** `sizeof(RGBQUAD)*GetPaletteSize()`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L617) **call_expression** `GetPaletteSize()`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L617) **sizeof_expression** `sizeof(BITMAPINFOHEADER)`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L617) **sizeof_expression** `sizeof(RGBQUAD)`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L618) **binary_expression** `height*bytes`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L618) **call_expression** `memcpy(m_pBits,pBits,height*bytes)`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L619) **call_expression** `GlobalUnlock(lpVoid)`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L620) **return_statement** `return TRUE;`


### CDIB::UseGamma — [L623–629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L623-L629)

`void CDIB::UseGamma(float fg,BOOL bUse)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L625) **assignment_expression** `m_bUseGamma = bUse`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L626) **assignment_expression** `m_fOldGamma = m_fGamma`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L627) **assignment_expression** `m_fGamma = fg`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L628) **call_expression** `CreateGammaCurve()`


### CDIB::CreateGammaCurve — [L632–639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L632-L639)

`void CDIB::CreateGammaCurve()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L635) **assignment_expression** `i=0`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L635) **binary_expression** `i<256`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L635) **for_statement** `for(i=0;i<256;++i)`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L635) **update_expression** `++i`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L637) **assignment_expression** `Gamma[i]=(int)(255 * pow(static_cast<float>(i/255.0f),static_cast<float>(m_fGamma)) + (double)0.5)`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L637) **binary_expression** `255 * pow(static_cast<float>(i/255.0f),static_cast<float>(m_fGamma))`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L637) **binary_expression** `255 * pow(static_cast<float>(i/255.0f),static_cast<float>(m_fGamma)) + (double)0.5`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L637) **binary_expression** `i/255.0f`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L637) **call_expression** `pow(static_cast<float>(i/255.0f),static_cast<float>(m_fGamma))`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L637) **call_expression** `static_cast<float>(i/255.0f)`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L637) **call_expression** `static_cast<float>(m_fGamma)`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L637) **cast_expression** `(double)0.5`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L637) **cast_expression** `(int)(255 * pow(static_cast<float>(i/255.0f),static_cast<float>(m_fGamma)) + (double)0.5)`


### CDIB::GetPixel — [L643–650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L643-L650)

`void CDIB::GetPixel(UINT x,UINT y,int& pixel)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L645) **binary_expression** `x < (UINT)Width()`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L645) **call_expression** `ASSERT(x < (UINT)Width())`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L645) **call_expression** `Width()`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L645) **cast_expression** `(UINT)Width()`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L646) **binary_expression** `y < (UINT)Height()`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L646) **call_expression** `ASSERT(y < (UINT)Height())`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L646) **call_expression** `Height()`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L646) **cast_expression** `(UINT)Height()`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L647) **binary_expression** `x >= (UINT)Width()`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L647) **call_expression** `Width()`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L647) **cast_expression** `(UINT)Width()`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L647) **if_statement** `if(x >= (UINT)Width())`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L647) **return_statement** `return;`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L648) **binary_expression** `y >= (UINT)Height()`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L648) **call_expression** `Height()`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L648) **cast_expression** `(UINT)Height()`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L648) **if_statement** `if(y >= (UINT)Height())`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L648) **return_statement** `return;`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L649) **assignment_expression** `pixel=(GetLinePtr(y))[x]`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L649) **call_expression** `GetLinePtr(y)`


### CDIB::Make8Bit — [L652–676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L652-L676)

`BOOL CDIB::Make8Bit(CDIB& dib)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L655) **binary_expression** `Width() == dib.Width()`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L655) **call_expression** `ASSERT(Width() == dib.Width())`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L655) **call_expression** `Width()`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L655) **call_expression** `dib.Width()`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L656) **binary_expression** `Height() == dib.Height()`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L656) **call_expression** `ASSERT(Height() == dib.Height())`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L656) **call_expression** `Height()`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L656) **call_expression** `dib.Height()`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L657) **assignment_expression** `nBits = dib.GetBitCount()`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L657) **call_expression** `dib.GetBitCount()`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L658) **switch_statement** `switch(nBits)`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L660) **case_statement** `case 1`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L661) **call_expression** `SwitchFromOne(dib)`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L661) **return_statement** `return SwitchFromOne(dib);`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L662) **break_statement** `break;`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L663) **case_statement** `case 4`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L664) **call_expression** `SwitchFromFour(dib)`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L664) **return_statement** `return SwitchFromFour(dib);`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L665) **break_statement** `break;`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L666) **case_statement** `case 8`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L667) **call_expression** `SwitchPalette(dib)`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L667) **return_statement** `return SwitchPalette(dib);`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L668) **break_statement** `break;`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L669) **case_statement** `case 24`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L670) **call_expression** `SwitchFrom24(dib)`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L670) **return_statement** `return SwitchFrom24(dib);`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L671) **break_statement** `break;`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L672) **case_statement** `default`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L673) **return_statement** `return FALSE;`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L675) **return_statement** `return FALSE;`


### CDIB::SwitchFromOne — [L700–722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L700-L722)

`BOOL CDIB::SwitchFromOne(CDIB& dib)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L706) **assignment_expression** `w = Width()`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L706) **call_expression** `Width()`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L707) **assignment_expression** `h = Height()`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L707) **call_expression** `Height()`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L708) **call_expression** `memset(CachePtr,0,sizeof(CachePtr))`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L708) **sizeof_expression** `sizeof(CachePtr)`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L709) **assignment_expression** `cols[0]=ClosestColor(dib.m_pRGB)`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L709) **call_expression** `ClosestColor(dib.m_pRGB)`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L710) **assignment_expression** `cols[1]=ClosestColor(dib.m_pRGB+1)`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L710) **binary_expression** `dib.m_pRGB+1`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L710) **call_expression** `ClosestColor(dib.m_pRGB+1)`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L711) **assignment_expression** `i=0`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L711) **binary_expression** `i < h`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L711) **for_statement** `for(i=0; i < h; i++)`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L711) **update_expression** `i++`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L713) **assignment_expression** `dPtr = GetLinePtr(i)`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L713) **call_expression** `GetLinePtr(i)`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L714) **assignment_expression** `sPtr = dib.GetLinePtr(i)`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L714) **call_expression** `dib.GetLinePtr(i)`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L715) **assignment_expression** `j=0`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L715) **binary_expression** `j < w`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L715) **for_statement** `for(j=0 ; j < w; j++,dPtr++)`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L715) **update_expression** `dPtr++`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L715) **update_expression** `j++`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L717) **assignment_expression** `*dPtr = cols[0]`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L717) **binary_expression** `j&7`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L717) **binary_expression** `j>>3`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L717) **binary_expression** `sPtr[j>>3] & masktable[j&7]`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L717) **if_statement** `if(!(sPtr[j>>3] & masktable[j&7]))`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L717) **unary_expression** `!(sPtr[j>>3] & masktable[j&7])`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L718) **assignment_expression** `*dPtr = cols[1]`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L721) **return_statement** `return TRUE;`


### CDIB::SwitchFromFour — [L724–752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L724-L752)

`BOOL CDIB::SwitchFromFour(CDIB& dib)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L729) **assignment_expression** `w = Width()`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L729) **call_expression** `Width()`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L730) **assignment_expression** `h = Height()`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L730) **call_expression** `Height()`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L731) **call_expression** `memset(CachePtr,0,sizeof(CachePtr))`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L731) **sizeof_expression** `sizeof(CachePtr)`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L732) **assignment_expression** `i=0`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L732) **binary_expression** `i < 16`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L732) **for_statement** `for(i=0; i < 16; i++)`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L732) **update_expression** `i++`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L734) **assignment_expression** `cols[i]=ClosestColor(dib.m_pRGB+i)`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L734) **binary_expression** `dib.m_pRGB+i`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L734) **call_expression** `ClosestColor(dib.m_pRGB+i)`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L736) **assignment_expression** `i=0`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L736) **binary_expression** `i < h`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L736) **for_statement** `for(i=0; i < h; i++)`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L736) **update_expression** `i++`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L738) **assignment_expression** `dPtr = GetLinePtr(i)`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L738) **call_expression** `GetLinePtr(i)`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L739) **assignment_expression** `sPtr = dib.GetLinePtr(i)`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L739) **call_expression** `dib.GetLinePtr(i)`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L740) **assignment_expression** `j=0`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L740) **binary_expression** `j < w`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L740) **for_statement** `for(j=0 ; j < w; j++,dPtr++)`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L740) **update_expression** `dPtr++`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L740) **update_expression** `j++`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L742) **assignment_expression** `n = (*sPtr & 0xf0)>>4`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L742) **binary_expression** `(*sPtr & 0xf0)>>4`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L742) **binary_expression** `*sPtr & 0xf0`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L742) **binary_expression** `j&1`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L742) **if_statement** `if(!(j&1))`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L742) **unary_expression** `!(j&1)`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L745) **assignment_expression** `n = *sPtr & 0x0f`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L745) **binary_expression** `*sPtr & 0x0f`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L746) **update_expression** `sPtr++`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L748) **assignment_expression** `*dPtr = cols[n]`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L751) **return_statement** `return TRUE;`


### CDIB::SwitchPalette — [L754–776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DIB.cpp#L754-L776)

`BOOL CDIB::SwitchPalette(CDIB& dib)`

Ordered static implementation evidence (operations, calls, conditions and returns):
