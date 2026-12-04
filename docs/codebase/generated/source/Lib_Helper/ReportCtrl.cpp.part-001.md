# RanSource/Lib_Helper/ReportCtrl.cpp — part 1

[Back to file index](ReportCtrl.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h)
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L43) `ReportCtrl.h` — relative-exact: [RanSource/Lib_Helper/ReportCtrl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.h)
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L44) `afxtempl.h` — external/unresolved


## Types, fields, declarations, enumerators and macros
- [L47–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L47-L48) **preproc_def** `#define new DEBUG_NEW`
- [L51–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L51-L52) **preproc_def** `#define MUST_STYLE (WS_CHILD \| WS_VISIBLE \| WS_HSCROLL \| WS_VSCROLL \| LVS_REPORT)`
- [L52–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L52-L53) **preproc_def** `#define MUST_EX_STYLE (LVS_EX_FULLROWSELECT \| LVS_EX_SUBITEMIMAGES)`
- [L55–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L55-L56) **preproc_def** `#define MUST_NOT_STYLE (LVS_EDITLABELS \| LVS_ICON \| LVS_SMALLICON \| LVS_LIST \| LVS_NOSCROLL)`
- [L56–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L56-L57) **preproc_def** `#define MUST_NOT_EX_STYLE (0)`
- [L58–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L58-L64) **struct_specifier** `ROWINFO`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L60) **field_declaration** `DWORD dwData;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L61) **field_declaration** `DWORD dwStates;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L62) **field_declaration** `CArray<int, int> aImages;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L63) **field_declaration** `CStringArray aTexts;`
- [L69–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L69-L78) **class_specifier** `CItemData`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L73) **field_declaration** `void InsertColumn(int nColumn);`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L74) **field_declaration** `void DeleteColumn(int nColumn);`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L75) **field_declaration** `DWORD dwData;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L76) **field_declaration** `CArray<COLORREF, COLORREF> aTextColors;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L77) **field_declaration** `CArray<COLORREF, COLORREF> aBkColors;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L97) **declaration** `BOOL _IsDecNumber(const CString& str, double& f);`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L98) **declaration** `int _DecNumberCompare(double f1, double f2);`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L99) **declaration** `BOOL _IsHexNumber(const CString& str, DWORD& dw);`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L100) **declaration** `int _HexNumberCompare(DWORD dw1, DWORD dw2);`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L101) **declaration** `BOOL _IsDate(const CString& str, COleDateTime& date);`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L102) **declaration** `int _DateCompare(const COleDateTime& date1, const COleDateTime& date2);`


## Conditional compilation and directives
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L46) `#ifdef _DEBUG`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L47) `#define new DEBUG_NEW`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L48) `#endif`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L51) `#define MUST_STYLE (WS_CHILD \| WS_VISIBLE \| WS_HSCROLL \| WS_VSCROLL \| LVS_REPORT)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L52) `#define MUST_EX_STYLE (LVS_EX_FULLROWSELECT \| LVS_EX_SUBITEMIMAGES)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L55) `#define MUST_NOT_STYLE (LVS_EDITLABELS \| LVS_ICON \| LVS_SMALLICON \| LVS_LIST \| LVS_NOSCROLL)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L56) `#define MUST_NOT_EX_STYLE (0)`


## Function list
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L72) `CItemData()` → [`CItemData`](../../symbols/09.md#sym-0980fe44acba8a97e39cf128a7c270052e929cae)
- [L80–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L80-L84) `void CItemData::InsertColumn(int nColumn)` → [`InsertColumn`](../../symbols/8b.md#sym-8b19d709fba3df5ec2ba208bb9734b6e1a65e66b)
- [L86–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L86-L90) `void CItemData::DeleteColumn(int nColumn)` → [`DeleteColumn`](../../symbols/7a.md#sym-7ae014cf91cdeeb6dd385952a0b4a771f3682dfe)
- [L105–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L105-L113) `BOOL _ITEM_COMPARE_FUNCS::_IsDecNumber(const CString& str, double& f)` → [`_IsDecNumber`](../../symbols/aa.md#sym-aa04828a44ba43c982f9d5c6031629f79eca9587)
- [L115–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L115-L124) `int _ITEM_COMPARE_FUNCS::_DecNumberCompare(double f1, double f2)` → [`_DecNumberCompare`](../../symbols/32.md#sym-32bd789a00e3b771dad75e40ccb7ea6e25b29f17)
- [L126–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L126-L134) `BOOL _ITEM_COMPARE_FUNCS::_IsHexNumber(const CString& str, DWORD& dw)` → [`_IsHexNumber`](../../symbols/94.md#sym-94ee3c07534c4a2a7ae4c75a71b76499c9787dfe)
- [L136–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L136-L145) `int _ITEM_COMPARE_FUNCS::_HexNumberCompare(DWORD dw1, DWORD dw2)` → [`_HexNumberCompare`](../../symbols/8d.md#sym-8d9dab1721aa43ed97464ba7c1e71d54db32a23b)
- [L147–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L147-L150) `BOOL _ITEM_COMPARE_FUNCS::_IsDate(const CString& str, COleDateTime& date)` → [`_IsDate`](../../symbols/86.md#sym-862cdfe64559413da4259b85908457a4cba66f79)
- [L152–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L152-L161) `int _ITEM_COMPARE_FUNCS::_DateCompare(const COleDateTime& date1, const COleDateTime& date2)` → [`_DateCompare`](../../symbols/b4.md#sym-b4240fa7ba849db29ae940247121a74621e624ad)
- [L166–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L166-L178) `CReportCtrl::CReportCtrl(): m_pWndEdit(NULL)` → [`CReportCtrl`](../../symbols/00.md#sym-00c833bc8533cb51d2f37477e90cd0369c0f4c1b)
- [L180–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L180-L187) `CReportCtrl::~CReportCtrl()` → [`~CReportCtrl`](../../symbols/f7.md#sym-f71477880d7f1451a237a48e7a7c37ce6cf2a308)
- [L207–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L207-L228) `void CReportCtrl::OnCustomDraw(NMHDR* pNMHDR, LRESULT* pResult)` → [`OnCustomDraw`](../../symbols/70.md#sym-707274cef93877c862b46db3eba9081deef88d53)
- [L230–237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L230-L237) `void CReportCtrl::OnColumnclick(NMHDR* pNMHDR, LRESULT* pResult)` → [`OnColumnclick`](../../symbols/01.md#sym-01b53429be41763f20e351c124cebe30d85c6a06)
- [L239–243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L239-L243) `void CReportCtrl::OnLButtonDown(UINT nFlags, CPoint point)` → [`OnLButtonDown`](../../symbols/3e.md#sym-3eebe818e6401b6b5488490a3ab7ec5d1caaf94e)
- [L245–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L245-L249) `void CReportCtrl::OnLButtonDblClk(UINT nFlags, CPoint point)` → [`OnLButtonDblClk`](../../symbols/31.md#sym-31270fd5a4f03c0111a0e9e61829c634c85fffb8)
- [L251–255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L251-L255) `void CReportCtrl::OnMButtonDown(UINT nFlags, CPoint point)` → [`OnMButtonDown`](../../symbols/e6.md#sym-e6163fc714c4caaa197d21a51f2146bc8d00ead0)
- [L257–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L257-L261) `void CReportCtrl::OnMButtonDblClk(UINT nFlags, CPoint point)` → [`OnMButtonDblClk`](../../symbols/88.md#sym-88cc672b316a744bdda7a9203a1d8c664faf23bd)
- [L263–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L263-L267) `void CReportCtrl::OnRButtonDown(UINT nFlags, CPoint point)` → [`OnRButtonDown`](../../symbols/95.md#sym-951709e931fc957f726d1dd964d439a3b94e69e3)
- [L269–273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L269-L273) `void CReportCtrl::OnRButtonDblClk(UINT nFlags, CPoint point)` → [`OnRButtonDblClk`](../../symbols/24.md#sym-24fea34f76c3f431eecc27fe9a9556e8b2eb7453)
- [L275–286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L275-L286) `int CReportCtrl::OnCreate(LPCREATESTRUCT lpCreateStruct)` → [`OnCreate`](../../symbols/ad.md#sym-ade6c2484f5a2eeeaea5406fc65de147dc40ebb2)
- [L288–296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L288-L296) `void CReportCtrl::OnDestroy()` → [`OnDestroy`](../../symbols/9d.md#sym-9d34c39bf776e320711c925c3b5f2ad48e75d5fd)
- [L298–301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L298-L301) `BOOL CReportCtrl::_IsValidIndex(int nIndex) const` → [`_IsValidIndex`](../../symbols/05.md#sym-054a76d0faa1b222766cf8c1e3d7fc4b5470040b)
- [L304–331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L304-L331) `BOOL CReportCtrl::SetColumnHeader(const CString& strHeadings)` → [`SetColumnHeader`](../../symbols/f2.md#sym-f256b9d892a1464b2f703e884fc794ac6028e80e)
- [L333–341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L333-L341) `int CReportCtrl::InsertItem(int nIndex, LPCTSTR lpText)` → [`InsertItem`](../../symbols/6b.md#sym-6b72b1db634252a4f472f40937c9d35041457b76)
- [L343–352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L343-L352) `BOOL CReportCtrl::DeleteItem(int nItem, BOOL bSelectNextItem)` → [`DeleteItem`](../../symbols/4e.md#sym-4eea6da3360241d8e505acf39de4f2f3cb2761f5)
- [L354–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L354-L382) `int CReportCtrl::DeleteAllItems(DWORD dwStates)` → [`DeleteAllItems`](../../symbols/d2.md#sym-d2ac410276c2ac5600368d24a23ddafea87cbc13)
- [L384–410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L384-L410) `void CReportCtrl::SortItems(int nColumn, BOOL bAscending)` → [`SortItems`](../../symbols/ac.md#sym-ac3757f5d90ba3836679bfc4c83797c95328f543)
- [L412–417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L412-L417) `BOOL CReportCtrl::SetItemText(int nItem, int nSubItem, LPCTSTR lpText)` → [`SetItemText`](../../symbols/82.md#sym-8246c92a29dd234d1ddbaffac250518eb86438be)
- [L419–422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L419-L422) `int CReportCtrl::GetColumnCount() const` → [`GetColumnCount`](../../symbols/ac.md#sym-ace760ddaa00047992afe608b53cfad595e29d5a)
- [L424–432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L424-L432) `int CReportCtrl::InsertItem(const LVITEM *pItem)` → [`InsertItem`](../../symbols/6b.md#sym-6b72b1db634252a4f472f40937c9d35041457b76)
- [L434–442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L434-L442) `int CReportCtrl::InsertItem(int nItem, LPCTSTR lpItem, int nImage)` → [`InsertItem`](../../symbols/6b.md#sym-6b72b1db634252a4f472f40937c9d35041457b76)
- [L444–452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L444-L452) `int CReportCtrl::InsertItem(UINT nMask, int nItem, LPCTSTR lpItem, UINT nState, UINT nStateMask, int nImage, LPARAM lParam)` → [`InsertItem`](../../symbols/6b.md#sym-6b72b1db634252a4f472f40937c9d35041457b76)
- [L454–463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L454-L463) `void CReportCtrl::SetGridLines(BOOL bSet)` → [`SetGridLines`](../../symbols/2a.md#sym-2a9b6075fea33cc4b8078556b3dc9aac0e20ab9a)
- [L465–472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L465-L472) `int CReportCtrl::InsertColumn(int nCol, const LVCOLUMN *pColumn)` → [`InsertColumn`](../../symbols/8b.md#sym-8b19d709fba3df5ec2ba208bb9734b6e1a65e66b)
- [L474–481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L474-L481) `int CReportCtrl::InsertColumn(int nCol, LPCTSTR lpColumnHeading, int nFormat, int nWidth, int nSubItem)` → [`InsertColumn`](../../symbols/8b.md#sym-8b19d709fba3df5ec2ba208bb9734b6e1a65e66b)
- [L483–490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L483-L490) `BOOL CReportCtrl::DeleteColumn(int nCol)` → [`DeleteColumn`](../../symbols/7a.md#sym-7ae014cf91cdeeb6dd385952a0b4a771f3682dfe)
- [L492–508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L492-L508) `void CReportCtrl::SetCheckboxeStyle(int nStyle)` → [`SetCheckboxeStyle`](../../symbols/37.md#sym-3792501e47bd7521c5bba2d150c9f8b5c4036e1c)
- [L510–554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L510-L554) `int CReportCtrl::MoveTo(int nItem, int nNewPosition)` → [`MoveTo`](../../symbols/74.md#sym-745bfd1b152782554986288d877b04302f0294cf)
- [L556–559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L556-L559) `int CReportCtrl::MoveUp(int nItem, int nCount)` → [`MoveUp`](../../symbols/be.md#sym-beb14bfa7a5c9904ae21e665b8fe4e04ed315838)
- [L561–564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L561-L564) `BOOL CReportCtrl::MoveDown(int nItem, int nCount)` → [`MoveDown`](../../symbols/b3.md#sym-b3996a9f6b894ac1871c2b06bccd67e9124ed4dc)
- [L566–603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L566-L603) `BOOL CReportCtrl::SwapItems(int nItem1, int nItem2)` → [`SwapItems`](../../symbols/b2.md#sym-b234a2cfcc5662d42fe91b6571ba1fc5199bca4c)
- [L605–608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L605-L608) `int CReportCtrl::MoveToTop(int nItem)` → [`MoveToTop`](../../symbols/70.md#sym-70c4a97a66c75edb47cff197259a4f210ee1456b)
- [L610–613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L610-L613) `int CReportCtrl::MoveToBottom(int nItem)` → [`MoveToBottom`](../../symbols/cf.md#sym-cf8fb16100f79e5d455e916c8084f8d9b1dbe554)
- [L615–618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L615-L618) `BOOL CReportCtrl::SetItemText(int nItem, int nSubItem, TCHAR val)` → [`SetItemText`](../../symbols/82.md#sym-8246c92a29dd234d1ddbaffac250518eb86438be)
- [L620–623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L620-L623) `BOOL CReportCtrl::SetItemText(int nItem, int nSubItem, INT val)` → [`SetItemText`](../../symbols/82.md#sym-8246c92a29dd234d1ddbaffac250518eb86438be)
- [L625–628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L625-L628) `BOOL CReportCtrl::SetItemText(int nItem, int nSubItem, UINT val)` → [`SetItemText`](../../symbols/82.md#sym-8246c92a29dd234d1ddbaffac250518eb86438be)
- [L630–647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L630-L647) `BOOL CReportCtrl::SetItemText(int nItem, int nSubItem, DOUBLE val, int nPrecision)` → [`SetItemText`](../../symbols/82.md#sym-8246c92a29dd234d1ddbaffac250518eb86438be)
- [L649–652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L649-L652) `BOOL CReportCtrl::SetItemText(int nItem, int nSubItem, const COleDateTime &dateTime, DWORD dwFlags)` → [`SetItemText`](../../symbols/82.md#sym-8246c92a29dd234d1ddbaffac250518eb86438be)
- [L654–659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L654-L659) `BOOL CReportCtrl::SetItemText(int nItem, int nSubItem, LONG val)` → [`SetItemText`](../../symbols/82.md#sym-8246c92a29dd234d1ddbaffac250518eb86438be)
- [L661–666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L661-L666) `BOOL CReportCtrl::SetItemText(int nItem, int nSubItem, ULONG val)` → [`SetItemText`](../../symbols/82.md#sym-8246c92a29dd234d1ddbaffac250518eb86438be)
- [L668–673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L668-L673) `BOOL CReportCtrl::DeleteAllColumns()` → [`DeleteAllColumns`](../../symbols/cc.md#sym-cc9cf6fd42e7bd1b9aabbc79ea5e7a41c1c7cdf8)
- [L675–678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L675-L678) `LPCTSTR CReportCtrl::GetSortSeparator() const` → [`GetSortSeparator`](../../symbols/b9.md#sym-b9b9b7d8406531c41dd300114d54d2a9d9d43fd2)
- [L680–690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L680-L690) `void CReportCtrl::SetSortSeparator(LPCTSTR lpSortSeparator)` → [`SetSortSeparator`](../../symbols/9f.md#sym-9f4c2cf6eced817f16c4e62638ad6e4c2d9672b4)
- [L692–722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L692-L722) `int CReportCtrl::InsertItemEx(int nItem, LPCTSTR lpText, ...)` → [`InsertItemEx`](../../symbols/fd.md#sym-fd0d9d9bbb26c1d7be5a45b14df0eb8b19999ccf)
- [L724–729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L724-L729) `BOOL CReportCtrl::_IsEditVisible() const` → [`_IsEditVisible`](../../symbols/6f.md#sym-6f3b1684a5b4b93942a4e28eeff6b9a39398b456)
- [L731–736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L731-L736) `void CReportCtrl::SetEditable(BOOL bSet)` → [`SetEditable`](../../symbols/37.md#sym-37f7a14334b44412708594c27adb9d187ee575bf)
- [L738–741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L738-L741) `BOOL CReportCtrl::IsEditable() const` → [`IsEditable`](../../symbols/f5.md#sym-f5c055eebd6e9e3a240213e20e338b51022ab01e)
- [L743–773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L743-L773) `BOOL CReportCtrl::_ItemCheckMonitor(int nIndex, BOOL bBefore, BOOL bAfter, UINT nMsg)` → [`_ItemCheckMonitor`](../../symbols/ca.md#sym-ca3305291c2eaeef9c759f0173cc7d99a3040888)
- [L775–778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L775-L778) `int CReportCtrl::GetCheckboxStyle() const` → [`GetCheckboxStyle`](../../symbols/c7.md#sym-c77f7a7d98760d7ab91c90a7cc5a0c131af7a381)
- [L780–801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L780-L801) `void CReportCtrl::_StringSplit(const CString &str, CStringArray &arr, TCHAR chDelimitior)` → [`_StringSplit`](../../symbols/f0.md#sym-f081f42fe0e2320baf6fc349ed5fdad29bbeeca8)
- [L803–821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L803-L821) `BOOL CReportCtrl::SetSortable(BOOL bSet)` → [`SetSortable`](../../symbols/3d.md#sym-3d973cd93479e0a492a44e3adb01b0745f450c29)
- [L823–828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L823-L828) `DWORD CReportCtrl::SetExtendedStyle(DWORD dwNewStyle)` → [`SetExtendedStyle`](../../symbols/9e.md#sym-9e8a5f5bb0fdffb38954c4877212532a6b73cfad)
- [L830–836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L830-L836) `BOOL CReportCtrl::PreCreateWindow(CREATESTRUCT& cs)` → [`PreCreateWindow`](../../symbols/af.md#sym-af5b4cafabdbdf1b9a95d40325a6ba81518b48fe)
- [L838–901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L838-L901) `BOOL CReportCtrl::PreTranslateMessage(MSG* pMsg)` → [`PreTranslateMessage`](../../symbols/11.md#sym-11b14d96478cf8c98e881fc35a16b544f7f30746)
- [L903–906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L903-L906) `CEdit* CReportCtrl::GetEditControl()` → [`GetEditControl`](../../symbols/2d.md#sym-2d6e677b12e4bd47dd1ad8d4ee24e336363259e5)
- [L908–923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L908-L923) `BOOL CReportCtrl::Create(CWnd* pParentWnd, UINT nID, LPCRECT lpRect, DWORD dwStyle)` → [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064)
- [L925–935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L925-L935) `void CReportCtrl::PreSubclassWindow()` → [`PreSubclassWindow`](../../symbols/40.md#sym-40753c754d1d555e9c119999a586aead3fbf4d8b)
- [L937–944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L937-L944) `BOOL CReportCtrl::IsSortable() const` → [`IsSortable`](../../symbols/59.md#sym-59a439528f2cb0c2db1f0726e52d0af228daa5d7)
- [L946–949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L946-L949) `BOOL CReportCtrl::HasColumnHeader() const` → [`HasColumnHeader`](../../symbols/61.md#sym-61324beb4dfacea560107882d4ca92303bc7c695)
- [L951–960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L951-L960) `void CReportCtrl::ResizeToFitParent()` → [`ResizeToFitParent`](../../symbols/27.md#sym-27614f156664a789ad833d6a8d074a5b5cf30cf5)
- [L962–969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L962-L969) `BOOL CReportCtrl::ModifyStyleEx(DWORD dwRemove, DWORD dwAdd, UINT nFlags)` → [`ModifyStyleEx`](../../symbols/44.md#sym-44b5a1a7af274817f059f26ea3ea6ba29d94a5b8)
- [L971–978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L971-L978) `BOOL CReportCtrl::ModifyStyle(DWORD dwRemove, DWORD dwAdd, UINT nFlags)` → [`ModifyStyle`](../../symbols/2b.md#sym-2bfd231da7596d5b2206e412d3e696216e003b01)
- [L980–1024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L980-L1024) `void CReportCtrl::_MouseClkMonitor(UINT nMsg, UINT nFlags, CPoint point, BOOL bTriggerEdit)` → [`_MouseClkMonitor`](../../symbols/0e.md#sym-0e537153b7d3b146f586dc4e9f18d2f07928143c)
- [L1026–1029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1026-L1029) `BOOL CReportCtrl::SetItemImage(int nItem, int nSubItem, int nImageIndex)` → [`SetItemImage`](../../symbols/75.md#sym-75fdade6550e3412ae66658d79d42eeef2917c00)
- [L1031–1038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1031-L1038) `int CReportCtrl::GetItemImage(int nItem, int nSubItem) const` → [`GetItemImage`](../../symbols/d5.md#sym-d52a8a3af6ecc1abff473071fc4e355a5a70f4cb)
- [L1040–1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1040-L1043) `CImageList* CReportCtrl::SetImageList(CImageList *pImageList)` → [`SetImageList`](../../symbols/29.md#sym-29a5d8cd2ee7a5a4ab5f3695e5c4c0cee980ad1a)
- [L1045–1048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1045-L1048) `CImageList* CReportCtrl::GetImageList() const` → [`GetImageList`](../../symbols/3c.md#sym-3c094b47a5002437882a785fab6f833173556d97)
- [L1050–1055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1050-L1055) `CImageList* CReportCtrl::SetImageList(UINT nBitmapID, COLORREF crMask)` → [`SetImageList`](../../symbols/29.md#sym-29a5d8cd2ee7a5a4ab5f3695e5c4c0cee980ad1a)
- [L1057–1114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1057-L1114) `BOOL CReportCtrl::StartEdit(int nItem, int nSubItem)` → [`StartEdit`](../../symbols/84.md#sym-847627178f468c38ece502c9cf7fe1d561d1a9c0)
- [L1116–1135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1116-L1135) `BOOL CReportCtrl::EndEdit(BOOL bCommit)` → [`EndEdit`](../../symbols/a0.md#sym-a021ddffbefeeaf3ad0bcfb9a526dcb3b1b3688c)
- [L1137–1156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1137-L1156) `BOOL CReportCtrl::SetHeaderImage(int nColumn, int nImageIndex, BOOL bLeftSide)` → [`SetHeaderImage`](../../symbols/e2.md#sym-e2029eb1266c55a16f8f98cf7fc192f7dddb006c)
- [L1158–1161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1158-L1161) `int CReportCtrl::GetSortedColumn() const` → [`GetSortedColumn`](../../symbols/c3.md#sym-c355eac20600bffe08b84e961b1565c9f508af4b)
- [L1163–1166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1163-L1166) `BOOL CReportCtrl::IsSortAscending() const` → [`IsSortAscending`](../../symbols/56.md#sym-56eea28f280482069206596617ca86ec268fdc61)
- [L1168–1172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1168-L1172) `void CReportCtrl::_UnsetSortedColumn()` → [`_UnsetSortedColumn`](../../symbols/0c.md#sym-0c162fff4c2a04f4f8eecd125346923eb70b638c)
- [L1174–1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1174-L1196) `DWORD CReportCtrl::_GetHeaderTextFormat(int nColumn) const` → [`_GetHeaderTextFormat`](../../symbols/bf.md#sym-bfeaa6c1fdc13359cef900e98afb0c8c8b21e4f0)
- [L1198–1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1198-L1204) `int CReportCtrl::GetHeaderImage(int nColumn) const` → [`GetHeaderImage`](../../symbols/80.md#sym-80392f980b69c843122385573d30648b0df5b06d)
- [L1206–1209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1206-L1209) `CImageList* CReportCtrl::SetHeaderImageList(CImageList *pImageList)` → [`SetHeaderImageList`](../../symbols/9f.md#sym-9f9699bc7f9959f1a16b86ee02db4557b684ea56)
- [L1211–1215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1211-L1215) `CImageList* CReportCtrl::SetHeaderImageList(UINT nBitmapID, COLORREF crMask)` → [`SetHeaderImageList`](../../symbols/9f.md#sym-9f9699bc7f9959f1a16b86ee02db4557b684ea56)
- [L1217–1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1217-L1226) `BOOL CReportCtrl::ExamItemStates(int nItem, DWORD dwStates) const` → [`ExamItemStates`](../../symbols/bf.md#sym-bff285997798b9af4a352bb5740fb704c70d41a3)
- [L1228–1241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1228-L1241) `int CReportCtrl::GetItemCount(DWORD dwStates) const` → [`GetItemCount`](../../symbols/34.md#sym-3423b97e0dbcc554d5f46b2fb828d3df853701ef)
- [L1243–1253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1243-L1253) `int CReportCtrl::GetFirstItem(DWORD dwStates, int nStartAfter) const` → [`GetFirstItem`](../../symbols/45.md#sym-45dc0dc199cda20b8ecc40b7db598789d98d4448)
- [L1255–1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1255-L1265) `int CReportCtrl::GetLastItem(DWORD dwStates, int nStartBefore) const` → [`GetLastItem`](../../symbols/a0.md#sym-a08553a11e94167b5a509d155df4c4e2d9712421)
- [L1267–1280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1267-L1280) `void CReportCtrl::InvertItems(int nType)` → [`InvertItems`](../../symbols/9b.md#sym-9bcc6739754a1446b0f7458e2fa07b8b8ec7503f)
- [L1282–1302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1282-L1302) `DWORD CReportCtrl::GetItemStates(int nItem) const` → [`GetItemStates`](../../symbols/14.md#sym-1427a83189e3bd7e9506c5f2940a2208be263118)
- [L1304–1310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1304-L1310) `BOOL CReportCtrl::SetItemStates(int nItem, DWORD dwNewStates)` → [`SetItemStates`](../../symbols/1f.md#sym-1f4d288f60514e17d5bad5d4127b2202e719d1f5)
- [L1312–1332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1312-L1332) `int CReportCtrl::SetAllItemStates(DWORD dwOldStates, DWORD dwNewStates)` → [`SetAllItemStates`](../../symbols/20.md#sym-20827b2dc3de450a96c5c643bf920f2073ec1a65)
- [L1334–1349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1334-L1349) `void CReportCtrl::_EnsureSingleCheck(int nItem)` → [`_EnsureSingleCheck`](../../symbols/6b.md#sym-6b656016f3bcc7835047af82fc5b2c5c82c4c869)
- [L1351–1377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1351-L1377) `BOOL CReportCtrl::_SetItemStatesNoVerify(int nItem, DWORD dwNewStates)` → [`_SetItemStatesNoVerify`](../../symbols/03.md#sym-034e14d6c51c90cd9f81aea5b712ac16f2cf5f16)
- [L1379–1385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1379-L1385) `BOOL CReportCtrl::SetCheck(int nItem, BOOL bCheck)` → [`SetCheck`](../../symbols/84.md#sym-846df13270253e24823c230c4de171f3a82816cf)
- [L1387–1398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1387-L1398) `CString CReportCtrl::GetHeaderText(int nColumn) const` → [`GetHeaderText`](../../symbols/85.md#sym-85b12afe66ca9678bf9af1d68b5387c5d56ff0a5)
- [L1400–1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1400-L1422) `BOOL CReportCtrl::SetHeaderText(int nColumn, LPCTSTR lpText)` → [`SetHeaderText`](../../symbols/93.md#sym-9300742213660bb1f5c3375c69527e9db6d0618f)
- [L1424–1432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1424-L1432) `const CHeaderCtrl* CReportCtrl::GetHeaderCtrl() const` → [`GetHeaderCtrl`](../../symbols/c5.md#sym-c57e482b7d37599a8b51b6348d2a8f464f133fb9)
- [L1434–1442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1434-L1442) `void CReportCtrl::_FreeItemMemory(int nItem)` → [`_FreeItemMemory`](../../symbols/2b.md#sym-2b88d18665c864023fbb7f3683446a0ed56365d1)
- [L1444–1459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1444-L1459) `void CReportCtrl::_AllocItemMemory(int nItem)` → [`_AllocItemMemory`](../../symbols/65.md#sym-65197dcfde545b8aaa23aea595a80689c8260624)
- [L1461–1473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1461-L1473) `void CReportCtrl::_UpdateColumn(int nColumn, BOOL bInsert)` → [`_UpdateColumn`](../../symbols/e0.md#sym-e0e32d472855e052188254c640add0e8d1070795)
- [L1475–1482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1475-L1482) `BOOL CReportCtrl::SetItemData(int nItem, DWORD dwData)` → [`SetItemData`](../../symbols/69.md#sym-69c69d1f3d26576ea0963f84327b645f2c3ad0f6)
- [L1484–1488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1484-L1488) `DWORD CReportCtrl::GetItemData(int nItem) const` → [`GetItemData`](../../symbols/f1.md#sym-f1970c504b50d4c2e377449212482bec04b9c6a0)
- [L1490–1500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1490-L1500) `BOOL CReportCtrl::GetItem(LVITEM *pItem) const` → [`GetItem`](../../symbols/46.md#sym-4690905761195075f97442f0ff6760ce2a90fe99)
- [L1502–1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1502-L1519) `BOOL CReportCtrl::SetItem(const LVITEM *pItem)` → [`SetItem`](../../symbols/43.md#sym-4360565331dddd282ce202a2b8b71d587cf4f383)
- [L1521–1533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1521-L1533) `BOOL CReportCtrl::SetItem(int nItem, int nSubItem, UINT nMask, LPCTSTR lpszItem, int nImage, UINT nState, UINT nStateMask, LPARAM lParam)` → [`SetItem`](../../symbols/43.md#sym-4360565331dddd282ce202a2b8b71d587cf4f383)
- [L1535–1583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1535-L1583) `void CReportCtrl::SetItemTextColor(int nItem, int nSubItem, COLORREF color, BOOL bRedraw)` → [`SetItemTextColor`](../../symbols/6f.md#sym-6f8524fa6d5b6b49f16f4e3333c163e1853014d1)
- [L1585–1633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1585-L1633) `void CReportCtrl::SetItemBkColor(int nItem, int nSubItem, COLORREF color, BOOL bRedraw)` → [`SetItemBkColor`](../../symbols/0b.md#sym-0be32294887a35514592a0894f42bcc3d8a61651)
- [L1635–1642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1635-L1642) `COLORREF CReportCtrl::GetItemTextColor(int nItem, int nSubItem) const` → [`GetItemTextColor`](../../symbols/6a.md#sym-6a9732425b20ec3c9158bd9fda07b889130f820e)
- [L1644–1651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1644-L1651) `COLORREF CReportCtrl::GetItemBkColor(int nItem, int nSubItem) const` → [`GetItemBkColor`](../../symbols/6f.md#sym-6f5e39d9c299aabdecea2600c68a4b774fc7712e)
- [L1653–1696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1653-L1696) `BOOL CReportCtrl::_PartialSort(int nStart, int nEnd)` → [`_PartialSort`](../../symbols/e9.md#sym-e9b6b0eab1f595d5f69880ece70425bd208a937d)
- [L1698–1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1698-L1717) `int CReportCtrl::_CompareItems(int nItem1, int nItem2)` → [`_CompareItems`](../../symbols/b1.md#sym-b1b3a60a5de9b2f8ce0adcd69e27b5355ee04119)
- [L1719–1731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1719-L1731) `int CReportCtrl::_FindSeparator(int nStartAfter, int nColumn) const` → [`_FindSeparator`](../../symbols/a4.md#sym-a4e9a7fdb50b742609bb1c7469b7ba44aedfb90a)
- [L1733–1776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1733-L1776) `void CReportCtrl::_QuickSortRecursive(int* pArr, int nLow, int nHigh)` → [`_QuickSortRecursive`](../../symbols/07.md#sym-07b1fc1a047c6ad07c1b765a9a35ef528f1b333f)


### CItemData — [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L72)

`CItemData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L72) **assignment_expression** `dwData = 0`


### CItemData::InsertColumn — [L80–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L80-L84)

`void CItemData::InsertColumn(int nColumn)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L82) **call_expression** `::GetSysColor(COLOR_WINDOWTEXT)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L82) **call_expression** `aTextColors.InsertAt(nColumn, ::GetSysColor(COLOR_WINDOWTEXT))`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L83) **call_expression** `::GetSysColor(COLOR_WINDOW)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L83) **call_expression** `aBkColors.InsertAt(nColumn, ::GetSysColor(COLOR_WINDOW))`


### CItemData::DeleteColumn — [L86–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L86-L90)

`void CItemData::DeleteColumn(int nColumn)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L88) **call_expression** `aTextColors.RemoveAt(nColumn)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L89) **call_expression** `aBkColors.RemoveAt(nColumn)`


### _ITEM_COMPARE_FUNCS::_IsDecNumber — [L105–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L105-L113)

`BOOL _ITEM_COMPARE_FUNCS::_IsDecNumber(const CString& str, double& f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L107) **call_expression** `str.IsEmpty()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L107) **if_statement** `if (str.IsEmpty())`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L108) **return_statement** `return FALSE;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L111) **assignment_expression** `f = _tcstod(str, &p)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L111) **call_expression** `_tcstod(str, &p)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L112) **binary_expression** `*p == _T("<string>")`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L112) **binary_expression** `*p == _T("<string>") && p[1] == _T("<string>")`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L112) **binary_expression** `*p == _T("<string>") \|\| (*p == _T("<string>") && p[1] == _T("<string>"))`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L112) **binary_expression** `p[1] == _T("<string>")`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L112) **call_expression** `_T("<string>")`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L112) **return_statement** `return (*p == _T("<string>") \|\| (*p == _T("<string>") && p[1] == _T("<string>")));`


### _ITEM_COMPARE_FUNCS::_DecNumberCompare — [L115–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L115-L124)

`int _ITEM_COMPARE_FUNCS::_DecNumberCompare(double f1, double f2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L117) **binary_expression** `f1 < f2`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L117) **if_statement** `if(f1 < f2)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L118) **return_statement** `return -1;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L120) **binary_expression** `f1 > f2`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L120) **if_statement** `if(f1 > f2)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L121) **return_statement** `return 1;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L123) **return_statement** `return 0;`


### _ITEM_COMPARE_FUNCS::_IsHexNumber — [L126–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L126-L134)

`BOOL _ITEM_COMPARE_FUNCS::_IsHexNumber(const CString& str, DWORD& dw)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L128) **call_expression** `str.IsEmpty()`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L128) **if_statement** `if (str.IsEmpty())`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L129) **return_statement** `return FALSE;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L132) **assignment_expression** `dw = _tcstoul(str, &p, 16)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L132) **call_expression** `_tcstoul(str, &p, 16)`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L133) **binary_expression** `*p == _T("<string>")`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L133) **call_expression** `_T("<string>")`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L133) **return_statement** `return *p == _T("<string>");`


### _ITEM_COMPARE_FUNCS::_HexNumberCompare — [L136–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L136-L145)

`int _ITEM_COMPARE_FUNCS::_HexNumberCompare(DWORD dw1, DWORD dw2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L138) **binary_expression** `dw1 > dw2`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L138) **if_statement** `if (dw1 > dw2)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L139) **return_statement** `return 1;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L141) **binary_expression** `dw1 < dw2`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L141) **if_statement** `if (dw1 < dw2)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L142) **return_statement** `return -1;`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L144) **return_statement** `return 0;`


### _ITEM_COMPARE_FUNCS::_IsDate — [L147–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L147-L150)

`BOOL _ITEM_COMPARE_FUNCS::_IsDate(const CString& str, COleDateTime& date)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L149) **call_expression** `date.ParseDateTime(str)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L149) **return_statement** `return date.ParseDateTime(str);`


### _ITEM_COMPARE_FUNCS::_DateCompare — [L152–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L152-L161)

`int _ITEM_COMPARE_FUNCS::_DateCompare(const COleDateTime& date1, const COleDateTime& date2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L154) **binary_expression** `date1 < date2`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L154) **if_statement** `if (date1 < date2)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L155) **return_statement** `return -1;`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L157) **binary_expression** `date1 > date2`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L157) **if_statement** `if (date1 > date2)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L158) **return_statement** `return 1;`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L160) **return_statement** `return 0;`


### CReportCtrl::CReportCtrl — [L166–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L166-L178)

`CReportCtrl::CReportCtrl(): m_pWndEdit(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L168) **assignment_expression** `m_pWndEdit = new CEdit`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L168) **new_expression** `new CEdit`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L169) **binary_expression** `m_pWndEdit != NULL`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L169) **call_expression** `VERIFY(m_pWndEdit != NULL)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L170) **assignment_expression** `m_pszSeparator = NULL`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L171) **assignment_expression** `m_bAllowEdit = FALSE`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L172) **assignment_expression** `m_ptEditting.x = -1`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L173) **assignment_expression** `m_ptEditting.y = -1`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L174) **assignment_expression** `m_nChkStyle = RC_CHKBOX_NORMAL`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L175) **assignment_expression** `m_dwPrevEditFmt = ES_LEFT`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L176) **assignment_expression** `m_nSortCol = -1`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L177) **assignment_expression** `m_bSortAscending = TRUE`


### CReportCtrl::~CReportCtrl — [L180–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L180-L187)

`CReportCtrl::~CReportCtrl()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L182) **binary_expression** `m_pszSeparator != NULL`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L182) **if_statement** `if (m_pszSeparator != NULL)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L183) **delete_expression** `delete [] m_pszSeparator`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L185) **binary_expression** `m_pWndEdit != NULL`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L185) **if_statement** `if (m_pWndEdit != NULL)`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L186) **delete_expression** `delete m_pWndEdit`


### CReportCtrl::OnCustomDraw — [L207–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L207-L228)

`void CReportCtrl::OnCustomDraw(NMHDR* pNMHDR, LRESULT* pResult)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L209) **cast_expression** `(LPNMLVCUSTOMDRAW)pNMHDR`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L209) **init_declarator** `lplvcd = (LPNMLVCUSTOMDRAW)pNMHDR`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L211) **binary_expression** `lplvcd->nmcd.dwDrawStage == CDDS_PREPAINT`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L211) **if_statement** `if (lplvcd->nmcd.dwDrawStage == CDDS_PREPAINT)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L213) **assignment_expression** `*pResult = CDRF_NOTIFYITEMDRAW`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L215) **binary_expression** `lplvcd->nmcd.dwDrawStage == CDDS_ITEMPREPAINT`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L215) **if_statement** `if (lplvcd->nmcd.dwDrawStage == CDDS_ITEMPREPAINT)`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L217) **assignment_expression** `*pResult = CDRF_NOTIFYSUBITEMDRAW`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L219) **binary_expression** `CDDS_ITEMPREPAINT \| CDDS_SUBITEM`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L219) **binary_expression** `lplvcd->nmcd.dwDrawStage == (CDDS_ITEMPREPAINT \| CDDS_SUBITEM)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L219) **if_statement** `if (lplvcd->nmcd.dwDrawStage == (CDDS_ITEMPREPAINT \| CDDS_SUBITEM))`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L221) **call_expression** `CListCtrl::GetItemData(lplvcd->nmcd.dwItemSpec)`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L221) **cast_expression** `(CItemData*)(CListCtrl::GetItemData(lplvcd->nmcd.dwItemSpec))`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L221) **init_declarator** `* p = (CItemData*)(CListCtrl::GetItemData(lplvcd->nmcd.dwItemSpec))`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L222) **binary_expression** `p != NULL`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L222) **call_expression** `ASSERT(p != NULL)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L223) **binary_expression** `lplvcd->iSubItem < p->aTextColors.GetSize()`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L223) **binary_expression** `lplvcd->iSubItem >= 0`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L223) **binary_expression** `lplvcd->iSubItem >= 0 && lplvcd->iSubItem < p->aTextColors.GetSize()`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L223) **call_expression** `ASSERT(lplvcd->iSubItem >= 0 && lplvcd->iSubItem < p->aTextColors.GetSize())`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L223) **call_expression** `p->aTextColors.GetSize()`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L224) **assignment_expression** `lplvcd->clrText = p->aTextColors[lplvcd->iSubItem]`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L225) **assignment_expression** `lplvcd->clrTextBk = p->aBkColors[lplvcd->iSubItem]`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L226) **assignment_expression** `*pResult = CDRF_DODEFAULT`


### CReportCtrl::OnColumnclick — [L230–237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L230-L237)

`void CReportCtrl::OnColumnclick(NMHDR* pNMHDR, LRESULT* pResult)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L232) **cast_expression** `(NM_LISTVIEW*)pNMHDR`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L232) **init_declarator** `* pNMListView = (NM_LISTVIEW*)pNMHDR`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L234) **init_declarator** `COL = pNMListView->iSubItem`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L235) **binary_expression** `COL == m_nSortCol`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L235) **call_expression** `SortItems(COL, COL == m_nSortCol ? !m_bSortAscending : TRUE)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L235) **conditional_expression** `COL == m_nSortCol ? !m_bSortAscending : TRUE`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L235) **unary_expression** `!m_bSortAscending`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L236) **assignment_expression** `*pResult = 0`


### CReportCtrl::OnLButtonDown — [L239–243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L239-L243)

`void CReportCtrl::OnLButtonDown(UINT nFlags, CPoint point)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L242) **call_expression** `_MouseClkMonitor(WM_LBUTTONDOWN, nFlags, point, TRUE)`


### CReportCtrl::OnLButtonDblClk — [L245–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L245-L249)

`void CReportCtrl::OnLButtonDblClk(UINT nFlags, CPoint point)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L248) **call_expression** `_MouseClkMonitor(WM_LBUTTONDBLCLK, nFlags, point, TRUE)`


### CReportCtrl::OnMButtonDown — [L251–255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L251-L255)

`void CReportCtrl::OnMButtonDown(UINT nFlags, CPoint point)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L254) **call_expression** `_MouseClkMonitor(WM_MBUTTONDOWN, nFlags, point, FALSE)`


### CReportCtrl::OnMButtonDblClk — [L257–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L257-L261)

`void CReportCtrl::OnMButtonDblClk(UINT nFlags, CPoint point)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L260) **call_expression** `_MouseClkMonitor(WM_MBUTTONDBLCLK, nFlags, point, FALSE)`


### CReportCtrl::OnRButtonDown — [L263–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L263-L267)

`void CReportCtrl::OnRButtonDown(UINT nFlags, CPoint point)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L266) **call_expression** `_MouseClkMonitor(WM_RBUTTONDOWN, nFlags, point, FALSE)`


### CReportCtrl::OnRButtonDblClk — [L269–273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L269-L273)

`void CReportCtrl::OnRButtonDblClk(UINT nFlags, CPoint point)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L272) **call_expression** `_MouseClkMonitor(WM_RBUTTONDBLCLK, nFlags, point, FALSE)`


### CReportCtrl::OnCreate — [L275–286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L275-L286)

`int CReportCtrl::OnCreate(LPCREATESTRUCT lpCreateStruct)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L277) **assignment_expression** `lpCreateStruct->style &= ~MUST_NOT_STYLE`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L277) **unary_expression** `~MUST_NOT_STYLE`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L278) **assignment_expression** `lpCreateStruct->style \|= MUST_STYLE`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L279) **binary_expression** `CListCtrl::OnCreate(lpCreateStruct) == -1`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L279) **call_expression** `CListCtrl::OnCreate(lpCreateStruct)`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L279) **if_statement** `if (CListCtrl::OnCreate(lpCreateStruct) == -1)`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L280) **return_statement** `return -1;`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L283) **call_expression** `GetExtendedStyle()`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L283) **call_expression** `SetExtendedStyle(GetExtendedStyle())`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L284) **binary_expression** `GetHeaderCtrl() != NULL`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L284) **call_expression** `ASSERT(GetHeaderCtrl() != NULL)`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L284) **call_expression** `GetHeaderCtrl()`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L285) **return_statement** `return 0;`


### CReportCtrl::OnDestroy — [L288–296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L288-L296)

`void CReportCtrl::OnDestroy()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L290) **call_expression** `DeleteAllItems()`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L291) **call_expression** `m_pWndEdit->DestroyWindow()`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L292) **call_expression** `m_imgList.DeleteImageList()`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L293) **call_expression** `m_headerImgList.DeleteImageList()`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L294) **call_expression** `CListCtrl::OnDestroy()`


### CReportCtrl::_IsValidIndex — [L298–301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L298-L301)

`BOOL CReportCtrl::_IsValidIndex(int nIndex) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L300) **binary_expression** `nIndex < CListCtrl::GetItemCount()`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L300) **binary_expression** `nIndex >= 0`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L300) **binary_expression** `nIndex >= 0 && nIndex < CListCtrl::GetItemCount()`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L300) **call_expression** `CListCtrl::GetItemCount()`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L300) **return_statement** `return nIndex >= 0 && nIndex < CListCtrl::GetItemCount();`


### CReportCtrl::SetColumnHeader — [L304–331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L304-L331)

`BOOL CReportCtrl::SetColumnHeader(const CString& strHeadings)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L306) **call_expression** `DeleteAllItems()`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L307) **call_expression** `DeleteAllColumns()`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L308) **call_expression** `EndEdit(TRUE)`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L309) **init_declarator** `bInserted = FALSE`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L311) **call_expression** `_StringSplit(strHeadings, aLong, _T("<string>"))`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L311) **call_expression** `_T("<string>")`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L312) **binary_expression** `i < aLong.GetSize()`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L312) **call_expression** `aLong.GetSize()`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L312) **for_statement** `for (int i = 0; i < aLong.GetSize(); i++)`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L312) **init_declarator** `i = 0`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L312) **update_expression** `i++`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L314) **call_expression** `_StringSplit(aLong[i], aShort, _T("<string>"))`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L314) **call_expression** `_T("<string>")`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L315) **binary_expression** `aShort.GetSize() > 0`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L315) **call_expression** `aShort.GetSize()`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L315) **if_statement** `if (aShort.GetSize() > 0)`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L317) **binary_expression** `aShort.GetSize() > 1`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L317) **call_expression** `_ttoi(aShort[1])`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L317) **call_expression** `aShort.GetSize()`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L317) **conditional_expression** `aShort.GetSize() > 1 ? _ttoi(aShort[1]) : 100`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L317) **init_declarator** `WIDTH = aShort.GetSize() > 1 ? _ttoi(aShort[1]) : 100`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L318) **binary_expression** `aShort.GetSize() > 2`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L318) **call_expression** `_ttoi(aShort[2])`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L318) **call_expression** `aShort.GetSize()`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L318) **conditional_expression** `aShort.GetSize() > 2 ? _ttoi(aShort[2]) : 0`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L318) **init_declarator** `nFormat = aShort.GetSize() > 2 ? _ttoi(aShort[2]) : 0`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L320) **binary_expression** `nFormat == 1`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L320) **if_statement** `if (nFormat == 1)`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L321) **assignment_expression** `nFormat = LVCFMT_CENTER`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L322) **binary_expression** `nFormat == 2`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L322) **if_statement** `if (nFormat == 2)`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L323) **assignment_expression** `nFormat = LVCFMT_RIGHT`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L325) **assignment_expression** `nFormat = LVCFMT_LEFT`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L327) **assignment_expression** `bInserted \|= (InsertColumn(GetColumnCount(), aShort[0], nFormat, WIDTH) >= 0)`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L327) **binary_expression** `InsertColumn(GetColumnCount(), aShort[0], nFormat, WIDTH) >= 0`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L327) **call_expression** `GetColumnCount()`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L327) **call_expression** `InsertColumn(GetColumnCount(), aShort[0], nFormat, WIDTH)`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L330) **return_statement** `return bInserted;`


### CReportCtrl::InsertItem — [L333–341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L333-L341)

`int CReportCtrl::InsertItem(int nIndex, LPCTSTR lpText)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L335) **call_expression** `EndEdit(TRUE)`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L336) **call_expression** `_UnsetSortedColumn()`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L337) **call_expression** `CListCtrl::InsertItem(nIndex, lpText)`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L337) **init_declarator** `IDX = CListCtrl::InsertItem(nIndex, lpText)`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L338) **binary_expression** `IDX >= 0`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L338) **if_statement** `if (IDX >= 0)`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L339) **call_expression** `_AllocItemMemory(IDX)`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L340) **return_statement** `return IDX;`


### CReportCtrl::DeleteItem — [L343–352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L343-L352)

`BOOL CReportCtrl::DeleteItem(int nItem, BOOL bSelectNextItem)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L345) **binary_expression** `m_ptEditting.x != nItem`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L345) **call_expression** `EndEdit(m_ptEditting.x != nItem)`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L347) **if_statement** `if (bSelectNextItem)`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L348) **binary_expression** `nItem + 1`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L348) **call_expression** `SetItemStates(nItem + 1, RC_ITEM_SELECTED)`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L350) **call_expression** `_FreeItemMemory(nItem)`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L351) **call_expression** `CListCtrl::DeleteItem(nItem)`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L351) **return_statement** `return CListCtrl::DeleteItem(nItem);`


### CReportCtrl::DeleteAllItems — [L354–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L354-L382)

`int CReportCtrl::DeleteAllItems(DWORD dwStates)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L356) **call_expression** `EndEdit(FALSE)`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L357) **call_expression** `CListCtrl::GetItemCount()`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L357) **init_declarator** `nItemCount = CListCtrl::GetItemCount()`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L358) **binary_expression** `dwStates & RC_ITEM_ALL`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L358) **if_statement** `if (dwStates & RC_ITEM_ALL)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L360) **call_expression** `LockWindowUpdate()`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L361) **binary_expression** `i < nItemCount`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L361) **for_statement** `for (int i = 0; i < nItemCount; i++)`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L361) **init_declarator** `i = 0`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L361) **update_expression** `i++`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L362) **call_expression** `_FreeItemMemory(i)`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L363) **call_expression** `CListCtrl::DeleteAllItems()`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L364) **call_expression** `UnlockWindowUpdate()`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L365) **return_statement** `return nItemCount;`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L368) **init_declarator** `nDelCount = 0`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L369) **call_expression** `LockWindowUpdate()`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L371) **binary_expression** `i < nItemCount`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L371) **for_statement** `for (int i = 0; i < nItemCount; i++)`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L371) **init_declarator** `i = 0`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L371) **update_expression** `i++`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L373) **call_expression** `ExamItemStates(i, dwStates)`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L373) **if_statement** `if (ExamItemStates(i, dwStates))`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L375) **call_expression** `DeleteItem(i--)`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L375) **update_expression** `i--`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L376) **update_expression** `nItemCount--`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L377) **update_expression** `nDelCount++`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L380) **call_expression** `UnlockWindowUpdate()`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L381) **return_statement** `return nDelCount;`


### CReportCtrl::SortItems — [L384–410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L384-L410)

`void CReportCtrl::SortItems(int nColumn, BOOL bAscending)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L386) **call_expression** `EndEdit(TRUE)`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L387) **binary_expression** `nColumn < 0`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L387) **binary_expression** `nColumn < 0 \|\| nColumn >= GetColumnCount()`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L387) **binary_expression** `nColumn < 0 \|\| nColumn >= GetColumnCount() \|\| !IsSortable()`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L387) **binary_expression** `nColumn >= GetColumnCount()`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L387) **call_expression** `GetColumnCount()`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L387) **call_expression** `IsSortable()`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L387) **if_statement** `if (nColumn < 0 \|\| nColumn >= GetColumnCount() \|\| !IsSortable())`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L387) **unary_expression** `!IsSortable()`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L388) **return_statement** `return;`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L391) **assignment_expression** `m_nSortCol = nColumn`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L392) **assignment_expression** `m_bSortAscending = bAscending`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L394) **init_declarator** `bEnd = FALSE`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L395) **init_declarator** `nSep1 = -1`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L396) **call_expression** `_FindSeparator(-1, nColumn)`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L396) **init_declarator** `nSep2 = _FindSeparator(-1, nColumn)`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L397) **do_statement** `do`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L399) **binary_expression** `nSep2 < 0`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L399) **if_statement** `if (nSep2 < 0)`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L401) **assignment_expression** `nSep2 = GetItemCount()`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L401) **call_expression** `GetItemCount()`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L402) **assignment_expression** `bEnd = TRUE`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L404) **binary_expression** `nSep1 + 1`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L404) **binary_expression** `nSep2 - 1`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L404) **call_expression** `_PartialSort(nSep1 + 1, nSep2 - 1)`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L405) **assignment_expression** `nSep1 = _FindSeparator(nSep2 - 1, nColumn)`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L405) **binary_expression** `nSep2 - 1`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L405) **call_expression** `_FindSeparator(nSep2 - 1, nColumn)`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L406) **assignment_expression** `nSep2 = _FindSeparator(nSep1, nColumn)`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L406) **call_expression** `_FindSeparator(nSep1, nColumn)`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L407) **binary_expression** `!bEnd && nSep1 >= 0`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L407) **binary_expression** `nSep1 >= 0`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L407) **unary_expression** `!bEnd`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L409) **call_expression** `GetParent()`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L409) **call_expression** `GetParent()->SendMessage(WM_ITEM_SORTED, (WPARAM)m_nSortCol, (LPARAM)m_bSortAscending)`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L409) **cast_expression** `(LPARAM)m_bSortAscending`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L409) **cast_expression** `(WPARAM)m_nSortCol`


### CReportCtrl::SetItemText — [L412–417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L412-L417)

`BOOL CReportCtrl::SetItemText(int nItem, int nSubItem, LPCTSTR lpText)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L414) **call_expression** `EndEdit(TRUE)`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L415) **call_expression** `_UnsetSortedColumn()`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L416) **call_expression** `CListCtrl::SetItemText(nItem, nSubItem, lpText)`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L416) **return_statement** `return CListCtrl::SetItemText(nItem, nSubItem, lpText);`


### CReportCtrl::GetColumnCount — [L419–422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L419-L422)

`int CReportCtrl::GetColumnCount() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L421) **call_expression** `GetHeaderCtrl()`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L421) **call_expression** `GetHeaderCtrl()->GetItemCount()`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L421) **return_statement** `return GetHeaderCtrl()->GetItemCount();`


### CReportCtrl::InsertItem — [L424–432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L424-L432)

`int CReportCtrl::InsertItem(const LVITEM *pItem)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L426) **call_expression** `EndEdit(TRUE)`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L427) **call_expression** `_UnsetSortedColumn()`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L428) **call_expression** `CListCtrl::InsertItem(pItem)`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L428) **init_declarator** `IDX = CListCtrl::InsertItem(pItem)`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L429) **binary_expression** `IDX >= 0`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L429) **if_statement** `if (IDX >= 0)`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L430) **call_expression** `_AllocItemMemory(IDX)`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L431) **return_statement** `return IDX;`


### CReportCtrl::InsertItem — [L434–442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L434-L442)

`int CReportCtrl::InsertItem(int nItem, LPCTSTR lpItem, int nImage)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L436) **call_expression** `EndEdit(TRUE)`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L437) **call_expression** `_UnsetSortedColumn()`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L438) **call_expression** `CListCtrl::InsertItem(nItem, lpItem, nImage)`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L438) **init_declarator** `IDX = CListCtrl::InsertItem(nItem, lpItem, nImage)`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L439) **binary_expression** `IDX >= 0`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L439) **if_statement** `if (IDX >= 0)`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L440) **call_expression** `_AllocItemMemory(IDX)`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L441) **return_statement** `return IDX;`


### CReportCtrl::InsertItem — [L444–452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L444-L452)

`int CReportCtrl::InsertItem(UINT nMask, int nItem, LPCTSTR lpItem, UINT nState, UINT nStateMask, int nImage, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L446) **call_expression** `EndEdit(TRUE)`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L447) **call_expression** `_UnsetSortedColumn()`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L448) **call_expression** `CListCtrl::InsertItem(nMask, nItem, lpItem, nState, nStateMask, nImage, lParam)`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L448) **init_declarator** `IDX = CListCtrl::InsertItem(nMask, nItem, lpItem, nState, nStateMask, nImage, lParam)`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L449) **binary_expression** `IDX >= 0`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L449) **if_statement** `if (IDX >= 0)`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L450) **call_expression** `_AllocItemMemory(IDX)`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L451) **return_statement** `return IDX;`


### CReportCtrl::SetGridLines — [L454–463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L454-L463)

`void CReportCtrl::SetGridLines(BOOL bSet)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L456) **call_expression** `GetExtendedStyle()`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L456) **init_declarator** `dwStype = GetExtendedStyle()`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L457) **if_statement** `if (bSet)`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L458) **assignment_expression** `dwStype \|= LVS_EX_GRIDLINES`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L460) **assignment_expression** `dwStype &= ~LVS_EX_GRIDLINES`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L460) **unary_expression** `~LVS_EX_GRIDLINES`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L462) **call_expression** `SetExtendedStyle(dwStype)`


### CReportCtrl::InsertColumn — [L465–472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L465-L472)

`int CReportCtrl::InsertColumn(int nCol, const LVCOLUMN *pColumn)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L467) **call_expression** `EndEdit(TRUE)`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L468) **call_expression** `CListCtrl::InsertColumn(nCol, pColumn)`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L468) **init_declarator** `IDX = CListCtrl::InsertColumn(nCol, pColumn)`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L469) **binary_expression** `IDX >= 0`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L469) **if_statement** `if (IDX >= 0)`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L470) **call_expression** `_UpdateColumn(IDX, TRUE)`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L471) **return_statement** `return IDX;`


### CReportCtrl::InsertColumn — [L474–481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L474-L481)

`int CReportCtrl::InsertColumn(int nCol, LPCTSTR lpColumnHeading, int nFormat, int nWidth, int nSubItem)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L476) **call_expression** `EndEdit(TRUE)`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L477) **call_expression** `CListCtrl::InsertColumn(nCol, lpColumnHeading, nFormat, nWidth, nSubItem)`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L477) **init_declarator** `IDX = CListCtrl::InsertColumn(nCol, lpColumnHeading, nFormat, nWidth, nSubItem)`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L478) **binary_expression** `IDX >= 0`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L478) **if_statement** `if (IDX >= 0)`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L479) **call_expression** `_UpdateColumn(IDX, TRUE)`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L480) **return_statement** `return IDX;`


### CReportCtrl::DeleteColumn — [L483–490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L483-L490)

`BOOL CReportCtrl::DeleteColumn(int nCol)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L485) **call_expression** `EndEdit(TRUE)`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L486) **call_expression** `CListCtrl::DeleteColumn(nCol)`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L486) **init_declarator** `RES = CListCtrl::DeleteColumn(nCol)`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L487) **if_statement** `if (RES)`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L488) **call_expression** `_UpdateColumn(nCol, FALSE)`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L489) **return_statement** `return RES;`


### CReportCtrl::SetCheckboxeStyle — [L492–508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L492-L508)

`void CReportCtrl::SetCheckboxeStyle(int nStyle)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L494) **assignment_expression** `m_nChkStyle = nStyle`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L495) **call_expression** `EndEdit(TRUE)`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L496) **call_expression** `GetExtendedStyle()`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L496) **init_declarator** `dwStype = GetExtendedStyle()`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L497) **binary_expression** `nStyle == 0`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L497) **if_statement** `if (nStyle == 0)`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L499) **assignment_expression** `dwStype &= ~LVS_EX_CHECKBOXES`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L499) **unary_expression** `~LVS_EX_CHECKBOXES`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L503) **assignment_expression** `dwStype \|= LVS_EX_CHECKBOXES`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L504) **call_expression** `_EnsureSingleCheck(-1)`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L507) **call_expression** `SetExtendedStyle(dwStype)`


### CReportCtrl::MoveTo — [L510–554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L510-L554)

`int CReportCtrl::MoveTo(int nItem, int nNewPosition)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L512) **call_expression** `_IsValidIndex(nItem)`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L512) **if_statement** `if (!_IsValidIndex(nItem))`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L512) **unary_expression** `!_IsValidIndex(nItem)`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L513) **return_statement** `return -1;`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L515) **call_expression** `EndEdit(TRUE)`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L516) **call_expression** `CListCtrl::GetItemCount()`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L516) **init_declarator** `ITEMS = CListCtrl::GetItemCount()`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L517) **assignment_expression** `nNewPosition = max(0, nNewPosition)`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L517) **call_expression** `max(0, nNewPosition)`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L518) **assignment_expression** `nNewPosition = min(ITEMS - 1, nNewPosition)`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L518) **binary_expression** `ITEMS - 1`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L518) **call_expression** `min(ITEMS - 1, nNewPosition)`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L520) **binary_expression** `nItem == nNewPosition`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L520) **if_statement** `if (nItem == nNewPosition)`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L521) **return_statement** `return nNewPosition;`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L523) **call_expression** `_UnsetSortedColumn()`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L526) **call_expression** `GetColumnCount()`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L526) **init_declarator** `COLS = GetColumnCount()`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L527) **call_expression** `GetItemStates(nItem)`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L527) **init_declarator** `STATES = GetItemStates(nItem)`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L528) **call_expression** `CListCtrl::GetItemData(nItem)`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L528) **call_expression** `static_cast<DWORD>(CListCtrl::GetItemData(nItem))`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L528) **init_declarator** `DATA = static_cast<DWORD>(CListCtrl::GetItemData(nItem))`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L531) **call_expression** `aImages.SetSize(COLS)`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L532) **call_expression** `aTexts.SetSize(COLS)`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L533) **binary_expression** `i < COLS`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L533) **for_statement** `for (int i = 0; i < COLS; i++)`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L533) **init_declarator** `i = 0`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L533) **update_expression** `i++`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L535) **assignment_expression** `aImages[i] = GetItemImage(nItem, i)`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L535) **call_expression** `GetItemImage(nItem, i)`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L536) **assignment_expression** `aTexts[i] = GetItemText(nItem, i)`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L536) **call_expression** `GetItemText(nItem, i)`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L540) **call_expression** `CListCtrl::DeleteItem(nItem)`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L543) **call_expression** `CListCtrl::InsertItem(nNewPosition, "<string>")`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L543) **init_declarator** `IDX = CListCtrl::InsertItem(nNewPosition, "<string>")`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L546) **binary_expression** `j < COLS`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L546) **for_statement** `for (int j = 0; j < COLS; j++)`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L546) **init_declarator** `j = 0`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L546) **update_expression** `j++`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L548) **call_expression** `CListCtrl::SetItemText(IDX, j, aTexts[j])`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L549) **call_expression** `SetItemImage(IDX, j, aImages[j])`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L551) **call_expression** `CListCtrl::SetItemData(IDX, DATA)`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L552) **call_expression** `SetItemStates(IDX, STATES)`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L553) **return_statement** `return IDX;`


### CReportCtrl::MoveUp — [L556–559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L556-L559)

`int CReportCtrl::MoveUp(int nItem, int nCount)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L558) **binary_expression** `nItem - nCount`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L558) **call_expression** `MoveTo(nItem, nItem - nCount)`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L558) **return_statement** `return MoveTo(nItem, nItem - nCount);`


### CReportCtrl::MoveDown — [L561–564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L561-L564)

`BOOL CReportCtrl::MoveDown(int nItem, int nCount)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L563) **binary_expression** `nItem + nCount`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L563) **call_expression** `MoveTo(nItem, nItem + nCount)`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L563) **return_statement** `return MoveTo(nItem, nItem + nCount);`


### CReportCtrl::SwapItems — [L566–603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L566-L603)

`BOOL CReportCtrl::SwapItems(int nItem1, int nItem2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L568) **call_expression** `EndEdit(TRUE)`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L569) **binary_expression** `!_IsValidIndex(nItem1) \|\| !_IsValidIndex(nItem2)`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L569) **call_expression** `_IsValidIndex(nItem1)`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L569) **call_expression** `_IsValidIndex(nItem2)`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L569) **if_statement** `if (!_IsValidIndex(nItem1) \|\| !_IsValidIndex(nItem2))`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L569) **unary_expression** `!_IsValidIndex(nItem1)`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L569) **unary_expression** `!_IsValidIndex(nItem2)`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L570) **return_statement** `return FALSE;`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L572) **binary_expression** `nItem1 == nItem2`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L572) **if_statement** `if (nItem1 == nItem2)`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L573) **return_statement** `return TRUE;`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L575) **call_expression** `_UnsetSortedColumn()`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L578) **call_expression** `GetItemStates(nItem1)`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L578) **init_declarator** `STATES1 = GetItemStates(nItem1)`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L579) **call_expression** `GetItemStates(nItem2)`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L579) **init_declarator** `STATES2 = GetItemStates(nItem2)`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L580) **call_expression** `CListCtrl::GetItemData(nItem1)`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L580) **call_expression** `static_cast<DWORD>(CListCtrl::GetItemData(nItem1))`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L580) **init_declarator** `DATA1 = static_cast<DWORD>(CListCtrl::GetItemData(nItem1))`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L581) **call_expression** `CListCtrl::GetItemData(nItem2)`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L581) **call_expression** `static_cast<DWORD>(CListCtrl::GetItemData(nItem2))`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L581) **init_declarator** `DATA2 = static_cast<DWORD>(CListCtrl::GetItemData(nItem2))`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L584) **binary_expression** `i < GetColumnCount()`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L584) **call_expression** `GetColumnCount()`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L584) **for_statement** `for (int i = 0; i < GetColumnCount(); i++)`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L584) **init_declarator** `i = 0`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L584) **update_expression** `i++`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L586) **call_expression** `GetItemText(nItem1, i)`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L586) **init_declarator** `str = GetItemText(nItem1, i)`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L587) **call_expression** `CListCtrl::SetItemText(nItem1, i, GetItemText(nItem2, i))`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L587) **call_expression** `GetItemText(nItem2, i)`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L588) **call_expression** `CListCtrl::SetItemText(nItem2, i, str)`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L589) **call_expression** `GetItemImage(nItem1, i)`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L589) **init_declarator** `nImg = GetItemImage(nItem1, i)`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L590) **call_expression** `GetItemImage(nItem2, i)`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L590) **call_expression** `SetItemImage(nItem1, i, GetItemImage(nItem2, i))`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L591) **call_expression** `SetItemImage(nItem2, i, nImg)`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L595) **call_expression** `CListCtrl::SetItemData(nItem1, DATA2)`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L596) **call_expression** `CListCtrl::SetItemData(nItem2, DATA1)`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L599) **call_expression** `SetItemStates(nItem1, STATES2)`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L600) **call_expression** `SetItemStates(nItem2, STATES1)`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L602) **return_statement** `return TRUE;`


### CReportCtrl::MoveToTop — [L605–608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L605-L608)

`int CReportCtrl::MoveToTop(int nItem)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L607) **call_expression** `MoveTo(nItem, -1)`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L607) **return_statement** `return MoveTo(nItem, -1);`


### CReportCtrl::MoveToBottom — [L610–613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L610-L613)

`int CReportCtrl::MoveToBottom(int nItem)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L612) **call_expression** `MoveTo(nItem, INT_MAX)`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L612) **return_statement** `return MoveTo(nItem, INT_MAX);`


### CReportCtrl::SetItemText — [L615–618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L615-L618)

`BOOL CReportCtrl::SetItemText(int nItem, int nSubItem, TCHAR val)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L617) **call_expression** `CString(val)`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L617) **call_expression** `SetItemText(nItem, nSubItem, CString(val))`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L617) **return_statement** `return SetItemText(nItem, nSubItem, CString(val));`


### CReportCtrl::SetItemText — [L620–623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L620-L623)

`BOOL CReportCtrl::SetItemText(int nItem, int nSubItem, INT val)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L622) **call_expression** `SetItemText(nItem, nSubItem, (LONG)val)`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L622) **cast_expression** `(LONG)val`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L622) **return_statement** `return SetItemText(nItem, nSubItem, (LONG)val);`


### CReportCtrl::SetItemText — [L625–628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L625-L628)

`BOOL CReportCtrl::SetItemText(int nItem, int nSubItem, UINT val)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L627) **call_expression** `SetItemText(nItem, nSubItem, (ULONG)val)`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L627) **cast_expression** `(ULONG)val`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L627) **return_statement** `return SetItemText(nItem, nSubItem, (ULONG)val);`


### CReportCtrl::SetItemText — [L630–647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L630-L647)

`BOOL CReportCtrl::SetItemText(int nItem, int nSubItem, DOUBLE val, int nPrecision)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L634) **binary_expression** `nPrecision >= 0`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L634) **if_statement** `if (nPrecision >= 0)`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L636) **call_expression** `_T("<string>")`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L636) **call_expression** `sFmt.Format(_T("<string>"), nPrecision)`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L637) **call_expression** `sText.Format(sFmt, val)`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L641) **call_expression** `_T("<string>")`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L641) **call_expression** `sText.Format(_T("<string>"), val)`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L642) **call_expression** `_T("<string>")`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L642) **call_expression** `sText.TrimRight(_T("<string>"))`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L643) **call_expression** `_T("<string>")`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L643) **call_expression** `sText.TrimRight(_T("<string>"))`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L646) **call_expression** `SetItemText(nItem, nSubItem, sText)`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L646) **return_statement** `return SetItemText(nItem, nSubItem, sText);`


### CReportCtrl::SetItemText — [L649–652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L649-L652)

`BOOL CReportCtrl::SetItemText(int nItem, int nSubItem, const COleDateTime &dateTime, DWORD dwFlags)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L651) **binary_expression** `dateTime.GetStatus() == COleDateTime::valid`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L651) **call_expression** `SetItemText(nItem, nSubItem, dateTime.GetStatus() == COleDateTime::valid ? dateTime.Format(dwFlags) : _T("<string>"))`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L651) **call_expression** `_T("<string>")`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L651) **call_expression** `dateTime.Format(dwFlags)`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L651) **call_expression** `dateTime.GetStatus()`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L651) **conditional_expression** `dateTime.GetStatus() == COleDateTime::valid ? dateTime.Format(dwFlags) : _T("<string>")`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L651) **return_statement** `return SetItemText(nItem, nSubItem, dateTime.GetStatus() == COleDateTime::valid ? dateTime.Format(dwFlags) : _T("<string>"));`


### CReportCtrl::SetItemText — [L654–659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L654-L659)

`BOOL CReportCtrl::SetItemText(int nItem, int nSubItem, LONG val)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L657) **call_expression** `_T("<string>")`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L657) **call_expression** `str.Format(_T("<string>"), val)`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L658) **call_expression** `SetItemText(nItem, nSubItem, str)`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L658) **return_statement** `return SetItemText(nItem, nSubItem, str);`


### CReportCtrl::SetItemText — [L661–666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L661-L666)

`BOOL CReportCtrl::SetItemText(int nItem, int nSubItem, ULONG val)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L664) **call_expression** `_T("<string>")`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L664) **call_expression** `str.Format(_T("<string>"), val)`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L665) **call_expression** `SetItemText(nItem, nSubItem, str)`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L665) **return_statement** `return SetItemText(nItem, nSubItem, str);`


### CReportCtrl::DeleteAllColumns — [L668–673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L668-L673)

`BOOL CReportCtrl::DeleteAllColumns()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L670) **binary_expression** `GetColumnCount() > 0`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L670) **call_expression** `GetColumnCount()`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L670) **while_statement** `while (GetColumnCount() > 0)`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L671) **call_expression** `DeleteColumn(0)`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L672) **return_statement** `return TRUE;`


### CReportCtrl::GetSortSeparator — [L675–678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L675-L678)

`LPCTSTR CReportCtrl::GetSortSeparator() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L677) **return_statement** `return m_pszSeparator;`


### CReportCtrl::SetSortSeparator — [L680–690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L680-L690)

`void CReportCtrl::SetSortSeparator(LPCTSTR lpSortSeparator)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L682) **binary_expression** `m_pszSeparator != NULL`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L682) **if_statement** `if (m_pszSeparator != NULL)`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L684) **delete_expression** `delete [] m_pszSeparator`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L685) **assignment_expression** `m_pszSeparator = NULL`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L688) **binary_expression** `lpSortSeparator != NULL`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L688) **if_statement** `if (lpSortSeparator != NULL)`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L689) **assignment_expression** `m_pszSeparator = _tcsdup(lpSortSeparator)`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L689) **call_expression** `_tcsdup(lpSortSeparator)`


### CReportCtrl::InsertItemEx — [L692–722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L692-L722)

`int CReportCtrl::InsertItemEx(int nItem, LPCTSTR lpText, ...)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L694) **call_expression** `EndEdit(TRUE)`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L695) **call_expression** `_UnsetSortedColumn()`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L696) **call_expression** `CListCtrl::InsertItem(nItem, lpText)`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L696) **init_declarator** `IDX = CListCtrl::InsertItem(nItem, lpText)`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L697) **binary_expression** `IDX < 0`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L697) **if_statement** `if (IDX < 0)`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L698) **return_statement** `return -1;`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L701) **call_expression** `va_start(list, lpText)`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L703) **binary_expression** `iColumn < GetColumnCount()`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L703) **call_expression** `GetColumnCount()`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L703) **for_statement** `for(int iColumn = 1; iColumn < GetColumnCount(); iColumn++)`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L703) **init_declarator** `iColumn = 1`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L703) **update_expression** `iColumn++`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L705) **call_expression** `va_arg(list, LPCTSTR)`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L705) **init_declarator** `lp = va_arg(list, LPCTSTR)`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L706) **binary_expression** `lp != NULL`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L706) **if_statement** `if (lp != NULL)`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L708) **call_expression** `CListCtrl::SetItemText(IDX, iColumn, lp)`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L712) **break_statement** `break;`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L716) **call_expression** `va_end(list)`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L718) **binary_expression** `IDX >= 0`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L718) **if_statement** `if (IDX >= 0)`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L719) **call_expression** `_AllocItemMemory(IDX)`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L721) **return_statement** `return IDX;`


### CReportCtrl::_IsEditVisible — [L724–729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L724-L729)

`BOOL CReportCtrl::_IsEditVisible() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L726–727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L726-L727) **binary_expression** `m_bAllowEdit && m_ptEditting.x >= 0`
- [L726–727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L726-L727) **binary_expression** `m_bAllowEdit && m_ptEditting.x >= 0 && m_ptEditting.x < CListCtrl::GetItemCount()`
- [L726–728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L726-L728) **binary_expression** `m_bAllowEdit && m_ptEditting.x >= 0 && m_ptEditting.x < CListCtrl::GetItemCount() && m_ptEditting.y >= 0`
- [L726–728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L726-L728) **binary_expression** `m_bAllowEdit && m_ptEditting.x >= 0 && m_ptEditting.x < CListCtrl::GetItemCount() && m_ptEditting.y >= 0 && m_ptEditting.y < GetColumnCount()`
- [L726–728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L726-L728) **return_statement** `return m_bAllowEdit && m_ptEditting.x >= 0 && m_ptEditting.x < CListCtrl::GetItemCount() && m_ptEditting.y >= 0 && m_ptEditting.y < GetColumnCount();`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L727) **binary_expression** `m_ptEditting.x < CListCtrl::GetItemCount()`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L727) **binary_expression** `m_ptEditting.x >= 0`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L727) **call_expression** `CListCtrl::GetItemCount()`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L728) **binary_expression** `m_ptEditting.y < GetColumnCount()`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L728) **binary_expression** `m_ptEditting.y >= 0`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L728) **call_expression** `GetColumnCount()`


### CReportCtrl::SetEditable — [L731–736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L731-L736)

`void CReportCtrl::SetEditable(BOOL bSet)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L733) **if_statement** `if (!bSet)`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L733) **unary_expression** `!bSet`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L734) **call_expression** `EndEdit(TRUE)`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L735) **assignment_expression** `m_bAllowEdit = bSet`


### CReportCtrl::IsEditable — [L738–741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L738-L741)

`BOOL CReportCtrl::IsEditable() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L740) **return_statement** `return m_bAllowEdit;`


### CReportCtrl::_ItemCheckMonitor — [L743–773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L743-L773)

`BOOL CReportCtrl::_ItemCheckMonitor(int nIndex, BOOL bBefore, BOOL bAfter, UINT nMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L745) **call_expression** `_IsValidIndex(nIndex)`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L745) **if_statement** `if (!_IsValidIndex(nIndex) \|\| m_nChkStyle == RC_CHKBOX_NONE \|\| (bBefore && bAfter) \|\| (!bBefore && !bAfter))`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L745) **unary_expression** `!_IsValidIndex(nIndex)`
- [L745–746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L745-L746) **binary_expression** `!_IsValidIndex(nIndex) \|\| m_nChkStyle == RC_CHKBOX_NONE`
- [L745–747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L745-L747) **binary_expression** `!_IsValidIndex(nIndex) \|\| m_nChkStyle == RC_CHKBOX_NONE \|\| (bBefore && bAfter)`
- [L745–748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L745-L748) **binary_expression** `!_IsValidIndex(nIndex) \|\| m_nChkStyle == RC_CHKBOX_NONE \|\| (bBefore && bAfter) \|\| (!bBefore && !bAfter)`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L746) **binary_expression** `m_nChkStyle == RC_CHKBOX_NONE`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L747) **binary_expression** `bBefore && bAfter`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L748) **binary_expression** `!bBefore && !bAfter`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L748) **unary_expression** `!bAfter`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L748) **unary_expression** `!bBefore`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L750) **return_statement** `return FALSE;`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L753) **binary_expression** `m_nChkStyle == RC_CHKBOX_SINGLE`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L753) **if_statement** `if (m_nChkStyle == RC_CHKBOX_SINGLE)`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L756) **binary_expression** `!bBefore && bAfter`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L756) **if_statement** `if (!bBefore && bAfter)`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L756) **unary_expression** `!bBefore`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L758) **call_expression** `SetAllItemStates(RC_ITEM_CHECKED, RC_ITEM_UNCHECKED)`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L759) **call_expression** `SetItemStates(nIndex, RC_ITEM_CHECKED)`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L762) **binary_expression** `m_nChkStyle == RC_CHKBOX_DISABLED`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L762) **if_statement** `if (m_nChkStyle == RC_CHKBOX_DISABLED)`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L765) **call_expression** `SetItemStates(nIndex, bBefore ? RC_ITEM_CHECKED : RC_ITEM_UNCHECKED)`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L765) **conditional_expression** `bBefore ? RC_ITEM_CHECKED : RC_ITEM_UNCHECKED`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L766) **return_statement** `return TRUE;`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L769) **call_expression** `SetAllItemStates(RC_ITEM_SELECTED, RC_ITEM_UNSELECTED)`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L770) **binary_expression** `RC_ITEM_SELECTED \| RC_ITEM_FOCUSED`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L770) **call_expression** `SetItemStates(nIndex, RC_ITEM_SELECTED \| RC_ITEM_FOCUSED)`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L771) **call_expression** `GetParent()`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L771) **call_expression** `GetParent()->SendMessage(WM_ON_CHKBOX, (WPARAM)nIndex, (LPARAM)nMsg)`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L771) **cast_expression** `(LPARAM)nMsg`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L771) **cast_expression** `(WPARAM)nIndex`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L772) **return_statement** `return TRUE;`


### CReportCtrl::GetCheckboxStyle — [L775–778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L775-L778)

`int CReportCtrl::GetCheckboxStyle() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L777) **return_statement** `return m_nChkStyle;`


### CReportCtrl::_StringSplit — [L780–801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L780-L801)

`void CReportCtrl::_StringSplit(const CString &str, CStringArray &arr, TCHAR chDelimitior)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L782) **init_declarator** `nEnd = 0`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L782) **init_declarator** `nStart = 0`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L783) **call_expression** `arr.RemoveAll()`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L785) **binary_expression** `nEnd < str.GetLength()`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L785) **call_expression** `str.GetLength()`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L785) **while_statement** `while (nEnd < str.GetLength())`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L788) **assignment_expression** `nEnd = str.Find(chDelimitior, nStart)`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L788) **call_expression** `str.Find(chDelimitior, nStart)`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L789) **binary_expression** `nEnd == -1`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L789) **if_statement** `if( nEnd == -1 )`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L792) **assignment_expression** `nEnd = str.GetLength()`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L792) **call_expression** `str.GetLength()`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L795) **binary_expression** `nEnd - nStart`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L795) **call_expression** `str.Mid(nStart, nEnd - nStart)`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L795) **init_declarator** `s = str.Mid(nStart, nEnd - nStart)`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L796) **call_expression** `s.IsEmpty()`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L796) **if_statement** `if (!s.IsEmpty())`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L796) **unary_expression** `!s.IsEmpty()`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L797) **call_expression** `arr.Add(s)`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L799) **assignment_expression** `nStart = nEnd + 1`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L799) **binary_expression** `nEnd + 1`


### CReportCtrl::SetSortable — [L803–821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L803-L821)

`BOOL CReportCtrl::SetSortable(BOOL bSet)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L805) **call_expression** `HasColumnHeader()`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L805) **if_statement** `if (!HasColumnHeader())`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L805) **unary_expression** `!HasColumnHeader()`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L806) **return_statement** `return FALSE;`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L808) **call_expression** `::GetWindowLong(GetHeaderCtrl()->GetSafeHwnd(), GWL_STYLE)`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L808) **call_expression** `GetHeaderCtrl()`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L808) **call_expression** `GetHeaderCtrl()->GetSafeHwnd()`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L808) **init_declarator** `lStyle = ::GetWindowLong(GetHeaderCtrl()->GetSafeHwnd(), GWL_STYLE)`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L809) **if_statement** `if (bSet)`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L811) **assignment_expression** `lStyle \|= HDS_BUTTONS`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L815) **assignment_expression** `lStyle &= ~HDS_BUTTONS`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L815) **unary_expression** `~HDS_BUTTONS`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L816) **call_expression** `_UnsetSortedColumn()`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L818) **call_expression** `::SetWindowLong(GetHeaderCtrl()->GetSafeHwnd(), GWL_STYLE, lStyle)`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L818) **call_expression** `GetHeaderCtrl()`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L818) **call_expression** `GetHeaderCtrl()->GetSafeHwnd()`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L819) **call_expression** `CListCtrl::GetHeaderCtrl()`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L819) **call_expression** `CListCtrl::GetHeaderCtrl()->RedrawWindow()`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L820) **return_statement** `return TRUE;`


### CReportCtrl::SetExtendedStyle — [L823–828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L823-L828)

`DWORD CReportCtrl::SetExtendedStyle(DWORD dwNewStyle)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L825) **assignment_expression** `dwNewStyle &= ~MUST_NOT_EX_STYLE`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L825) **unary_expression** `~MUST_NOT_EX_STYLE`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L826) **assignment_expression** `dwNewStyle \|= MUST_EX_STYLE`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L827) **call_expression** `CListCtrl::SetExtendedStyle(dwNewStyle)`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L827) **return_statement** `return CListCtrl::SetExtendedStyle(dwNewStyle);`


### CReportCtrl::PreCreateWindow — [L830–836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L830-L836)

`BOOL CReportCtrl::PreCreateWindow(CREATESTRUCT& cs)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L833) **assignment_expression** `cs.style &= ~MUST_NOT_STYLE`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L833) **unary_expression** `~MUST_NOT_STYLE`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L834) **assignment_expression** `cs.style \|= MUST_STYLE`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L835) **call_expression** `CListCtrl::PreCreateWindow(cs)`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L835) **return_statement** `return CListCtrl::PreCreateWindow(cs);`


### CReportCtrl::PreTranslateMessage — [L838–901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L838-L901)

`BOOL CReportCtrl::PreTranslateMessage(MSG* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L841) **binary_expression** `pMsg->message == WM_KEYDOWN`
