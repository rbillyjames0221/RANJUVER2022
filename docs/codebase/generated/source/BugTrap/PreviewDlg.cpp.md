# RanSource/BugTrap/PreviewDlg.cpp

Source: [RanSource/BugTrap/PreviewDlg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp)

- Encoding: `utf-8-sig`; lines: 688
- Parsed function definitions: 19; syntax errors: 3
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L1) `stdafx.h` — relative-exact: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L16) `resource.h` — relative-exact: [RanSource/BugTrap/resource.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/resource.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L17) `PreviewDlg.h` — relative-exact: [RanSource/BugTrap/PreviewDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L18) `BugTrapUtils.h` — relative-exact: [RanSource/BugTrap/BugTrapUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L19) `ResManager.h` — relative-exact: [RanSource/BugTrap/ResManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ResManager.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L20) `LayoutManager.h` — relative-exact: [RanSource/BugTrap/LayoutManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.h)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L21) `Splitter.h` — relative-exact: [RanSource/BugTrap/Splitter.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h)
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L22) `TextFormat.h` — relative-exact: [RanSource/BugTrap/TextFormat.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.h)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L23) `TextView.h` — relative-exact: [RanSource/BugTrap/TextView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.h)
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L24) `HexView.h` — relative-exact: [RanSource/BugTrap/HexView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L25) `ImageView.h` — relative-exact: [RanSource/BugTrap/ImageView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L26) `Globals.h` — relative-exact: [RanSource/BugTrap/Globals.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Globals.h)
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L27) `WaitCursor.h` — relative-exact: [RanSource/BugTrap/WaitCursor.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h)

## Types, fields, declarations, enumerators and macros
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L30-L31) **preproc_def** `#define new DEBUG_NEW`
- [L33–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L33-L34) **preproc_def** `#define IDC_ZOOMIN 101`
- [L34–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L34-L35) **preproc_def** `#define IDC_ZOOMOUT 102`
- [L35–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L35-L36) **preproc_def** `#define IDC_RESETSIZE 103`
- [L36–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L36-L37) **preproc_def** `#define IDC_FITIMAGE 104`
- [L44–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L44-L52) **declaration** `static LAYOUT_INFO g_arrPreviewLayout[] = { LAYOUT_INFO(IDC_SPLITTER, ALIGN_LEFT, ALIGN_TOP, ALIGN_RIGHT, ALIGN_BOTTOM), LAYOUT_INFO(IDC_FILEFORMAT_FRAME, ALIGN_LEFT, ALIGN_BOTTOM, ALIGN_LEFT, ALIGN_BOTTOM), LAYOUT_INFO(IDC_TEXTVIEW, ALIGN_LEFT, ALIGN_BOTTOM, ALIGN_LEFT, ALIGN_BOTTOM), LAYOUT_INFO(IDC_HEXVIEW, ALIGN_LEFT, ALIGN_BOTTOM, ALIGN_LEFT, ALIGN_BOTTOM), LAYOUT_INFO(IDCANCEL, ALIGN_RIGHT, ALIGN_BOTTOM, ALIGN_RIGHT, ALIGN_BOTTOM), LAYOUT_INFO(IDC_IMAGE_COMMANDS, ALIGN_LEFT, ALIGN_BOTTOM, ALIGN_LEFT, ALIGN_BOTTOM) };`
- [L55–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L55-L63) **enum_specifier** `FILE_LIST_COLUMN_ID`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L58) **enumerator** `CID_FILE_NAME`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L60) **enumerator** `CID_FILE_TYPE`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L62) **enumerator** `CID_FILE_SIZE`
- [L66–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L66-L75) **struct_specifier** `FILE_ITEM_INFO`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L69) **field_declaration** `DWORD dwFileSize;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L73) **field_declaration** `TCHAR szFileName[0];`
- [L78–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L78-L88) **enum_specifier** `FILE_VIEW_TYPE`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L81) **enumerator** `FVT_NONE`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L83) **enumerator** `FVT_TEXTVIEW`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L85) **enumerator** `FVT_HEXVIEW`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L87) **enumerator** `FVT_IMAGEVIEW`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L91) **declaration** `static CLayoutManager g_LayoutMgr;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L93) **declaration** `static CSplitter g_Splitter(CSplitter::SD_VERTICAL, true);`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L95) **declaration** `static CListViewOrder g_FilesListOrder;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L97) **declaration** `static CTextView g_TextView;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L99) **declaration** `static CHexView g_HexView;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L101) **declaration** `static CImageView g_ImageView;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L103) **declaration** `static FILE_VIEW_TYPE g_eFileViewType = FVT_NONE;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L105) **declaration** `static HANDLE g_hFile = INVALID_HANDLE_VALUE;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L107) **declaration** `static HBITMAP g_hBitmap = NULL;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L109) **declaration** `static BOOL g_bTextFile = FALSE;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L111) **declaration** `static TEXT_ENCODING g_eEncoding = TXTENC_ANSI;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L113) **declaration** `static DWORD g_dwSignatureSize = 0;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L115) **declaration** `static HIMAGELIST g_hImageList = NULL;`
- [L117–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L117-L123) **declaration** `static const TBBUTTON g_arrButtons[] = { { 0, IDC_ZOOMIN, TBSTATE_ENABLED, BTNS_BUTTON }, { 1, IDC_ZOOMOUT, TBSTATE_ENABLED, BTNS_BUTTON }, { 2, IDC_RESETSIZE, TBSTATE_ENABLED, BTNS_BUTTON }, { 3, IDC_FITIMAGE, TBSTATE_ENABLED, BTNS_BUTTON } };`

## Conditional compilation and directives
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L29) `#ifdef _DEBUG`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L30) `#define new DEBUG_NEW`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L31) `#endif`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L33) `#define IDC_ZOOMIN 101`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L34) `#define IDC_ZOOMOUT 102`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L35) `#define IDC_RESETSIZE 103`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L36) `#define IDC_FITIMAGE 104`

## Function list
- [L130–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L130-L142) `static void ShowFileFormatOptions(HWND hwnd, BOOL bShow)` → [`ShowFileFormatOptions`](../../symbols/18.md#sym-1807cc62f0d68e226a964dba1d4e0d0ccc40d719)
- [L149–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L149-L154) `static void ShowImageCommands(HWND hwnd, BOOL bShow)` → [`ShowImageCommands`](../../symbols/f2.md#sym-f2a5abc460829dfa494f64f2d61fe2000d145508)
- [L160–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L160-L167) `static void SetTextView(HWND hwnd)` → [`SetTextView`](../../symbols/56.md#sym-5669b0951f52c7fbe2381b3e3e863fb1c48573d4)
- [L173–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L173-L180) `static void SetHexView(HWND hwnd)` → [`SetHexView`](../../symbols/69.md#sym-692d29cf4ba31396f4d4bf57bd564d180a81d43d)
- [L186–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L186-L193) `static void SetImageView(HWND hwnd)` → [`SetImageView`](../../symbols/df.md#sym-dfee2e381e00e1f1a3f216ee734b8e757ba54e81)
- [L199–217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L199-L217) `static void CloseFileView(HWND hwnd)` → [`CloseFileView`](../../symbols/fb.md#sym-fb071ed543b13059c9ebf6031057391ffcefc588)
- [L222–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L222-L235) `static void CloseFileHandle(void)` → [`CloseFileHandle`](../../symbols/6d.md#sym-6d2dca935fb32ca059dc62b7895ce2b0112b2f99)
- [L241–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L241-L245) `inline static void CloseViewPane(HWND hwnd)` → [`CloseViewPane`](../../symbols/aa.md#sym-aa68ed85f5092527ac849560281b0bc511db7915)
- [L254–290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L254-L290) `static void PreviewDlg_OnCommand(HWND hwnd, int id, HWND hwndCtl, UINT codeNotify)` → [`PreviewDlg_OnCommand`](../../symbols/f2.md#sym-f24946e367562d460a8ca56784ee2716a0bb42f8)
- [L299–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L299-L303) `static void PreviewDlg_OnSize(HWND hwnd, UINT state, int cx, int cy)` → [`PreviewDlg_OnSize`](../../symbols/dd.md#sym-dd2e99cb65cf0da2e21e86ddc4a351831a32aa45)
- [L310–314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L310-L314) `static void PreviewDlg_OnGetMinMaxInfo(HWND hwnd, PMINMAXINFO pMinMaxInfo)` → [`PreviewDlg_OnGetMinMaxInfo`](../../symbols/6b.md#sym-6b9be0c9578df22f246110a07b7f69c06e43052f)
- [L321–375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L321-L375) `static void AddFileItem(HWND hwndFileList, PCTSTR pszFilePath)` → [`AddFileItem`](../../symbols/33.md#sym-33897d094945792de50105116ed15443aa2dc9b0)
- [L384–391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L384-L391) `static int CALLBACK FileSizeCompareFunc(LPARAM lParam1, LPARAM lParam2, LPARAM lParamSort)` → [`FileSizeCompareFunc`](../../symbols/a5.md#sym-a5b7a0fdd909e57bcbbd092d42c0023685fef99e)
- [L399–414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L399-L414) `static BOOL OpenImageFile(HWND hwnd, PCTSTR pszFileName)` → [`OpenImageFile`](../../symbols/17.md#sym-17501fa6be7b12f6fae026c8812f02f6977a1618)
- [L422–445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L422-L445) `static BOOL OpenRegularFile(HWND hwnd, PCTSTR pszFileName)` → [`OpenRegularFile`](../../symbols/dd.md#sym-dd0ca4b2d6345de025ef7c7860720c4c8199e11d)
- [L453–535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L453-L535) `static LRESULT PreviewDlg_OnNotify(HWND hwnd, int idCtrl, LPNMHDR pnmh)` → [`PreviewDlg_OnNotify`](../../symbols/f1.md#sym-f1d62f1da1ccb05ee8190a05d3713f72103fa9cc)
- [L544–640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L544-L640) `static BOOL PreviewDlg_OnInitDialog(HWND hwnd, HWND hwndFocus, LPARAM lParam)` → [`PreviewDlg_OnInitDialog`](../../symbols/cd.md#sym-cd12b9d4a9fe415d7fa776b51cd2a7e1f5a0bd48)
- [L646–664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L646-L664) `static void PreviewDlg_OnDestroy(HWND hwnd)` → [`PreviewDlg_OnDestroy`](../../symbols/fc.md#sym-fc1bc5f4f6a1ac2b03f380f104f80e97f9a0c2c0)
- [L674–686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L674-L686) `INT_PTR CALLBACK PreviewDlgProc(HWND hwndDlg, UINT uMsg, WPARAM wParam, LPARAM lParam)` → [`PreviewDlgProc`](../../symbols/df.md#sym-dfc4da40cef3b286a5cc5fd4307a5a38f20cd8e7)

### ShowFileFormatOptions — [L130–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L130-L142)

`static void ShowFileFormatOptions(HWND hwnd, BOOL bShow)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L132) **conditional_expression** `bShow ? SW_SHOWNA : SW_HIDE`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L132) **init_declarator** `nCmdShow = bShow ? SW_SHOWNA : SW_HIDE`
- [L133–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L133-L136) **init_declarator** `arrFileFormatItems[] = { IDC_TEXTVIEW, IDC_HEXVIEW, IDC_FILEFORMAT_FRAME }`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L137) **binary_expression** `nFileFormatItem < countof(arrFileFormatItems)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L137) **call_expression** `countof(arrFileFormatItems)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L137) **for_statement** `for (int nFileFormatItem = 0; nFileFormatItem < countof(arrFileFormatItems); ++nFileFormatItem)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L137) **init_declarator** `nFileFormatItem = 0`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L137) **update_expression** `++nFileFormatItem`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L139) **call_expression** `GetDlgItem(hwnd, arrFileFormatItems[nFileFormatItem])`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L139) **init_declarator** `hwndCtl = GetDlgItem(hwnd, arrFileFormatItems[nFileFormatItem])`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L140) **call_expression** `ShowWindow(hwndCtl, nCmdShow)`

### ShowImageCommands — [L149–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L149-L154)

`static void ShowImageCommands(HWND hwnd, BOOL bShow)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L151) **call_expression** `GetDlgItem(hwnd, IDC_IMAGE_COMMANDS)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L151) **init_declarator** `hwndCtl = GetDlgItem(hwnd, IDC_IMAGE_COMMANDS)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L152) **conditional_expression** `bShow ? SW_SHOWNA : SW_HIDE`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L152) **init_declarator** `nCmdShow = bShow ? SW_SHOWNA : SW_HIDE`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L153) **call_expression** `ShowWindow(hwndCtl, nCmdShow)`

### SetTextView — [L160–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L160-L167)

`static void SetTextView(HWND hwnd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L162) **binary_expression** `g_hFile != INVALID_HANDLE_VALUE`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L162) **call_expression** `_ASSERTE(g_hFile != INVALID_HANDLE_VALUE)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L163) **assignment_expression** `g_eFileViewType = FVT_TEXTVIEW`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L164) **call_expression** `GetDlgItem(hwnd, IDC_FILEVIEW)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L164) **init_declarator** `hwndFileView = GetDlgItem(hwnd, IDC_FILEVIEW)`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L165) **call_expression** `g_TextView.Attach(hwndFileView)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L166) **call_expression** `g_TextView.SetFile(g_hFile, g_eEncoding, g_dwSignatureSize)`

### SetHexView — [L173–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L173-L180)

`static void SetHexView(HWND hwnd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L175) **binary_expression** `g_hFile != INVALID_HANDLE_VALUE`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L175) **call_expression** `_ASSERTE(g_hFile != INVALID_HANDLE_VALUE)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L176) **assignment_expression** `g_eFileViewType = FVT_HEXVIEW`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L177) **call_expression** `GetDlgItem(hwnd, IDC_FILEVIEW)`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L177) **init_declarator** `hwndFileView = GetDlgItem(hwnd, IDC_FILEVIEW)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L178) **call_expression** `g_HexView.Attach(hwndFileView)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L179) **call_expression** `g_HexView.SetFile(g_hFile)`

### SetImageView — [L186–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L186-L193)

`static void SetImageView(HWND hwnd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L188) **binary_expression** `g_hBitmap != INVALID_HANDLE_VALUE`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L188) **call_expression** `_ASSERTE(g_hBitmap != INVALID_HANDLE_VALUE)`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L189) **assignment_expression** `g_eFileViewType = FVT_IMAGEVIEW`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L190) **call_expression** `GetDlgItem(hwnd, IDC_FILEVIEW)`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L190) **init_declarator** `hwndFileView = GetDlgItem(hwnd, IDC_FILEVIEW)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L191) **call_expression** `g_ImageView.Attach(hwndFileView)`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L192) **call_expression** `g_ImageView.SetImage(g_hBitmap)`

### CloseFileView — [L199–217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L199-L217)

`static void CloseFileView(HWND hwnd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L201) **switch_statement** `switch (g_eFileViewType)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L203) **case_statement** `case FVT_TEXTVIEW`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L204) **call_expression** `ShowFileFormatOptions(hwnd, FALSE)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L205) **call_expression** `g_TextView.Detach()`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L206) **break_statement** `break;`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L207) **case_statement** `case FVT_HEXVIEW`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L208) **call_expression** `ShowFileFormatOptions(hwnd, FALSE)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L209) **call_expression** `g_HexView.Detach()`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L210) **break_statement** `break;`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L211) **case_statement** `case FVT_IMAGEVIEW`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L212) **call_expression** `ShowImageCommands(hwnd, FALSE)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L213) **call_expression** `g_ImageView.Detach()`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L214) **break_statement** `break;`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L216) **assignment_expression** `g_eFileViewType = FVT_NONE`

### CloseFileHandle — [L222–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L222-L235)

`static void CloseFileHandle(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L224) **binary_expression** `g_hBitmap != NULL`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L224) **if_statement** `if (g_hBitmap != NULL)`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L226) **call_expression** `DeleteBitmap(g_hBitmap)`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L227) **assignment_expression** `g_hBitmap = NULL`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L229) **binary_expression** `g_hFile != INVALID_HANDLE_VALUE`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L229) **if_statement** `if (g_hFile != INVALID_HANDLE_VALUE)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L231) **call_expression** `CloseHandle(g_hFile)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L232) **assignment_expression** `g_hFile = INVALID_HANDLE_VALUE`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L234) **assignment_expression** `g_dwSignatureSize = 0`

### CloseViewPane — [L241–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L241-L245)

`inline static void CloseViewPane(HWND hwnd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L243) **call_expression** `CloseFileView(hwnd)`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L244) **call_expression** `CloseFileHandle()`

### PreviewDlg_OnCommand — [L254–290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L254-L290)

`static void PreviewDlg_OnCommand(HWND hwnd, int id, HWND hwndCtl, UINT codeNotify)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L257) **switch_statement** `switch (id)`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L259) **case_statement** `case IDC_TEXTVIEW`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L260) **binary_expression** `g_eFileViewType == FVT_HEXVIEW`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L260) **if_statement** `if (g_eFileViewType == FVT_HEXVIEW)`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L262) **call_expression** `g_HexView.Detach()`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L263) **call_expression** `SetTextView(hwnd)`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L265) **break_statement** `break;`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L266) **case_statement** `case IDC_HEXVIEW`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L267) **binary_expression** `g_eFileViewType == FVT_TEXTVIEW`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L267) **if_statement** `if (g_eFileViewType == FVT_TEXTVIEW)`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L269) **call_expression** `g_TextView.Detach()`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L270) **call_expression** `SetHexView(hwnd)`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L272) **break_statement** `break;`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L273) **case_statement** `case IDC_FITIMAGE`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L274) **call_expression** `g_ImageView.FitImage()`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L275) **break_statement** `break;`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L276) **case_statement** `case IDC_RESETSIZE`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L277) **call_expression** `g_ImageView.ResetSize()`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L278) **break_statement** `break;`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L279) **case_statement** `case IDC_ZOOMIN`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L280) **call_expression** `g_ImageView.ZoomIn()`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L281) **break_statement** `break;`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L282) **case_statement** `case IDC_ZOOMOUT`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L283) **call_expression** `g_ImageView.ZoomOut()`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L284) **break_statement** `break;`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L285) **case_statement** `case IDOK`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L286) **case_statement** `case IDCANCEL`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L287) **call_expression** `EndDialog(hwnd, FALSE)`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L288) **break_statement** `break;`

### PreviewDlg_OnSize — [L299–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L299-L303)

`static void PreviewDlg_OnSize(HWND hwnd, UINT state, int cx, int cy)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L302) **call_expression** `g_LayoutMgr.ApplyLayout()`

### PreviewDlg_OnGetMinMaxInfo — [L310–314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L310-L314)

`static void PreviewDlg_OnGetMinMaxInfo(HWND hwnd, PMINMAXINFO pMinMaxInfo)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L313) **assignment_expression** `pMinMaxInfo->ptMinTrackSize = g_LayoutMgr.GetMinTrackSize()`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L313) **call_expression** `g_LayoutMgr.GetMinTrackSize()`

### AddFileItem — [L321–375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L321-L375)

`static void AddFileItem(HWND hwndFileList, PCTSTR pszFilePath)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L323) **call_expression** `ListView_GetItemCount(hwndFileList)`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L323) **init_declarator** `nItemPos = ListView_GetItemCount(hwndFileList)`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L326) **call_expression** `ZeroMemory(&sfi, sizeof(sfi))`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L326) **sizeof_expression** `sizeof(sfi)`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L327) **binary_expression** `SHGFI_SYSICONINDEX \| SHGFI_SMALLICON`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L327) **binary_expression** `SHGFI_SYSICONINDEX \| SHGFI_SMALLICON \| SHGFI_TYPENAME`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L327) **call_expression** `SHGetFileInfo(pszFilePath, 0, &sfi, sizeof(sfi), SHGFI_SYSICONINDEX \| SHGFI_SMALLICON \| SHGFI_TYPENAME)`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L327) **cast_expression** `(HIMAGELIST)SHGetFileInfo(pszFilePath, 0, &sfi, sizeof(sfi), SHGFI_SYSICONINDEX \| SHGFI_SMALLICON \| SHGFI_TYPENAME)`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L327) **init_declarator** `hFileImages = (HIMAGELIST)SHGetFileInfo(pszFilePath, 0, &sfi, sizeof(sfi), SHGFI_SYSICONINDEX \| SHGFI_SMALLICON \| SHGFI_TYPENAME)`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L327) **sizeof_expression** `sizeof(sfi)`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L328) **binary_expression** `nItemPos == 0`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L328) **if_statement** `if (nItemPos == 0)`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L330) **binary_expression** `(GetWindowLong(hwndFileList, GWL_STYLE) & LVS_SHAREIMAGELISTS) != 0`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L330) **binary_expression** `GetWindowLong(hwndFileList, GWL_STYLE) & LVS_SHAREIMAGELISTS`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L330) **call_expression** `GetWindowLong(hwndFileList, GWL_STYLE)`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L330) **call_expression** `_ASSERTE((GetWindowLong(hwndFileList, GWL_STYLE) & LVS_SHAREIMAGELISTS) != 0)`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L331) **call_expression** `ListView_SetImageList(hwndFileList, hFileImages, LVSIL_SMALL)`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L336) **call_expression** `FindFirstFile(pszFilePath, &FindData)`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L336) **init_declarator** `hFindFile = FindFirstFile(pszFilePath, &FindData)`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L338) **binary_expression** `hFindFile != INVALID_HANDLE_VALUE`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L338) **if_statement** `if (hFindFile != INVALID_HANDLE_VALUE)`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L340) **assignment_expression** `dwFileSize = FindData.nFileSizeLow`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L341) **binary_expression** `dwFileSize >= 1000000000`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L341) **if_statement** `if (dwFileSize >= 1000000000)`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L342) **binary_expression** `(dwFileSize % 1000000000) / 100000000`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L342) **binary_expression** `dwFileSize % 1000000000`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L342) **binary_expression** `dwFileSize / 1000000000`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L342) **call_expression** `_T("<string>")`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L342) **call_expression** `_stprintf_s(szFileSize, countof(szFileSize), _T("<string>"), dwFileSize / 1000000000, (dwFileSize % 1000000000) / 100000000)`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L342) **call_expression** `countof(szFileSize)`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L343) **binary_expression** `dwFileSize >= 1000000`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L343) **if_statement** `if (dwFileSize >= 1000000)`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L344) **binary_expression** `(dwFileSize % 1000000) / 100000`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L344) **binary_expression** `dwFileSize % 1000000`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L344) **binary_expression** `dwFileSize / 1000000`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L344) **call_expression** `_T("<string>")`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L344) **call_expression** `_stprintf_s(szFileSize, countof(szFileSize), _T("<string>"), dwFileSize / 1000000, (dwFileSize % 1000000) / 100000)`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L344) **call_expression** `countof(szFileSize)`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L345) **binary_expression** `dwFileSize >= 1000`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L345) **if_statement** `if (dwFileSize >= 1000)`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L346) **binary_expression** `(dwFileSize % 1000) / 100`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L346) **binary_expression** `dwFileSize % 1000`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L346) **binary_expression** `dwFileSize / 1000`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L346) **call_expression** `_T("<string>")`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L346) **call_expression** `_stprintf_s(szFileSize, countof(szFileSize), _T("<string>"), dwFileSize / 1000, (dwFileSize % 1000) / 100)`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L346) **call_expression** `countof(szFileSize)`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L348) **call_expression** `_T("<string>")`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L348) **call_expression** `_stprintf_s(szFileSize, countof(szFileSize), _T("<string>"), dwFileSize)`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L348) **call_expression** `countof(szFileSize)`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L349) **call_expression** `FindClose(hFindFile)`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L353) **assignment_expression** `*szFileSize = _T("<string>")`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L353) **call_expression** `_T("<string>")`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L354) **assignment_expression** `dwFileSize = 0`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L357) **binary_expression** `(DWORD)_tcslen(pszFilePath) + 1`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L357) **call_expression** `_tcslen(pszFilePath)`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L357) **cast_expression** `(DWORD)_tcslen(pszFilePath)`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L357) **init_declarator** `dwFilePathSize = (DWORD)_tcslen(pszFilePath) + 1`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L358) **binary_expression** `dwFilePathSize * sizeof(TCHAR)`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L358) **binary_expression** `sizeof(FILE_ITEM_INFO) + dwFilePathSize * sizeof(TCHAR)`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L358) **cast_expression** `(FILE_ITEM_INFO*)new BYTE[sizeof(FILE_ITEM_INFO) + dwFilePathSize * sizeof(TCHAR)]`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L358) **init_declarator** `* pFileItemInfo = (FILE_ITEM_INFO*)new BYTE[sizeof(FILE_ITEM_INFO) + dwFilePathSize * sizeof(TCHAR)]`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L358) **new_expression** `new BYTE[sizeof(FILE_ITEM_INFO) + dwFilePathSize * sizeof(TCHAR)]`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L358) **sizeof_expression** `sizeof(FILE_ITEM_INFO)`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L358) **sizeof_expression** `sizeof(TCHAR)`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L359) **binary_expression** `pFileItemInfo != NULL`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L359) **if_statement** `if (pFileItemInfo != NULL)`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L361) **assignment_expression** `pFileItemInfo->dwFileSize = dwFileSize`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L362) **call_expression** `_tcscpy_s(pFileItemInfo->szFileName, dwFilePathSize, pszFilePath)`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L366) **call_expression** `ZeroMemory(&lvi, sizeof(lvi))`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L366) **sizeof_expression** `sizeof(lvi)`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L367) **assignment_expression** `lvi.mask = LVIF_TEXT \| LVIF_IMAGE \| LVIF_PARAM`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L367) **binary_expression** `LVIF_TEXT \| LVIF_IMAGE`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L367) **binary_expression** `LVIF_TEXT \| LVIF_IMAGE \| LVIF_PARAM`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L368) **assignment_expression** `lvi.iItem = nItemPos`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L369) **assignment_expression** `lvi.pszText = PathFindFileName(pszFilePath)`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L369) **call_expression** `PathFindFileName(pszFilePath)`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L370) **assignment_expression** `lvi.iImage = sfi.iIcon`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L371) **assignment_expression** `lvi.lParam = (LPARAM)pFileItemInfo`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L371) **cast_expression** `(LPARAM)pFileItemInfo`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L372) **call_expression** `ListView_InsertItem(hwndFileList, &lvi)`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L373) **call_expression** `ListView_SetItemText(hwndFileList, nItemPos, CID_FILE_TYPE, sfi.szTypeName)`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L374) **call_expression** `ListView_SetItemText(hwndFileList, nItemPos, CID_FILE_SIZE, szFileSize)`

### FileSizeCompareFunc — [L384–391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L384-L391)

`static int CALLBACK FileSizeCompareFunc(LPARAM lParam1, LPARAM lParam2, LPARAM lParamSort)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L386) **cast_expression** `(LISTVIEW_SORT_PARAMS*)lParamSort`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L386) **init_declarator** `* pLVSortParams = (LISTVIEW_SORT_PARAMS*)lParamSort`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L387) **cast_expression** `(FILE_ITEM_INFO*)lParam1`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L387) **init_declarator** `* pFileItem1Info = (FILE_ITEM_INFO*)lParam1`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L388) **cast_expression** `(FILE_ITEM_INFO*)lParam2`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L388) **init_declarator** `* pFileItem2Info = (FILE_ITEM_INFO*)lParam2`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L389) **call_expression** `Comparator(pFileItem1Info->dwFileSize, pFileItem2Info->dwFileSize)`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L389) **init_declarator** `iResult = Comparator(pFileItem1Info->dwFileSize, pFileItem2Info->dwFileSize)`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L390) **conditional_expression** `pLVSortParams->bAscending ? iResult : -iResult`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L390) **return_statement** `return (pLVSortParams->bAscending ? iResult : -iResult);`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L390) **unary_expression** `-iResult`

### OpenImageFile — [L399–414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L399-L414)

`static BOOL OpenImageFile(HWND hwnd, PCTSTR pszFileName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L401) **binary_expression** `g_hBitmap == NULL`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L401) **call_expression** `_ASSERTE(g_hBitmap == NULL)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L402) **call_expression** `_T("<string>")`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L402) **init_declarator** `szBmpFileExt[] = _T("<string>")`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L403) **call_expression** `_tcslen(pszFileName)`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L403) **init_declarator** `nFileNameLength = _tcslen(pszFileName)`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L404) **binary_expression** `countof(szBmpFileExt) - 1`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L404) **call_expression** `countof(szBmpFileExt)`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L404) **init_declarator** `nBmpFileExtLength = countof(szBmpFileExt) - 1`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L405) **binary_expression** `_tcsicmp(pszFileName + nFileNameLength - nBmpFileExtLength, szBmpFileExt) == 0`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L405) **binary_expression** `nFileNameLength >= nBmpFileExtLength`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L405) **binary_expression** `nFileNameLength >= nBmpFileExtLength && _tcsicmp(pszFileName + nFileNameLength - nBmpFileExtLength, szBmpFileExt) == 0`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L405) **binary_expression** `pszFileName + nFileNameLength`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L405) **binary_expression** `pszFileName + nFileNameLength - nBmpFileExtLength`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L405) **call_expression** `_tcsicmp(pszFileName + nFileNameLength - nBmpFileExtLength, szBmpFileExt)`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L405) **if_statement** `if (nFileNameLength >= nBmpFileExtLength && _tcsicmp(pszFileName + nFileNameLength - nBmpFileExtLength, szBmpFileExt) == 0 && (g_hBitmap = (HBITMAP)LoadImage(NULL, pszFileName, IMAGE_BITMAP, 0, 0, LR_DEFAULTCOLOR \| LR_LOADFROMFILE)) != NULL)`
- [L405–406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L405-L406) **binary_expression** `nFileNameLength >= nBmpFileExtLength && _tcsicmp(pszFileName + nFileNameLength - nBmpFileExtLength, szBmpFileExt) == 0 && (g_hBitmap = (HBITMAP)LoadImage(NULL, pszFileName, IMAGE_BITMAP, 0, 0, LR_DEFAULTCOLOR \| LR_LOADFROMFILE)) != NULL`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L406) **assignment_expression** `g_hBitmap = (HBITMAP)LoadImage(NULL, pszFileName, IMAGE_BITMAP, 0, 0, LR_DEFAULTCOLOR \| LR_LOADFROMFILE)`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L406) **binary_expression** `(g_hBitmap = (HBITMAP)LoadImage(NULL, pszFileName, IMAGE_BITMAP, 0, 0, LR_DEFAULTCOLOR \| LR_LOADFROMFILE)) != NULL`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L406) **binary_expression** `LR_DEFAULTCOLOR \| LR_LOADFROMFILE`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L406) **call_expression** `LoadImage(NULL, pszFileName, IMAGE_BITMAP, 0, 0, LR_DEFAULTCOLOR \| LR_LOADFROMFILE)`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L406) **cast_expression** `(HBITMAP)LoadImage(NULL, pszFileName, IMAGE_BITMAP, 0, 0, LR_DEFAULTCOLOR \| LR_LOADFROMFILE)`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L408) **assignment_expression** `g_eFileViewType = FVT_IMAGEVIEW`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L409) **call_expression** `SetImageView(hwnd)`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L410) **call_expression** `ShowImageCommands(hwnd, TRUE)`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L411) **return_statement** `return TRUE;`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L413) **return_statement** `return FALSE;`

### OpenRegularFile — [L422–445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L422-L445)

`static BOOL OpenRegularFile(HWND hwnd, PCTSTR pszFileName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L424) **binary_expression** `g_hFile == INVALID_HANDLE_VALUE`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L424) **call_expression** `_ASSERTE(g_hFile == INVALID_HANDLE_VALUE)`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L425) **assignment_expression** `g_hFile = CreateFile(pszFileName, GENERIC_READ, FILE_SHARE_READ \| FILE_SHARE_WRITE, NULL, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, NULL)`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L425) **binary_expression** `FILE_SHARE_READ \| FILE_SHARE_WRITE`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L425) **call_expression** `CreateFile(pszFileName, GENERIC_READ, FILE_SHARE_READ \| FILE_SHARE_WRITE, NULL, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, NULL)`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L426) **binary_expression** `g_hFile != INVALID_HANDLE_VALUE`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L426) **if_statement** `if (g_hFile != INVALID_HANDLE_VALUE)`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L428) **assignment_expression** `g_dwSignatureSize = DetectFileFormat(pszFileName, g_hFile, g_bTextFile, g_eEncoding)`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L428) **call_expression** `DetectFileFormat(pszFileName, g_hFile, g_bTextFile, g_eEncoding)`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L430) **if_statement** `if (g_bTextFile)`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L432) **assignment_expression** `uCtrlID = IDC_TEXTVIEW`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L433) **call_expression** `SetTextView(hwnd)`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L437) **assignment_expression** `uCtrlID = IDC_HEXVIEW`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L438) **call_expression** `SetHexView(hwnd)`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L440) **call_expression** `CheckRadioButton(hwnd, IDC_TEXTVIEW, IDC_HEXVIEW, uCtrlID)`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L441) **call_expression** `ShowFileFormatOptions(hwnd, TRUE)`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L442) **return_statement** `return TRUE;`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L444) **return_statement** `return FALSE;`

### PreviewDlg_OnNotify — [L453–535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L453-L535)

`static LRESULT PreviewDlg_OnNotify(HWND hwnd, int idCtrl, LPNMHDR pnmh)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L455) **switch_statement** `switch (pnmh->code)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L457) **case_statement** `case LVN_ITEMCHANGED`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L459) **binary_expression** `idCtrl != IDC_FILESLIST`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L459) **if_statement** `if (idCtrl != IDC_FILESLIST)`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L460) **break_statement** `break;`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L461) **cast_expression** `(LPNMLISTVIEW)pnmh`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L461) **init_declarator** `pnmv = (LPNMLISTVIEW)pnmh`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L462) **binary_expression** `(pnmv->uNewState & LVIS_SELECTED) != (pnmv->uOldState & LVIS_SELECTED)`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L462) **binary_expression** `pnmv->uNewState & LVIS_SELECTED`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L462) **binary_expression** `pnmv->uOldState & LVIS_SELECTED`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L462) **if_statement** `if ((pnmv->uNewState & LVIS_SELECTED) != (pnmv->uOldState & LVIS_SELECTED))`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L464) **binary_expression** `pnmv->uNewState & LVIS_SELECTED`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L464) **if_statement** `if (pnmv->uNewState & LVIS_SELECTED)`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L466) **binary_expression** `g_hBitmap == NULL`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L466) **binary_expression** `g_hFile == INVALID_HANDLE_VALUE`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L466) **binary_expression** `g_hFile == INVALID_HANDLE_VALUE && g_hBitmap == NULL`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L466) **call_expression** `_ASSERTE(g_hFile == INVALID_HANDLE_VALUE && g_hBitmap == NULL)`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L467) **call_expression** `GetDlgItem(hwnd, IDC_FILESLIST)`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L467) **init_declarator** `hwndFileList = GetDlgItem(hwnd, IDC_FILESLIST)`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L469) **call_expression** `ZeroMemory(&lvi, sizeof(lvi))`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L469) **sizeof_expression** `sizeof(lvi)`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L470) **assignment_expression** `lvi.mask = LVIF_PARAM`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L471) **assignment_expression** `lvi.iItem = pnmv->iItem`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L472) **call_expression** `ListView_GetItem(hwndFileList, &lvi)`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L473) **cast_expression** `(FILE_ITEM_INFO*)lvi.lParam`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L473) **init_declarator** `* pFileItemInfo = (FILE_ITEM_INFO*)lvi.lParam`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L474) **binary_expression** `pFileItemInfo != NULL`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L474) **if_statement** `if (pFileItemInfo != NULL)`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L476) **init_declarator** `wait(true)`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L477) **call_expression** `OpenImageFile(hwnd, pFileItemInfo->szFileName)`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L477) **if_statement** `if (! OpenImageFile(hwnd, pFileItemInfo->szFileName))`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L477) **unary_expression** `! OpenImageFile(hwnd, pFileItemInfo->szFileName)`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L478) **call_expression** `OpenRegularFile(hwnd, pFileItemInfo->szFileName)`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L482) **call_expression** `CloseViewPane(hwnd)`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L485) **break_statement** `break;`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L486) **case_statement** `case LVN_COLUMNCLICK`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L488) **binary_expression** `idCtrl != IDC_FILESLIST`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L488) **if_statement** `if (idCtrl != IDC_FILESLIST)`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L489) **break_statement** `break;`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L490) **cast_expression** `(LPNMLISTVIEW)pnmh`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L490) **init_declarator** `pnmv = (LPNMLISTVIEW)pnmh`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L491) **call_expression** `GetDlgItem(hwnd, IDC_FILESLIST)`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L491) **init_declarator** `hwndFileList = GetDlgItem(hwnd, IDC_FILESLIST)`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L492) **call_expression** `g_FilesListOrder.ToggleSortParams(hwndFileList, pnmv->iSubItem)`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L494) **assignment_expression** `lvSortParams.hwndList = hwndFileList`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L495) **assignment_expression** `lvSortParams.iColumnNumber = pnmv->iSubItem`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L496) **assignment_expression** `lvSortParams.bAscending = g_FilesListOrder.GetSortOrder()`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L496) **call_expression** `g_FilesListOrder.GetSortOrder()`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L497) **switch_statement** `switch (pnmv->iSubItem)`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L499) **case_statement** `case CID_FILE_NAME`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L500) **case_statement** `case CID_FILE_TYPE`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L501) **assignment_expression** `lvSortParams.eCompareType = LISTVIEW_SORT_PARAMS::ICT_STRING`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L502) **binary_expression** `(LPARAM)&lvSortParams`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L502) **call_expression** `ListView_SortItemsEx(hwndFileList, &ListViewCompareFunc, (LPARAM)&lvSortParams)`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L503) **break_statement** `break;`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L504) **case_statement** `case CID_FILE_SIZE`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L505) **assignment_expression** `lvSortParams.eCompareType = LISTVIEW_SORT_PARAMS::ICT_INTEGER`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L506) **binary_expression** `(LPARAM)&lvSortParams`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L506) **call_expression** `ListView_SortItems(hwndFileList, &FileSizeCompareFunc, (LPARAM)&lvSortParams)`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L507) **break_statement** `break;`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L510) **break_statement** `break;`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L511) **case_statement** `case TTN_GETDISPINFO`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L513) **cast_expression** `(LPTOOLTIPTEXT)pnmh`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L513) **init_declarator** `ptt = (LPTOOLTIPTEXT)pnmh`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L514) **assignment_expression** `ptt->hinst = g_hInstance`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L515) **assignment_expression** `ptt->uFlags \|= TTF_DI_SETITEM`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L516) **switch_statement** `switch (ptt->hdr.idFrom)`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L518) **case_statement** `case IDC_ZOOMIN`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L519) **assignment_expression** `ptt->lpszText = MAKEINTRESOURCE(IDS_ZOOMIN)`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L519) **call_expression** `MAKEINTRESOURCE(IDS_ZOOMIN)`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L520) **break_statement** `break;`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L521) **case_statement** `case IDC_ZOOMOUT`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L522) **assignment_expression** `ptt->lpszText = MAKEINTRESOURCE(IDS_ZOOMOUT)`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L522) **call_expression** `MAKEINTRESOURCE(IDS_ZOOMOUT)`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L523) **break_statement** `break;`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L524) **case_statement** `case IDC_RESETSIZE`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L525) **assignment_expression** `ptt->lpszText = MAKEINTRESOURCE(IDS_RESETSIZE)`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L525) **call_expression** `MAKEINTRESOURCE(IDS_RESETSIZE)`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L526) **break_statement** `break;`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L527) **case_statement** `case IDC_FITIMAGE`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L528) **assignment_expression** `ptt->lpszText = MAKEINTRESOURCE(IDS_FITIMAGE)`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L528) **call_expression** `MAKEINTRESOURCE(IDS_FITIMAGE)`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L529) **break_statement** `break;`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L532) **break_statement** `break;`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L534) **return_statement** `return FALSE;`

### PreviewDlg_OnInitDialog — [L544–640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L544-L640)

`static BOOL PreviewDlg_OnInitDialog(HWND hwnd, HWND hwndFocus, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L548) **binary_expression** `g_pResManager != NULL`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L548) **call_expression** `_ASSERTE(g_pResManager != NULL)`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L549) **if_statement** `if (g_pResManager->m_hBigAppIcon)`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L550) **call_expression** `SendMessage(hwnd, WM_SETICON, ICON_BIG, (LPARAM)g_pResManager->m_hBigAppIcon)`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L550) **cast_expression** `(LPARAM)g_pResManager->m_hBigAppIcon`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L551) **if_statement** `if (g_pResManager->m_hSmallAppIcon)`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L552) **call_expression** `SendMessage(hwnd, WM_SETICON, ICON_SMALL, (LPARAM)g_pResManager->m_hSmallAppIcon)`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L552) **cast_expression** `(LPARAM)g_pResManager->m_hSmallAppIcon`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L553) **call_expression** `CenterWindow(hwnd, GetParent(hwnd))`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L553) **call_expression** `GetParent(hwnd)`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L555) **assignment_expression** `g_hImageList = ImageList_LoadBitmap(g_hInstance, MAKEINTRESOURCE(IDB_IMAGETOOLBAR), 16, 0, RGB(0xC0, 0xC0, 0xC0))`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L555) **call_expression** `ImageList_LoadBitmap(g_hInstance, MAKEINTRESOURCE(IDB_IMAGETOOLBAR), 16, 0, RGB(0xC0, 0xC0, 0xC0))`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L555) **call_expression** `MAKEINTRESOURCE(IDB_IMAGETOOLBAR)`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L555) **call_expression** `RGB(0xC0, 0xC0, 0xC0)`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L556) **call_expression** `GetDlgItem(hwnd, IDC_IMAGE_COMMANDS)`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L556) **init_declarator** `hwndImgToolbar = GetDlgItem(hwnd, IDC_IMAGE_COMMANDS)`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L557) **call_expression** `GetWindowLong(hwndImgToolbar, GWL_STYLE)`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L557) **init_declarator** `lStyle = GetWindowLong(hwndImgToolbar, GWL_STYLE)`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L558) **binary_expression** `lStyle \| CCS_NODIVIDER`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L558) **binary_expression** `lStyle \| CCS_NODIVIDER \| CCS_NOPARENTALIGN`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L558) **binary_expression** `lStyle \| CCS_NODIVIDER \| CCS_NOPARENTALIGN \| CCS_NORESIZE`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L558) **binary_expression** `lStyle \| CCS_NODIVIDER \| CCS_NOPARENTALIGN \| CCS_NORESIZE \| TBSTYLE_FLAT`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L558) **binary_expression** `lStyle \| CCS_NODIVIDER \| CCS_NOPARENTALIGN \| CCS_NORESIZE \| TBSTYLE_FLAT \| TBSTYLE_TOOLTIPS`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L558) **call_expression** `SetWindowLong(hwndImgToolbar, GWL_STYLE, lStyle \| CCS_NODIVIDER \| CCS_NOPARENTALIGN \| CCS_NORESIZE \| TBSTYLE_FLAT \| TBSTYLE_TOOLTIPS)`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L559) **call_expression** `SendMessage(hwndImgToolbar, TB_SETIMAGELIST, 0, (LPARAM)g_hImageList)`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L559) **cast_expression** `(LPARAM)g_hImageList`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L560) **call_expression** `SendMessage(hwndImgToolbar, TB_ADDBUTTONS, countof(g_arrButtons), (LPARAM)g_arrButtons)`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L560) **call_expression** `countof(g_arrButtons)`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L560) **cast_expression** `(LPARAM)g_arrButtons`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L562) **call_expression** `GetDlgItem(hwnd, IDC_FILESLIST)`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L562) **init_declarator** `hwndFileList = GetDlgItem(hwnd, IDC_FILESLIST)`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L563) **binary_expression** `LVS_EX_FULLROWSELECT \| LVS_EX_LABELTIP`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L563) **call_expression** `ListView_SetExtendedListViewStyle(hwndFileList, LVS_EX_FULLROWSELECT \| LVS_EX_LABELTIP)`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L566) **call_expression** `GetClientRect(hwndFileList, &rcList)`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L567) **assignment_expression** `rcList.right -= GetSystemMetrics(SM_CXHSCROLL)`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L567) **call_expression** `GetSystemMetrics(SM_CXHSCROLL)`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L571) **call_expression** `ZeroMemory(&lvc, sizeof(lvc))`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L571) **sizeof_expression** `sizeof(lvc)`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L572) **assignment_expression** `lvc.mask = LVCF_TEXT \| LVCF_WIDTH`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L572) **binary_expression** `LVCF_TEXT \| LVCF_WIDTH`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L573) **assignment_expression** `lvc.pszText = szColumnTitle`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L575) **assignment_expression** `lvc.cx = rcList.right / 2`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L575) **binary_expression** `rcList.right / 2`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L576) **call_expression** `LoadString(g_hInstance, IDS_COLUMN_FILE, szColumnTitle, countof(szColumnTitle))`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L576) **call_expression** `countof(szColumnTitle)`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L577) **call_expression** `ListView_InsertColumn(hwndFileList, CID_FILE_NAME, &lvc)`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L579) **assignment_expression** `lvc.cx = rcList.right / 4`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L579) **binary_expression** `rcList.right / 4`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L580) **call_expression** `LoadString(g_hInstance, IDS_COLUMN_TYPE, szColumnTitle, countof(szColumnTitle))`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L580) **call_expression** `countof(szColumnTitle)`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L581) **call_expression** `ListView_InsertColumn(hwndFileList, CID_FILE_TYPE, &lvc)`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L583) **assignment_expression** `lvc.cx = rcList.right / 4`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L583) **binary_expression** `rcList.right / 4`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L584) **call_expression** `LoadString(g_hInstance, IDS_COLUMN_SIZE, szColumnTitle, countof(szColumnTitle))`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L584) **call_expression** `countof(szColumnTitle)`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L585) **call_expression** `ListView_InsertColumn(hwndFileList, CID_FILE_SIZE, &lvc)`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L587) **assignment_expression** `g_hFile = INVALID_HANDLE_VALUE`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L588) **assignment_expression** `g_hBitmap = NULL`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L589) **assignment_expression** `g_eFileViewType = FVT_NONE`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L591) **binary_expression** `g_dwFlags & BTF_DETAILEDMODE`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L591) **if_statement** `if (g_dwFlags & BTF_DETAILEDMODE)`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L594) **call_expression** `PathCombine(szFindFileTemplate, g_szInternalReportFolder, _T("<string>"))`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L594) **call_expression** `_T("<string>")`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L596) **call_expression** `FindFirstFile(szFindFileTemplate, &FindData)`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L596) **init_declarator** `hFindFile = FindFirstFile(szFindFileTemplate, &FindData)`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L597) **binary_expression** `hFindFile != INVALID_HANDLE_VALUE`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L597) **if_statement** `if (hFindFile != INVALID_HANDLE_VALUE)`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L599) **init_declarator** `bMore = TRUE`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L600) **while_statement** `while (bMore)`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L602) **binary_expression** `(FindData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY) == 0`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L602) **binary_expression** `FindData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L602) **if_statement** `if ((FindData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY) == 0)`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L605) **call_expression** `PathCombine(szFilePath, g_szInternalReportFolder, FindData.cFileName)`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L606) **call_expression** `AddFileItem(hwndFileList, szFilePath)`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L608) **assignment_expression** `bMore = FindNextFile(hFindFile, &FindData)`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L608) **call_expression** `FindNextFile(hFindFile, &FindData)`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L610) **call_expression** `FindClose(hFindFile)`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L614) **call_expression** `AddFileItem(hwndFileList, g_szInternalReportFilePath)`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L616) **call_expression** `g_arrLogLinks.GetCount()`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L616) **init_declarator** `nFileCount = g_arrLogLinks.GetCount()`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L617) **binary_expression** `nFilePos < nFileCount`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L617) **for_statement** `for (size_t nFilePos = 0; nFilePos < nFileCount; ++nFilePos)`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L617) **init_declarator** `nFilePos = 0`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L617) **update_expression** `++nFilePos`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L619) **init_declarator** `* pLogLink = g_arrLogLinks[nFilePos]`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L620) **binary_expression** `pLogLink != NULL`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L620) **call_expression** `_ASSERTE(pLogLink != NULL)`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L621) **call_expression** `pLogLink->GetLogFileName()`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L621) **init_declarator** `pszFilePath = pLogLink->GetLogFileName()`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L622) **call_expression** `AddFileItem(hwndFileList, pszFilePath)`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L625) **call_expression** `GetDlgItem(hwnd, IDC_SPLITTER)`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L625) **init_declarator** `hwndSplitter = GetDlgItem(hwnd, IDC_SPLITTER)`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L626) **call_expression** `g_Splitter.Attach(hwndSplitter)`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L628) **call_expression** `GetClientRect(hwndFileList, &rect)`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L630) **call_expression** `g_Splitter.SetSplitterPos(rect.bottom)`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L631) **call_expression** `g_Splitter.SetPanel(0, hwndFileList)`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L632) **call_expression** `GetDlgItem(hwnd, IDC_FILEVIEW)`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L632) **init_declarator** `hwndFileView = GetDlgItem(hwnd, IDC_FILEVIEW)`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L633) **call_expression** `g_Splitter.SetPanel(1, hwndFileView)`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L635) **call_expression** `countof(g_arrPreviewLayout)`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L635) **call_expression** `g_LayoutMgr.InitLayout(hwnd, g_arrPreviewLayout, countof(g_arrPreviewLayout))`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L638) **call_expression** `g_FilesListOrder.InitList(hwndFileList)`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L639) **return_statement** `return TRUE;`

### PreviewDlg_OnDestroy — [L646–664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L646-L664)

`static void PreviewDlg_OnDestroy(HWND hwnd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L648) **call_expression** `ImageList_Destroy(g_hImageList)`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L649) **assignment_expression** `g_hImageList = NULL`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L650) **call_expression** `GetDlgItem(hwnd, IDC_FILESLIST)`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L650) **init_declarator** `hwndFileList = GetDlgItem(hwnd, IDC_FILESLIST)`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L652) **call_expression** `ZeroMemory(&lvi, sizeof(lvi))`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L652) **sizeof_expression** `sizeof(lvi)`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L653) **assignment_expression** `lvi.mask = LVIF_PARAM`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L654) **call_expression** `ListView_GetItemCount(hwndFileList)`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L654) **init_declarator** `nNumItems = ListView_GetItemCount(hwndFileList)`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L655) **binary_expression** `nItemNum < nNumItems`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L655) **for_statement** `for (int nItemNum = 0; nItemNum < nNumItems; ++nItemNum)`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L655) **init_declarator** `nItemNum = 0`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L655) **update_expression** `++nItemNum`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L657) **assignment_expression** `lvi.iItem = nItemNum`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L658) **call_expression** `ListView_GetItem(hwndFileList, &lvi)`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L659) **cast_expression** `(FILE_ITEM_INFO*)lvi.lParam`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L659) **init_declarator** `* pFileItemInfo = (FILE_ITEM_INFO*)lvi.lParam`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L660) **delete_expression** `delete[] (PBYTE)pFileItemInfo`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L662) **call_expression** `CloseViewPane(hwnd)`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L663) **call_expression** `g_Splitter.Detach()`

### PreviewDlgProc — [L674–686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L674-L686)

`INT_PTR CALLBACK PreviewDlgProc(HWND hwndDlg, UINT uMsg, WPARAM wParam, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L676) **switch_statement** `switch (uMsg)`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L678) **call_expression** `HANDLE_MSG(hwndDlg, WM_INITDIALOG, PreviewDlg_OnInitDialog)`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L679) **call_expression** `HANDLE_MSG(hwndDlg, WM_COMMAND, PreviewDlg_OnCommand)`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L680) **call_expression** `HANDLE_MSG(hwndDlg, WM_SIZE, PreviewDlg_OnSize)`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L681) **call_expression** `HANDLE_MSG(hwndDlg, WM_GETMINMAXINFO, PreviewDlg_OnGetMinMaxInfo)`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L682) **call_expression** `HANDLE_MSG(hwndDlg, WM_DESTROY, PreviewDlg_OnDestroy)`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L683) **call_expression** `HANDLE_MSG(hwndDlg, WM_NOTIFY, PreviewDlg_OnNotify)`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L684) **case_statement** `default`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L684) **return_statement** `return FALSE;`

## Global, member initializer and inline expression evidence
- [L44–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L44-L52) **init_declarator** `g_arrPreviewLayout[] = { LAYOUT_INFO(IDC_SPLITTER, ALIGN_LEFT, ALIGN_TOP, ALIGN_RIGHT, ALIGN_BOTTOM), LAYOUT_INFO(IDC_FILEFORMAT_FRAME, ALIGN_LEFT, ALIGN_BOTTOM, ALIGN_LEFT, ALIGN_BOTTOM), LAYOUT_INFO(IDC_TEXTVIEW, ALIGN_LEFT, ALIGN_BOTTOM, ALIGN_LEFT, ALIGN_BOTTOM), LAYOUT_INFO(IDC_HEXVIEW, ALIGN_LEFT, ALIGN_BOTTOM, ALIGN_LEFT, ALIGN_BOTTOM), LAYOUT_INFO(IDCANCEL, ALIGN_RIGHT, ALIGN_BOTTOM, ALIGN_RIGHT, ALIGN_BOTTOM), LAYOUT_INFO(IDC_IMAGE_COMMANDS, ALIGN_LEFT, ALIGN_BOTTOM, ALIGN_LEFT, ALIGN_BOTTOM) }`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L46) **call_expression** `LAYOUT_INFO(IDC_SPLITTER, ALIGN_LEFT, ALIGN_TOP, ALIGN_RIGHT, ALIGN_BOTTOM)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L47) **call_expression** `LAYOUT_INFO(IDC_FILEFORMAT_FRAME, ALIGN_LEFT, ALIGN_BOTTOM, ALIGN_LEFT, ALIGN_BOTTOM)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L48) **call_expression** `LAYOUT_INFO(IDC_TEXTVIEW, ALIGN_LEFT, ALIGN_BOTTOM, ALIGN_LEFT, ALIGN_BOTTOM)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L49) **call_expression** `LAYOUT_INFO(IDC_HEXVIEW, ALIGN_LEFT, ALIGN_BOTTOM, ALIGN_LEFT, ALIGN_BOTTOM)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L50) **call_expression** `LAYOUT_INFO(IDCANCEL, ALIGN_RIGHT, ALIGN_BOTTOM, ALIGN_RIGHT, ALIGN_BOTTOM)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L51) **call_expression** `LAYOUT_INFO(IDC_IMAGE_COMMANDS, ALIGN_LEFT, ALIGN_BOTTOM, ALIGN_LEFT, ALIGN_BOTTOM)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L103) **init_declarator** `g_eFileViewType = FVT_NONE`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L105) **init_declarator** `g_hFile = INVALID_HANDLE_VALUE`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L107) **init_declarator** `g_hBitmap = NULL`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L109) **init_declarator** `g_bTextFile = FALSE`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L111) **init_declarator** `g_eEncoding = TXTENC_ANSI`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L113) **init_declarator** `g_dwSignatureSize = 0`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L115) **init_declarator** `g_hImageList = NULL`
- [L117–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L117-L123) **init_declarator** `g_arrButtons[] = { { 0, IDC_ZOOMIN, TBSTATE_ENABLED, BTNS_BUTTON }, { 1, IDC_ZOOMOUT, TBSTATE_ENABLED, BTNS_BUTTON }, { 2, IDC_RESETSIZE, TBSTATE_ENABLED, BTNS_BUTTON }, { 3, IDC_FITIMAGE, TBSTATE_ENABLED, BTNS_BUTTON } }`

## Call-name cross-reference candidates
- [`AddFileItem`](../../symbols/33.md#sym-33897d094945792de50105116ed15443aa2dc9b0): [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L606), [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L614), [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L622)
- [`ApplyLayout`](../../symbols/30.md#sym-3018de8515618dbfcfb106e0f5961bd6aeafb719): [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L302)
- [`Attach`](../../symbols/1a.md#sym-1afff0157ce3602cca97d4aee826ff3bb0a1d284): [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L165), [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L178), [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L191), [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L626)
- [`CenterWindow`](../../symbols/7a.md#sym-7a40059b37dc9ec31cee9e9e5d201b4e31f76e54): [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L553)
- [`CheckRadioButton`](../../symbols/c7.md#sym-c7b804334ce25bc712918bf2f404e58cc6071c5b): [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L440)
- [`CloseFileHandle`](../../symbols/6d.md#sym-6d2dca935fb32ca059dc62b7895ce2b0112b2f99): [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L244)
- [`CloseFileView`](../../symbols/fb.md#sym-fb071ed543b13059c9ebf6031057391ffcefc588): [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L243)
- [`CloseHandle`](../../symbols/7c.md#sym-7c376981e20d6d653e0df1db5c58fa5d8bb42c5c): [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L231)
- [`CloseViewPane`](../../symbols/aa.md#sym-aa68ed85f5092527ac849560281b0bc511db7915): [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L482), [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L662)
- [`Comparator`](../../symbols/bd.md#sym-bd5dc2ff43c21afc00e56a2f75cce397b8506026): [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L389)
- [`CreateFile`](../../symbols/8f.md#sym-8f40f57f9492b3e48f797cfcaf50c07df2a5569c): [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L425)
- [`DeleteBitmap`](../../symbols/d8.md#sym-d80d4186e1ee263006eabb83402c8e8b0dfadcf7): [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L226)
- [`Detach`](../../symbols/3a.md#sym-3a095fef14a405d511c23851e4cbef7c3d327c1e): [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L205), [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L209), [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L213), [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L262), [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L269), [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L663)
- [`DetectFileFormat`](../../symbols/f1.md#sym-f1061317ae8a7fc8a0528c4a462df9be34bde474): [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L428)
- [`EndDialog`](../../symbols/0a.md#sym-0adb058d311b2a6924980f625ef6d8b2ade635be): [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L287)
- [`FindClose`](../../symbols/11.md#sym-110bd17933a194eed4376717516b98b848b3b3ba): [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L349), [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L610)
- [`FindFirstFile`](../../symbols/66.md#sym-66319df8ae5175402b59d982469389b9ec669055): [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L336), [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L596)
- [`FindNextFile`](../../symbols/b6.md#sym-b6007b1f3b33b43d89e3f59b1b4a90997edf619e): [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L608)
- [`FitImage`](../../symbols/dc.md#sym-dc679814e907fca5cab70c13e32f6ee11c50b4c1): [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L274)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L566), [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L628)
- [`GetCount`](../../symbols/81.md#sym-815299f7f5ebb4caa67d646212dcf8f0612c1862): [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L616)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L139), [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L151), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L164), [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L177), [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L190), [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L467), [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L491), [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L556), [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L562), [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L625), [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L632), [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L650)
- [`GetLogFileName`](../../symbols/8f.md#sym-8f7acdfcd302c6b557af711407d7c093df179cd9): [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L621)
- [`GetMinTrackSize`](../../symbols/72.md#sym-7264a38f6fb43c5160eea662738bd13e47d5b37a): [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L313)
- [`GetParent`](../../symbols/7f.md#sym-7f3ad117787a4da60ab94bbb28a9a48439a095cf): [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L553)
- [`GetSortOrder`](../../symbols/68.md#sym-684e9c3e0e4052cef173628603cd7e2f011785dc): [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L496)
- [`GetSystemMetrics`](../../symbols/65.md#sym-65bc621d9277c6960c961a2cf0670eb4aa0592c6): [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L567)
- [`GetWindowLong`](../../symbols/5a.md#sym-5ada07b40b90c794e7ab5638a6859d763762fb66): [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L330), [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L557)
- [`HANDLE_MSG`](../../symbols/02.md#sym-02492e7b56e71f0ac4eb4e193fa3d648ac2ccf58): [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L678), [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L679), [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L680), [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L681), [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L682), [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L683)
- [`ImageList_Destroy`](../../symbols/d5.md#sym-d5442c51afddea16a044a0489335d0a8a32d05f1): [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L648)
- [`ImageList_LoadBitmap`](../../symbols/83.md#sym-8322c3ac522e8a035b01367c70e4a864e7b18744): [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L555)
- [`InitLayout`](../../symbols/81.md#sym-8113fbd6fbfdf955f955902de7a4f2ddc8e248e6): [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L635)
- [`InitList`](../../symbols/2c.md#sym-2c58fddc00ba8f7f103fed87f33ba22dd79f3fc3): [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L638)
- [`LAYOUT_INFO`](../../symbols/4c.md#sym-4c880214d06ec7fc70d174b7936499c40cf930c9): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L46), [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L47), [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L48), [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L49), [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L50), [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L51)
- [`ListView_GetItem`](../../symbols/5a.md#sym-5a19de07aa7ab85f969d7bfe7116e1ac8e8c05bf): [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L472), [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L658)
- [`ListView_GetItemCount`](../../symbols/0b.md#sym-0b5ea0b38076b104725a0fa68210616dc286a485): [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L323), [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L654)
- [`ListView_InsertColumn`](../../symbols/4d.md#sym-4d8ba2b548470c7694083a3ee0d2cedfca2b72f3): [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L577), [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L581), [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L585)
- [`ListView_InsertItem`](../../symbols/be.md#sym-be7621ff152ccfbb1c74b216b73432f0c89ed015): [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L372)
- [`ListView_SetExtendedListViewStyle`](../../symbols/93.md#sym-931461409d4be0bae1634021260e6f2a7ed95eca): [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L563)
- [`ListView_SetImageList`](../../symbols/a0.md#sym-a0b5ee3bd43a877096a644c4594bc6fe96e538d9): [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L331)
- [`ListView_SetItemText`](../../symbols/d6.md#sym-d67d08c2158cf2f2687a2e3fd311ada522b371a7): [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L373), [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L374)
- [`ListView_SortItems`](../../symbols/49.md#sym-49a48fe90af9d0eb329152b58db7c4c19da5bb30): [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L506)
- [`ListView_SortItemsEx`](../../symbols/a6.md#sym-a628630feccfb706504d6ac3cce241a18f2b940f): [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L502)
- [`LoadImage`](../../symbols/17.md#sym-170064944b680a2df4bf87726eab8e08afa3959d): [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L406)
- [`LoadString`](../../symbols/ee.md#sym-eebe82bd4a8e023fc8c2c235b6d9cb3a4d82ee4a): [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L576), [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L580), [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L584)
- [`MAKEINTRESOURCE`](../../symbols/cf.md#sym-cf79747fcd49307426393ba78c42e7570e3991e3): [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L519), [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L522), [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L525), [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L528), [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L555)
- [`OpenImageFile`](../../symbols/17.md#sym-17501fa6be7b12f6fae026c8812f02f6977a1618): [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L477)
- [`OpenRegularFile`](../../symbols/dd.md#sym-dd0ca4b2d6345de025ef7c7860720c4c8199e11d): [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L478)
- [`PathCombine`](../../symbols/37.md#sym-371d818be0953c31ee82ca9c27298340da8d0328): [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L594), [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L605)
- [`PathFindFileName`](../../symbols/7b.md#sym-7b29a793e916df7533d54d533a77d5db55f2612e): [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L369)
- [`RGB`](../../symbols/df.md#sym-df447551b3bb65ff6caf663b288904709cbe550e): [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L555)
- [`ResetSize`](../../symbols/48.md#sym-48f9d2273bd52fc24886115e995e6711021a58df): [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L277)
- [`SHGetFileInfo`](../../symbols/52.md#sym-5247ba738f78a715fef757150769bb704a884623): [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L327)
- [`SendMessage`](../../symbols/7b.md#sym-7bcd7833fed3310c039d1f33a5cf588529356d43): [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L550), [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L552), [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L559), [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L560)
- [`SetFile`](../../symbols/93.md#sym-939bd30a6d18937d6335da62b4068c69cf450445): [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L166), [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L179)
- [`SetHexView`](../../symbols/69.md#sym-692d29cf4ba31396f4d4bf57bd564d180a81d43d): [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L270), [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L438)
- [`SetImage`](../../symbols/a5.md#sym-a5ec5298a7044ede2bc0d1dd164f6399dc504363): [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L192)
- [`SetImageView`](../../symbols/df.md#sym-dfee2e381e00e1f1a3f216ee734b8e757ba54e81): [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L409)
- [`SetPanel`](../../symbols/04.md#sym-043a9d2872f5f25f5bb602b465b787edcc5fd0c7): [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L631), [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L633)
- [`SetSplitterPos`](../../symbols/e6.md#sym-e629571e38aa1fd0dd0c1d4e5e0e985e3cc15e55): [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L630)
- [`SetTextView`](../../symbols/56.md#sym-5669b0951f52c7fbe2381b3e3e863fb1c48573d4): [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L263), [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L433)
- [`SetWindowLong`](../../symbols/39.md#sym-3925a23c6bc3f89b80e9f8808ac3ba32b7da4e6a): [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L558)
- [`ShowFileFormatOptions`](../../symbols/18.md#sym-1807cc62f0d68e226a964dba1d4e0d0ccc40d719): [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L204), [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L208), [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L441)
- [`ShowImageCommands`](../../symbols/f2.md#sym-f2a5abc460829dfa494f64f2d61fe2000d145508): [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L212), [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L410)
- [`ShowWindow`](../../symbols/d5.md#sym-d56b1a05627f363e9a4631de31e5edeed95f8f7f): [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L140), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L153)
- [`ToggleSortParams`](../../symbols/c6.md#sym-c63d9b6c0a8350af0645e9826dd9fdce88b0e7b3): [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L492)
- [`ZeroMemory`](../../symbols/1a.md#sym-1aa7847a2fd567615e40141f048cbb08dc3f794f): [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L326), [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L366), [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L469), [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L571), [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L652)
- [`ZoomIn`](../../symbols/21.md#sym-21f70e28e58874a38e6e9e430a29657bc8cc20ef): [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L280)
- [`ZoomOut`](../../symbols/7b.md#sym-7b875873b3bdd8efdc960e6815746c66bb78123c): [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L283)
- [`_ASSERTE`](../../symbols/6a.md#sym-6ad00fc48b4947efa21f10cca3c49c9fdb7623ec): [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L162), [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L175), [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L188), [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L330), [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L401), [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L424), [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L466), [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L548), [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L620)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L342), [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L344), [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L346), [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L348), [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L353), [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L402), [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L594)
- [`_stprintf_s`](../../symbols/89.md#sym-89d7a2f9ab964719c42c4993439fb60abc4ba1a1): [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L342), [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L344), [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L346), [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L348)
- [`_tcscpy_s`](../../symbols/3b.md#sym-3b69d618f68f917e3cce2d70eb3415063d90b8ea): [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L362)
- [`_tcsicmp`](../../symbols/a7.md#sym-a76433e0f48f02a9bc75dc280d8221bd1011e14a): [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L405)
- [`_tcslen`](../../symbols/34.md#sym-34a2517e6dd24e3885de3a7ea3e52c73651e95ab): [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L357), [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L403)
- [`countof`](../../symbols/44.md#sym-440d8c135a6f66375169fba52f86402e194928f3): [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L137), [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L342), [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L344), [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L346), [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L348), [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L404), [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L560), [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L576), [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L580), [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L584), [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L635)

## Lexical fallback (review macro or parser coverage)
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L347) `else`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L351) `else`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L435) `else`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L481) `else`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L613) `else`

## Parser issue locations
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L384) ERROR
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L660) ERROR
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp#L674) ERROR
