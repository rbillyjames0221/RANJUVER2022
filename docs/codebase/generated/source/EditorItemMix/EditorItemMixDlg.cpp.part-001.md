# RanSource/EditorItemMix/EditorItemMixDlg.cpp — part 1

[Back to file index](EditorItemMixDlg.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L6) `map` — external/unresolved
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L7) `EditorItemMix.h` — relative-exact: [RanSource/EditorItemMix/EditorItemMix.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMix.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L9) `EditorItemMixDlg.h` — relative-exact: [RanSource/EditorItemMix/EditorItemMixDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L10) `DxResponseMan.h` — basename-candidate: [RanSource/Lib_Engine/DxResponseMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxResponseMan.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L11) `RANPARAM.h` — basename-candidate: [RanSource/Lib_Engine/Utils/RANPARAM.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/RANPARAM.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L12) `DxServerInstance.h` — basename-candidate: [RanSource/Lib_Client/DxServerInstance.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxServerInstance.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L13) `GLOGIC.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLogic.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L14) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L15) `GLItemMixMan.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLItemMixMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L16) `GLItemMan.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLItemMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMan.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L17) `DlgFindItem.h` — relative-exact: [RanSource/EditorItemMix/DlgFindItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/DlgFindItem.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L18) `HLibDataConvert.h` — basename-candidate: [RanSource/Lib_Helper/HLibDataConvert.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibDataConvert.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L19) `GLProductDefine.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLProductDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLProductDefine.h)


## Types, fields, declarations, enumerators and macros
- [L24–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L24-L25) **preproc_def** `#define new DEBUG_NEW`


## Conditional compilation and directives
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L23) `#ifdef _DEBUG`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L24) `#define new DEBUG_NEW`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L25) `#endif`


## Function list
- [L33–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L33-L38) `CEditorItemMixDlg::CEditorItemMixDlg(CWnd* pParent /*=NULL*/) : CDialog(CEditorItemMixDlg::IDD, pParent) , m_bAdd(FALSE)` → [`CEditorItemMixDlg`](../../symbols/a5.md#sym-a53b10ae12ff49cd72fbb64e435701369bf6c474)
- [L40–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L40-L44) `void CEditorItemMixDlg::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L88–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L88-L140) `BOOL CEditorItemMixDlg::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L146–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L146-L169) `void CEditorItemMixDlg::OnPaint()` → [`OnPaint`](../../symbols/84.md#sym-84e3dcb1fce4926a35d97c63ac37663200378fca)
- [L173–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L173-L176) `HCURSOR CEditorItemMixDlg::OnQueryDragIcon()` → [`OnQueryDragIcon`](../../symbols/d3.md#sym-d3ccdbec513bfee5526947c376d3199475ea5699)
- [L178–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L178-L184) `void CEditorItemMixDlg::PostNcDestroy()` → [`PostNcDestroy`](../../symbols/3f.md#sym-3f7af86059dba3531d827bf3f8832759035d26f2)
- [L186–214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L186-L214) `void CEditorItemMixDlg::UpdateItemMixList()` → [`UpdateItemMixList`](../../symbols/c7.md#sym-c768707f9dcd5576de91dcaaf72125ed271d0b80)
- [L216–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L216-L232) `void CEditorItemMixDlg::OnBnClickedButtonFileLoad()` → [`OnBnClickedButtonFileLoad`](../../symbols/72.md#sym-7230c341a456083ca868cb7faca26b565a9ed0cd)
- [L234–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L234-L249) `void CEditorItemMixDlg::OnBnClickedButtonFileSave()` → [`OnBnClickedButtonFileSave`](../../symbols/a7.md#sym-a77c61ff22b0921cae1b7d37af8726fad49756ea)
- [L251–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L251-L267) `void CEditorItemMixDlg::OnBnClickedButtonFileImport()` → [`OnBnClickedButtonFileImport`](../../symbols/c9.md#sym-c9b8df09d10e9c8697f1d03456ca68965409130a)
- [L269–293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L269-L293) `void CEditorItemMixDlg::OnBnClickedButtonItemmixAdd()` → [`OnBnClickedButtonItemmixAdd`](../../symbols/5a.md#sym-5a5f328d253bf9ee266b4c8d102d53b9db7d2157)
- [L295–298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L295-L298) `void CEditorItemMixDlg::OnBnClickedButtonItemmixEdit()` → [`OnBnClickedButtonItemmixEdit`](../../symbols/ae.md#sym-aebde27b27250a40a709021a615c2e07450a3140)
- [L300–320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L300-L320) `void CEditorItemMixDlg::OnBnClickedButtonItemmixDelete()` → [`OnBnClickedButtonItemmixDelete`](../../symbols/29.md#sym-290670b46314faf68872034082c20ea8c41eef3c)
- [L322–329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L322-L329) `void CEditorItemMixDlg::OnBnClickedButtonItemmixClear()` → [`OnBnClickedButtonItemmixClear`](../../symbols/1c.md#sym-1cbbcc1fb4631505ecc08f365167d659f357579b)
- [L331–338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L331-L338) `void CEditorItemMixDlg::OnNMDblclkListItemmix(NMHDR *pNMHDR, LRESULT *pResult)` → [`OnNMDblclkListItemmix`](../../symbols/58.md#sym-58a7bd38bc7bfde35befe55abc3c2f7f0e118f2a)
- [L340–354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L340-L354) `void CEditorItemMixDlg::ItemMixEdit()` → [`ItemMixEdit`](../../symbols/6e.md#sym-6e74ceee2650ab2de1ba4b235167bc3f88eb8a12)
- [L356–368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L356-L368) `void CEditorItemMixDlg::OnBnClickedButtonItemmixResult()` → [`OnBnClickedButtonItemmixResult`](../../symbols/7b.md#sym-7bba4ed5c897d2380b89f1a573af7042e60da78b)
- [L370–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L370-L382) `void CEditorItemMixDlg::OnBnClickedButtonItemmix0()` → [`OnBnClickedButtonItemmix0`](../../symbols/46.md#sym-46a144ed7b8ce51cd14010dbf29078a466a97768)
- [L384–396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L384-L396) `void CEditorItemMixDlg::OnBnClickedButtonItemmix1()` → [`OnBnClickedButtonItemmix1`](../../symbols/23.md#sym-23c9d9e1017a91b4558271a2ac008b4903586cd2)
- [L398–410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L398-L410) `void CEditorItemMixDlg::OnBnClickedButtonItemmix2()` → [`OnBnClickedButtonItemmix2`](../../symbols/4f.md#sym-4f037ee44f8d8a51bd381df39f75bbdf6ff30d42)
- [L412–424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L412-L424) `void CEditorItemMixDlg::OnBnClickedButtonItemmix3()` → [`OnBnClickedButtonItemmix3`](../../symbols/12.md#sym-12aeed718c86184c55bb699e46210193b709fbd8)
- [L426–438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L426-L438) `void CEditorItemMixDlg::OnBnClickedButtonItemmix4()` → [`OnBnClickedButtonItemmix4`](../../symbols/d5.md#sym-d50c5c5005cbef79ee0026a920425f27df424e8e)
- [L440–446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L440-L446) `void CEditorItemMixDlg::OnBnClickedButtonItemmixDelResult()` → [`OnBnClickedButtonItemmixDelResult`](../../symbols/b9.md#sym-b99ed00b7af7979f980598f69da4923666ebcd5a)
- [L448–454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L448-L454) `void CEditorItemMixDlg::OnBnClickedButtonItemmixDel0()` → [`OnBnClickedButtonItemmixDel0`](../../symbols/c5.md#sym-c5d54da57a354f94f51bb3cacb8b825a0c3157c7)
- [L456–462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L456-L462) `void CEditorItemMixDlg::OnBnClickedButtonItemmixDel1()` → [`OnBnClickedButtonItemmixDel1`](../../symbols/3e.md#sym-3e86b375611c2f7a78bf45a97277bed830bd25ab)
- [L464–470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L464-L470) `void CEditorItemMixDlg::OnBnClickedButtonItemmixDel2()` → [`OnBnClickedButtonItemmixDel2`](../../symbols/77.md#sym-77b36c10c5dc4f477b4b552414b8197c4113e871)
- [L472–478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L472-L478) `void CEditorItemMixDlg::OnBnClickedButtonItemmixDel3()` → [`OnBnClickedButtonItemmixDel3`](../../symbols/f0.md#sym-f0a6f7c46e4663e54c3d8f4c71dfcc9c57c12450)
- [L480–486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L480-L486) `void CEditorItemMixDlg::OnBnClickedButtonItemmixDel4()` → [`OnBnClickedButtonItemmixDel4`](../../symbols/4c.md#sym-4ca16741c2fafdb5b9a4dc52777ef09f5af17adb)
- [L488–491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L488-L491) `void CEditorItemMixDlg::OnEnChangeEditMidResult()` → [`OnEnChangeEditMidResult`](../../symbols/6c.md#sym-6c2e1e456948d5849ffcd67283e98a2d34c9d225)
- [L493–496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L493-L496) `void CEditorItemMixDlg::OnEnChangeEditSidResult()` → [`OnEnChangeEditSidResult`](../../symbols/b9.md#sym-b96ece39f04bafde160d06040618caf2784d0bc6)
- [L498–501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L498-L501) `void CEditorItemMixDlg::OnEnChangeEditMidItemmix0()` → [`OnEnChangeEditMidItemmix0`](../../symbols/1d.md#sym-1d39ad1b0fc2aa32d446954108e2de008b4cc30d)
- [L503–506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L503-L506) `void CEditorItemMixDlg::OnEnChangeEditSidItemmix0()` → [`OnEnChangeEditSidItemmix0`](../../symbols/d3.md#sym-d36e9d4e03a44028fb52486c49a5a2928f19d8b7)
- [L508–511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L508-L511) `void CEditorItemMixDlg::OnEnChangeEditMidItemmix1()` → [`OnEnChangeEditMidItemmix1`](../../symbols/32.md#sym-32d9f102349cf255ea8c21003a4578550277e1ac)
- [L513–516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L513-L516) `void CEditorItemMixDlg::OnEnChangeEditSidItemmix1()` → [`OnEnChangeEditSidItemmix1`](../../symbols/94.md#sym-94adff83a158f0053cefa456eb7216a46a2c626d)
- [L518–521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L518-L521) `void CEditorItemMixDlg::OnEnChangeEditMidItemmix2()` → [`OnEnChangeEditMidItemmix2`](../../symbols/3e.md#sym-3e981e1eb3b90c41be1c0957d76a82d0918cc0f5)
- [L523–526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L523-L526) `void CEditorItemMixDlg::OnEnChangeEditSidItemmix2()` → [`OnEnChangeEditSidItemmix2`](../../symbols/d6.md#sym-d62ba332642cf53db63a066213533ba4bcc5ff27)
- [L528–531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L528-L531) `void CEditorItemMixDlg::OnEnChangeEditMidItemmix3()` → [`OnEnChangeEditMidItemmix3`](../../symbols/cd.md#sym-cd5d3879e80e789f2f4744cb265c620e28e79b9c)
- [L533–536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L533-L536) `void CEditorItemMixDlg::OnEnChangeEditSidItemmix3()` → [`OnEnChangeEditSidItemmix3`](../../symbols/3a.md#sym-3ae11571f24f648899199a65d0c75498b0a1e06e)
- [L538–541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L538-L541) `void CEditorItemMixDlg::OnEnChangeEditMidItemmix4()` → [`OnEnChangeEditMidItemmix4`](../../symbols/fb.md#sym-fb8b343cfc5999b6e3e2f21898b5b5f443a2c214)
- [L543–546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L543-L546) `void CEditorItemMixDlg::OnEnChangeEditSidItemmix4()` → [`OnEnChangeEditSidItemmix4`](../../symbols/87.md#sym-875929a2ef2c6527e6952fe11b02ac58b04aca0a)
- [L548–555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L548-L555) `void CEditorItemMixDlg::CheckItem( int nMID, int nSID, int nNAME )` → [`CheckItem`](../../symbols/ce.md#sym-ced85810bb8cc8144fd5b83a065e1fa8bf942ede)
- [L557–695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L557-L695) `void CEditorItemMixDlg::OnBnClickedButtonItemmixSave()` → [`OnBnClickedButtonItemmixSave`](../../symbols/35.md#sym-3587edd278594916c859268123a9591081f39940)
- [L697–818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L697-L818) `void CEditorItemMixDlg::ItemMixShow( ITEM_MIX sITEMMIX, BOOL bENABLE, BOOL bADD )` → [`ItemMixShow`](../../symbols/a5.md#sym-a593e17e4bba3989f5fe4a14b3c4131fb02f2ffa)


### CEditorItemMixDlg::CEditorItemMixDlg — [L33–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L33-L38)

`CEditorItemMixDlg::CEditorItemMixDlg(CWnd* pParent /*=NULL*/) : CDialog(CEditorItemMixDlg::IDD, pParent) , m_bAdd(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L37) **assignment_expression** `m_hIcon = AfxGetApp()->LoadIcon(IDR_MAINFRAME)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L37) **call_expression** `AfxGetApp()`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L37) **call_expression** `AfxGetApp()->LoadIcon(IDR_MAINFRAME)`


### CEditorItemMixDlg::DoDataExchange — [L40–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L40-L44)

`void CEditorItemMixDlg::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L42) **call_expression** `CDialog::DoDataExchange(pDX)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L43) **call_expression** `DDX_Control(pDX, IDC_LIST_ITEMMIX, m_ListItemMix )`


### CEditorItemMixDlg::OnInitDialog — [L88–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L88-L140)

`BOOL CEditorItemMixDlg::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L90) **call_expression** `CDialog::OnInitDialog()`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L94) **call_expression** `SetIcon(m_hIcon, TRUE)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L95) **call_expression** `SetIcon(m_hIcon, FALSE)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L100) **binary_expression** `m_ListItemMix.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L100) **binary_expression** `m_ListItemMix.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L100) **call_expression** `m_ListItemMix.GetExtendedStyle()`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L100) **call_expression** `m_ListItemMix.SetExtendedStyle ( m_ListItemMix.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L101) **call_expression** `m_ListItemMix.GetClientRect ( &rectCtrl )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L102) **binary_expression** `( 15* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L102) **binary_expression** `15* ( rectCtrl.right - rectCtrl.left )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L102) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L102) **call_expression** `m_ListItemMix.InsertColumn( 0, "<string>", LVCFMT_LEFT, ( 15* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L103) **binary_expression** `( 80* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L103) **binary_expression** `80* ( rectCtrl.right - rectCtrl.left )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L103) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L103) **call_expression** `m_ListItemMix.InsertColumn( 1, "<string>", LVCFMT_LEFT, ( 80* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L104) **binary_expression** `( 5* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L104) **binary_expression** `5* ( rectCtrl.right - rectCtrl.left )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L104) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L104) **call_expression** `m_ListItemMix.InsertColumn( 2, "<string>", LVCFMT_LEFT, ( 5* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L108) **init_declarator** `szPath[MAX_PATH] = {0}`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L109) **call_expression** `::AfxGetInstanceHandle()`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L109) **call_expression** `GetModuleFileName(::AfxGetInstanceHandle(), szPath, MAX_PATH)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L110) **assignment_expression** `strAppPath = szPath`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L112) **call_expression** `strAppPath.IsEmpty()`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L112) **if_statement** `if ( !strAppPath.IsEmpty() )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L112) **unary_expression** `!strAppPath.IsEmpty()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L114) **call_expression** `strAppPath.ReverseFind ( "<string>" )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L114) **init_declarator** `dwFind = strAppPath.ReverseFind ( "<string>" )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L115) **binary_expression** `dwFind != -1`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L115) **if_statement** `if ( dwFind != -1 )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L117) **assignment_expression** `m_strAppPath = strAppPath.Left ( dwFind )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L117) **call_expression** `strAppPath.Left ( dwFind )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L119) **call_expression** `m_strAppPath.IsEmpty()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L119) **if_statement** `if ( !m_strAppPath.IsEmpty() )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L119) **unary_expression** `!m_strAppPath.IsEmpty()`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L120) **binary_expression** `m_strAppPath.GetAt(0) == "<string>"`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L120) **call_expression** `m_strAppPath.GetAt(0)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L120) **if_statement** `if ( m_strAppPath.GetAt(0) == "<string>" )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L121) **assignment_expression** `m_strAppPath = m_strAppPath.Right ( m_strAppPath.GetLength() - 1 )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L121) **binary_expression** `m_strAppPath.GetLength() - 1`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L121) **call_expression** `m_strAppPath.GetLength()`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L121) **call_expression** `m_strAppPath.Right ( m_strAppPath.GetLength() - 1 )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L123) **call_expression** `m_strAppPath.GetString()`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L123) **call_expression** `strcpy ( m_szAppPath, m_strAppPath.GetString() )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L127) **call_expression** `RANPARAM::LOAD( m_szAppPath )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L128) **call_expression** `DxResponseMan::GetInstance()`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L128) **call_expression** `DxResponseMan::GetInstance().OneTimeSceneInit ( m_szAppPath, this, RANPARAM::strFontType, RANPARAM::dwLangSet, RANPARAM::strGDIFont )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L129) **call_expression** `GMTOOL::Create ( m_szAppPath )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L131) **call_expression** `GLItemMixMan::GetInstance()`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L131) **call_expression** `GLItemMixMan::GetInstance().LoadFile( "<string>", true )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L134) **call_expression** `SetWin_Combo_Init( this, IDC_COMBO_CATEGORY, COMMENT::PRODUCT_TYPE_NAME, PRODUCT_TYPE_SIZE )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L137) **call_expression** `UpdateItemMixList()`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L139) **return_statement** `return TRUE;`


### CEditorItemMixDlg::OnPaint — [L146–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L146-L169)

`void CEditorItemMixDlg::OnPaint()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L148) **call_expression** `IsIconic()`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L148) **if_statement** `if (IsIconic())`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L150) **init_declarator** `dc(this)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L152) **call_expression** `SendMessage(WM_ICONERASEBKGND, reinterpret_cast<WPARAM>(dc.GetSafeHdc()), 0)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L152) **call_expression** `dc.GetSafeHdc()`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L152) **call_expression** `reinterpret_cast<WPARAM>(dc.GetSafeHdc())`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L155) **call_expression** `GetSystemMetrics(SM_CXICON)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L155) **init_declarator** `cxIcon = GetSystemMetrics(SM_CXICON)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L156) **call_expression** `GetSystemMetrics(SM_CYICON)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L156) **init_declarator** `cyIcon = GetSystemMetrics(SM_CYICON)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L158) **call_expression** `GetClientRect(&rect)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L159) **binary_expression** `(rect.Width() - cxIcon + 1) / 2`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L159) **binary_expression** `rect.Width() - cxIcon`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L159) **binary_expression** `rect.Width() - cxIcon + 1`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L159) **call_expression** `rect.Width()`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L159) **init_declarator** `x = (rect.Width() - cxIcon + 1) / 2`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L160) **binary_expression** `(rect.Height() - cyIcon + 1) / 2`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L160) **binary_expression** `rect.Height() - cyIcon`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L160) **binary_expression** `rect.Height() - cyIcon + 1`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L160) **call_expression** `rect.Height()`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L160) **init_declarator** `y = (rect.Height() - cyIcon + 1) / 2`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L163) **call_expression** `dc.DrawIcon(x, y, m_hIcon)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L167) **call_expression** `CDialog::OnPaint()`


### CEditorItemMixDlg::OnQueryDragIcon — [L173–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L173-L176)

`HCURSOR CEditorItemMixDlg::OnQueryDragIcon()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L175) **call_expression** `static_cast<HCURSOR>(m_hIcon)`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L175) **return_statement** `return static_cast<HCURSOR>(m_hIcon);`


### CEditorItemMixDlg::PostNcDestroy — [L178–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L178-L184)

`void CEditorItemMixDlg::PostNcDestroy()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L180) **call_expression** `GLItemMixMan::GetInstance()`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L180) **call_expression** `GLItemMixMan::GetInstance().CleanUp()`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L181) **call_expression** `DxResponseMan::GetInstance()`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L181) **call_expression** `DxResponseMan::GetInstance().FinalCleanup()`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L182) **call_expression** `GMTOOL::CleanUp ()`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L183) **call_expression** `CDialog::PostNcDestroy()`


### CEditorItemMixDlg::UpdateItemMixList — [L186–214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L186-L214)

`void CEditorItemMixDlg::UpdateItemMixList()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L188) **call_expression** `m_ListItemMix.DeleteAllItems()`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L189) **call_expression** `m_ListItemMix.SetRedraw( FALSE )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L191) **call_expression** `GLItemMixMan::GetInstance()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L191) **init_declarator** `mapItemMix = GLItemMixMan::GetInstance().m_mapKeyItemMix`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L193) **init_declarator** `nINDEX = 0`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L194) **binary_expression** `dwKey<GLItemMixMan::ITEMMIX_MAXKEY`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L194) **for_statement** `for( DWORD dwKey = 0; dwKey<GLItemMixMan::ITEMMIX_MAXKEY; ++dwKey )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L194) **init_declarator** `dwKey = 0`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L194) **update_expression** `++dwKey`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L196) **call_expression** `mapItemMix.find(dwKey)`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L196) **init_declarator** `iterpos = mapItemMix.find(dwKey)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L197) **binary_expression** `iterpos != mapItemMix.end()`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L197) **call_expression** `mapItemMix.end()`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L197) **if_statement** `if ( iterpos != mapItemMix.end() )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L199) **init_declarator** `sItemMix = (*iterpos).second`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L201) **call_expression** `_HLIB::cstringformat( "<string>", sItemMix.dwKey )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L201) **call_expression** `_HLIB::cstringformat( "<string>", sItemMix.dwKey ).GetString()`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L201) **call_expression** `m_ListItemMix.InsertItem( nINDEX, _HLIB::cstringformat( "<string>", sItemMix.dwKey ).GetString() )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L202) **call_expression** `GLItemMan::GetInstance()`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L202) **call_expression** `GLItemMan::GetInstance().GetItem( sItemMix.sResultItem.sNID )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L202) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem( sItemMix.sResultItem.sNID )`
- [L203–204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L203-L204) **call_expression** `_HLIB::cstringformat( "<string>", sItemMix.sResultItem.sNID.wMainID, sItemMix.sResultItem.sNID.wSubID, pItem? pItem->GetName(): "<string>" )`
- [L203–204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L203-L204) **call_expression** `_HLIB::cstringformat( "<string>", sItemMix.sResultItem.sNID.wMainID, sItemMix.sResultItem.sNID.wSubID, pItem? pItem->GetName(): "<string>" ).GetString()`
- [L203–204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L203-L204) **call_expression** `m_ListItemMix.SetItemText( nINDEX, 1, _HLIB::cstringformat( "<string>", sItemMix.sResultItem.sNID.wMainID, sItemMix.sResultItem.sNID.wSubID, pItem? pItem->GetName(): "<string>" ).GetString() )`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L204) **call_expression** `pItem->GetName()`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L204) **conditional_expression** `pItem? pItem->GetName(): "<string>"`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L205) **call_expression** `m_ListItemMix.SetItemData( nINDEX, sItemMix.dwKey )`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L206) **update_expression** `nINDEX ++`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L210) **call_expression** `m_ListItemMix.SetRedraw( TRUE )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L213) **call_expression** `ItemMixShow( sITEMMIX, FALSE, FALSE )`


### CEditorItemMixDlg::OnBnClickedButtonFileLoad — [L216–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L216-L232)

`void CEditorItemMixDlg::OnBnClickedButtonFileLoad()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L218) **init_declarator** `szFilter = "<string>"`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L219) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L219) **init_declarator** `dlg( TRUE, "<string>", NULL, OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this)`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L221) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = GLOGIC::GetPath ()`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L221) **call_expression** `GLOGIC::GetPath ()`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L222) **binary_expression** `dlg.DoModal() == IDOK`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L222) **call_expression** `dlg.DoModal()`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L222) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L224) **call_expression** `GLItemMixMan::GetInstance()`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L224) **call_expression** `GLItemMixMan::GetInstance().LoadFile ( dlg.GetFileName().GetString(), TRUE )`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L224) **call_expression** `dlg.GetFileName()`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L224) **call_expression** `dlg.GetFileName().GetString()`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L224) **init_declarator** `hr = GLItemMixMan::GetInstance().LoadFile ( dlg.GetFileName().GetString(), TRUE )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L225) **call_expression** `FAILED ( hr )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L225) **if_statement** `if ( FAILED ( hr ) )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L227) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L227) **call_expression** `GetSafeHwnd()`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L230) **call_expression** `UpdateItemMixList()`


### CEditorItemMixDlg::OnBnClickedButtonFileSave — [L234–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L234-L249)

`void CEditorItemMixDlg::OnBnClickedButtonFileSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L236) **init_declarator** `szFilter = "<string>"`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L237) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L237) **init_declarator** `dlg( FALSE, "<string>", NULL, OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this)`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L239) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = GLOGIC::GetPath ()`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L239) **call_expression** `GLOGIC::GetPath ()`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L240) **binary_expression** `dlg.DoModal() == IDOK`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L240) **call_expression** `dlg.DoModal()`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L240) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L242) **call_expression** `GLItemMixMan::GetInstance()`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L242) **call_expression** `GLItemMixMan::GetInstance().SaveFile ( dlg.GetFileName().GetString() )`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L242) **call_expression** `dlg.GetFileName()`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L242) **call_expression** `dlg.GetFileName().GetString()`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L242) **init_declarator** `hr = GLItemMixMan::GetInstance().SaveFile ( dlg.GetFileName().GetString() )`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L243) **call_expression** `FAILED ( hr )`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L243) **if_statement** `if ( FAILED ( hr ) )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L245) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L245) **call_expression** `GetSafeHwnd()`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L246) **return_statement** `return;`


### CEditorItemMixDlg::OnBnClickedButtonFileImport — [L251–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L251-L267)

`void CEditorItemMixDlg::OnBnClickedButtonFileImport()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L253) **init_declarator** `szFilter = "<string>"`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L254) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L254) **init_declarator** `dlg(TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this)`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L256) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = GLOGIC::GetPath ()`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L256) **call_expression** `GLOGIC::GetPath ()`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L257) **binary_expression** `dlg.DoModal() == IDOK`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L257) **call_expression** `dlg.DoModal()`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L257) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L259) **call_expression** `GLItemMixMan::GetInstance()`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L259) **call_expression** `GLItemMixMan::GetInstance().Import ( dlg.GetPathName().GetString() )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L259) **call_expression** `dlg.GetPathName()`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L259) **call_expression** `dlg.GetPathName().GetString()`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L259) **init_declarator** `hr = GLItemMixMan::GetInstance().Import ( dlg.GetPathName().GetString() )`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L260) **call_expression** `FAILED ( hr )`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L260) **if_statement** `if ( FAILED ( hr ) )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L262) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L262) **call_expression** `GetSafeHwnd()`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L265) **call_expression** `UpdateItemMixList()`


### CEditorItemMixDlg::OnBnClickedButtonItemmixAdd — [L269–293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L269-L293)

`void CEditorItemMixDlg::OnBnClickedButtonItemmixAdd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L271) **call_expression** `GLItemMixMan::GetInstance()`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L271) **init_declarator** `&mapItemMix = GLItemMixMan::GetInstance().m_mapKeyItemMix`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L273) **init_declarator** `dwNEWKEY = UINT_MAX`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L274) **binary_expression** `dwKey<GLItemMixMan::ITEMMIX_MAXKEY`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L274) **for_statement** `for( DWORD dwKey = 0; dwKey<GLItemMixMan::ITEMMIX_MAXKEY; ++dwKey )`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L274) **init_declarator** `dwKey = 0`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L274) **update_expression** `++dwKey`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L276) **call_expression** `mapItemMix.find(dwKey)`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L276) **init_declarator** `iterpos = mapItemMix.find(dwKey)`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L277) **binary_expression** `iterpos == mapItemMix.end()`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L277) **call_expression** `mapItemMix.end()`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L277) **if_statement** `if ( iterpos == mapItemMix.end() )`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L279) **assignment_expression** `dwNEWKEY = dwKey`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L280) **break_statement** `break;`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L284) **binary_expression** `dwNEWKEY == UINT_MAX`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L284) **binary_expression** `dwNEWKEY == UINT_MAX \|\| dwNEWKEY >= GLItemMixMan::ITEMMIX_MAXKEY`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L284) **binary_expression** `dwNEWKEY >= GLItemMixMan::ITEMMIX_MAXKEY`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L284) **if_statement** `if ( dwNEWKEY == UINT_MAX \|\| dwNEWKEY >= GLItemMixMan::ITEMMIX_MAXKEY )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L286) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L286) **call_expression** `GetSafeHwnd()`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L287) **return_statement** `return;`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L291) **assignment_expression** `sITEMMIX.dwKey = dwNEWKEY`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L292) **call_expression** `ItemMixShow( sITEMMIX, TRUE, TRUE )`


### CEditorItemMixDlg::OnBnClickedButtonItemmixEdit — [L295–298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L295-L298)

`void CEditorItemMixDlg::OnBnClickedButtonItemmixEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L297) **call_expression** `ItemMixEdit()`


### CEditorItemMixDlg::OnBnClickedButtonItemmixDelete — [L300–320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L300-L320)

`void CEditorItemMixDlg::OnBnClickedButtonItemmixDelete()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L302) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L302) **call_expression** `m_ListItemMix.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L302) **init_declarator** `nSelect = m_ListItemMix.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L303) **binary_expression** `nSelect == -1`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L303) **if_statement** `if( nSelect == -1 )`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L303) **return_statement** `return;`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L304) **call_expression** `m_ListItemMix.GetItemData( nSelect )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L304) **init_declarator** `dwKey = m_ListItemMix.GetItemData( nSelect )`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L306) **binary_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>", dwKey ) != IDYES`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L306) **call_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>", dwKey )`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L306) **call_expression** `GetSafeHwnd()`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L306) **if_statement** `if ( CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>", dwKey ) != IDYES )`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L307) **return_statement** `return;`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L309) **call_expression** `GLItemMixMan::GetInstance()`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L309) **init_declarator** `&mapItemMix = GLItemMixMan::GetInstance().m_mapKeyItemMix`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L310) **call_expression** `mapItemMix.find(dwKey)`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L310) **init_declarator** `iterpos = mapItemMix.find(dwKey)`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L311) **binary_expression** `iterpos != mapItemMix.end()`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L311) **call_expression** `mapItemMix.end()`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L311) **if_statement** `if ( iterpos != mapItemMix.end() )`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L313) **call_expression** `mapItemMix.erase( iterpos )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L314) **call_expression** `UpdateItemMixList()`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L317) **binary_expression** `nSelect > 1`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L317) **binary_expression** `nSelect-1`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L317) **conditional_expression** `nSelect > 1? nSelect-1:nSelect`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L317) **init_declarator** `nNewSelect = nSelect > 1? nSelect-1:nSelect`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L318) **call_expression** `m_ListItemMix.EnsureVisible( nNewSelect, TRUE )`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L319) **call_expression** `m_ListItemMix.SetItemState( nNewSelect, LVIS_SELECTED, LVIS_SELECTED )`


### CEditorItemMixDlg::OnBnClickedButtonItemmixClear — [L322–329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L322-L329)

`void CEditorItemMixDlg::OnBnClickedButtonItemmixClear()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L324) **binary_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" ) == IDYES`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L324) **call_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L324) **call_expression** `GetSafeHwnd()`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L324) **if_statement** `if ( CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" ) == IDYES )`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L326) **call_expression** `GLItemMixMan::GetInstance()`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L326) **call_expression** `GLItemMixMan::GetInstance().m_mapKeyItemMix.clear()`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L327) **call_expression** `UpdateItemMixList()`


### CEditorItemMixDlg::OnNMDblclkListItemmix — [L331–338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L331-L338)

`void CEditorItemMixDlg::OnNMDblclkListItemmix(NMHDR *pNMHDR, LRESULT *pResult)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L333) **call_expression** `reinterpret_cast<LPNMITEMACTIVATE>(pNMHDR)`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L333) **init_declarator** `pNMItemActivate = reinterpret_cast<LPNMITEMACTIVATE>(pNMHDR)`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L335) **assignment_expression** `*pResult = 0`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L337) **call_expression** `ItemMixEdit()`


### CEditorItemMixDlg::ItemMixEdit — [L340–354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L340-L354)

`void CEditorItemMixDlg::ItemMixEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L342) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L342) **call_expression** `m_ListItemMix.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L342) **init_declarator** `nSelect = m_ListItemMix.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L343) **binary_expression** `nSelect == -1`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L343) **if_statement** `if( nSelect == -1 )`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L343) **return_statement** `return;`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L344) **call_expression** `m_ListItemMix.GetItemData( nSelect )`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L344) **init_declarator** `dwKey = m_ListItemMix.GetItemData( nSelect )`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L346) **call_expression** `GLItemMixMan::GetInstance()`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L346) **init_declarator** `&mapItemMix = GLItemMixMan::GetInstance().m_mapKeyItemMix`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L347) **call_expression** `mapItemMix.find(dwKey)`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L347) **init_declarator** `iterpos = mapItemMix.find(dwKey)`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L348) **binary_expression** `iterpos != mapItemMix.end()`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L348) **call_expression** `mapItemMix.end()`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L348) **if_statement** `if ( iterpos != mapItemMix.end() )`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L351) **init_declarator** `sITEMMIX = (*iterpos).second`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L352) **call_expression** `ItemMixShow( sITEMMIX, TRUE, FALSE )`


### CEditorItemMixDlg::OnBnClickedButtonItemmixResult — [L356–368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L356-L368)

`void CEditorItemMixDlg::OnBnClickedButtonItemmixResult()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L359) **binary_expression** `dlg.DoModal() == IDOK`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L359) **call_expression** `dlg.DoModal()`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L359) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L361) **call_expression** `GLItemMan::GetInstance()`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L361) **call_expression** `GLItemMan::GetInstance().GetItem( dlg.m_sSELECTED )`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L361) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( dlg.m_sSELECTED )`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L362) **if_statement** `if ( pITEM )`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L364) **call_expression** `SetWin_Num_int( this, IDC_EDIT_MID_RESULT, dlg.m_sSELECTED.wMainID )`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L365) **call_expression** `SetWin_Num_int( this, IDC_EDIT_SID_RESULT, dlg.m_sSELECTED.wSubID )`


### CEditorItemMixDlg::OnBnClickedButtonItemmix0 — [L370–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L370-L382)

`void CEditorItemMixDlg::OnBnClickedButtonItemmix0()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L373) **binary_expression** `dlg.DoModal() == IDOK`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L373) **call_expression** `dlg.DoModal()`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L373) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L375) **call_expression** `GLItemMan::GetInstance()`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L375) **call_expression** `GLItemMan::GetInstance().GetItem( dlg.m_sSELECTED )`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L375) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( dlg.m_sSELECTED )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L376) **if_statement** `if ( pITEM )`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L378) **call_expression** `SetWin_Num_int( this, IDC_EDIT_MID_ITEMMIX_0, dlg.m_sSELECTED.wMainID )`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L379) **call_expression** `SetWin_Num_int( this, IDC_EDIT_SID_ITEMMIX_0, dlg.m_sSELECTED.wSubID )`


### CEditorItemMixDlg::OnBnClickedButtonItemmix1 — [L384–396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L384-L396)

`void CEditorItemMixDlg::OnBnClickedButtonItemmix1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L387) **binary_expression** `dlg.DoModal() == IDOK`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L387) **call_expression** `dlg.DoModal()`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L387) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L389) **call_expression** `GLItemMan::GetInstance()`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L389) **call_expression** `GLItemMan::GetInstance().GetItem( dlg.m_sSELECTED )`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L389) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( dlg.m_sSELECTED )`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L390) **if_statement** `if ( pITEM )`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L392) **call_expression** `SetWin_Num_int( this, IDC_EDIT_MID_ITEMMIX_1, dlg.m_sSELECTED.wMainID )`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L393) **call_expression** `SetWin_Num_int( this, IDC_EDIT_SID_ITEMMIX_1, dlg.m_sSELECTED.wSubID )`


### CEditorItemMixDlg::OnBnClickedButtonItemmix2 — [L398–410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L398-L410)

`void CEditorItemMixDlg::OnBnClickedButtonItemmix2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L401) **binary_expression** `dlg.DoModal() == IDOK`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L401) **call_expression** `dlg.DoModal()`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L401) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L403) **call_expression** `GLItemMan::GetInstance()`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L403) **call_expression** `GLItemMan::GetInstance().GetItem( dlg.m_sSELECTED )`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L403) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( dlg.m_sSELECTED )`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L404) **if_statement** `if ( pITEM )`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L406) **call_expression** `SetWin_Num_int( this, IDC_EDIT_MID_ITEMMIX_2, dlg.m_sSELECTED.wMainID )`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L407) **call_expression** `SetWin_Num_int( this, IDC_EDIT_SID_ITEMMIX_2, dlg.m_sSELECTED.wSubID )`


### CEditorItemMixDlg::OnBnClickedButtonItemmix3 — [L412–424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L412-L424)

`void CEditorItemMixDlg::OnBnClickedButtonItemmix3()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L415) **binary_expression** `dlg.DoModal() == IDOK`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L415) **call_expression** `dlg.DoModal()`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L415) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L417) **call_expression** `GLItemMan::GetInstance()`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L417) **call_expression** `GLItemMan::GetInstance().GetItem( dlg.m_sSELECTED )`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L417) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( dlg.m_sSELECTED )`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L418) **if_statement** `if ( pITEM )`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L420) **call_expression** `SetWin_Num_int( this, IDC_EDIT_MID_ITEMMIX_3, dlg.m_sSELECTED.wMainID )`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L421) **call_expression** `SetWin_Num_int( this, IDC_EDIT_SID_ITEMMIX_3, dlg.m_sSELECTED.wSubID )`


### CEditorItemMixDlg::OnBnClickedButtonItemmix4 — [L426–438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L426-L438)

`void CEditorItemMixDlg::OnBnClickedButtonItemmix4()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L429) **binary_expression** `dlg.DoModal() == IDOK`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L429) **call_expression** `dlg.DoModal()`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L429) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L431) **call_expression** `GLItemMan::GetInstance()`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L431) **call_expression** `GLItemMan::GetInstance().GetItem( dlg.m_sSELECTED )`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L431) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( dlg.m_sSELECTED )`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L432) **if_statement** `if ( pITEM )`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L434) **call_expression** `SetWin_Num_int( this, IDC_EDIT_MID_ITEMMIX_4, dlg.m_sSELECTED.wMainID )`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L435) **call_expression** `SetWin_Num_int( this, IDC_EDIT_SID_ITEMMIX_4, dlg.m_sSELECTED.wSubID )`


### CEditorItemMixDlg::OnBnClickedButtonItemmixDelResult — [L440–446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L440-L446)

`void CEditorItemMixDlg::OnBnClickedButtonItemmixDelResult()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L442) **init_declarator** `sID( false )`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L443) **call_expression** `SetWin_Num_int( this, IDC_EDIT_MID_RESULT, sID.wMainID )`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L444) **call_expression** `SetWin_Num_int( this, IDC_EDIT_SID_RESULT, sID.wSubID )`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L445) **call_expression** `SetWin_Num_int( this, IDC_EDIT_NUM_RESULT, 0 )`


### CEditorItemMixDlg::OnBnClickedButtonItemmixDel0 — [L448–454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L448-L454)

`void CEditorItemMixDlg::OnBnClickedButtonItemmixDel0()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L450) **init_declarator** `sID( false )`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L451) **call_expression** `SetWin_Num_int( this, IDC_EDIT_MID_ITEMMIX_0, sID.wMainID )`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L452) **call_expression** `SetWin_Num_int( this, IDC_EDIT_SID_ITEMMIX_0, sID.wSubID )`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L453) **call_expression** `SetWin_Num_int( this, IDC_EDIT_NUM_ITEMMIX_0, 0 )`


### CEditorItemMixDlg::OnBnClickedButtonItemmixDel1 — [L456–462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L456-L462)

`void CEditorItemMixDlg::OnBnClickedButtonItemmixDel1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L458) **init_declarator** `sID( false )`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L459) **call_expression** `SetWin_Num_int( this, IDC_EDIT_MID_ITEMMIX_1, sID.wMainID )`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L460) **call_expression** `SetWin_Num_int( this, IDC_EDIT_SID_ITEMMIX_1, sID.wSubID )`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L461) **call_expression** `SetWin_Num_int( this, IDC_EDIT_NUM_ITEMMIX_1, 0 )`


### CEditorItemMixDlg::OnBnClickedButtonItemmixDel2 — [L464–470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L464-L470)

`void CEditorItemMixDlg::OnBnClickedButtonItemmixDel2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L466) **init_declarator** `sID( false )`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L467) **call_expression** `SetWin_Num_int( this, IDC_EDIT_MID_ITEMMIX_2, sID.wMainID )`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L468) **call_expression** `SetWin_Num_int( this, IDC_EDIT_SID_ITEMMIX_2, sID.wSubID )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L469) **call_expression** `SetWin_Num_int( this, IDC_EDIT_NUM_ITEMMIX_2, 0 )`


### CEditorItemMixDlg::OnBnClickedButtonItemmixDel3 — [L472–478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L472-L478)

`void CEditorItemMixDlg::OnBnClickedButtonItemmixDel3()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L474) **init_declarator** `sID( false )`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L475) **call_expression** `SetWin_Num_int( this, IDC_EDIT_MID_ITEMMIX_3, sID.wMainID )`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L476) **call_expression** `SetWin_Num_int( this, IDC_EDIT_SID_ITEMMIX_3, sID.wSubID )`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L477) **call_expression** `SetWin_Num_int( this, IDC_EDIT_NUM_ITEMMIX_3, 0 )`


### CEditorItemMixDlg::OnBnClickedButtonItemmixDel4 — [L480–486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L480-L486)

`void CEditorItemMixDlg::OnBnClickedButtonItemmixDel4()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L482) **init_declarator** `sID( false )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L483) **call_expression** `SetWin_Num_int( this, IDC_EDIT_MID_ITEMMIX_4, sID.wMainID )`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L484) **call_expression** `SetWin_Num_int( this, IDC_EDIT_SID_ITEMMIX_4, sID.wSubID )`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L485) **call_expression** `SetWin_Num_int( this, IDC_EDIT_NUM_ITEMMIX_4, 0 )`


### CEditorItemMixDlg::OnEnChangeEditMidResult — [L488–491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L488-L491)

`void CEditorItemMixDlg::OnEnChangeEditMidResult()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L490) **call_expression** `CheckItem( IDC_EDIT_MID_RESULT, IDC_EDIT_SID_RESULT, IDC_EDIT_NAME_RESULT )`


### CEditorItemMixDlg::OnEnChangeEditSidResult — [L493–496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L493-L496)

`void CEditorItemMixDlg::OnEnChangeEditSidResult()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L495) **call_expression** `CheckItem( IDC_EDIT_MID_RESULT, IDC_EDIT_SID_RESULT, IDC_EDIT_NAME_RESULT )`


### CEditorItemMixDlg::OnEnChangeEditMidItemmix0 — [L498–501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L498-L501)

`void CEditorItemMixDlg::OnEnChangeEditMidItemmix0()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L500) **call_expression** `CheckItem( IDC_EDIT_MID_ITEMMIX_0, IDC_EDIT_SID_ITEMMIX_0, IDC_EDIT_NAME_ITEMMIX_0 )`


### CEditorItemMixDlg::OnEnChangeEditSidItemmix0 — [L503–506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L503-L506)

`void CEditorItemMixDlg::OnEnChangeEditSidItemmix0()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L505) **call_expression** `CheckItem( IDC_EDIT_MID_ITEMMIX_0, IDC_EDIT_SID_ITEMMIX_0, IDC_EDIT_NAME_ITEMMIX_0 )`


### CEditorItemMixDlg::OnEnChangeEditMidItemmix1 — [L508–511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L508-L511)

`void CEditorItemMixDlg::OnEnChangeEditMidItemmix1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L510) **call_expression** `CheckItem( IDC_EDIT_MID_ITEMMIX_1, IDC_EDIT_SID_ITEMMIX_1, IDC_EDIT_NAME_ITEMMIX_1 )`


### CEditorItemMixDlg::OnEnChangeEditSidItemmix1 — [L513–516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L513-L516)

`void CEditorItemMixDlg::OnEnChangeEditSidItemmix1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L515) **call_expression** `CheckItem( IDC_EDIT_MID_ITEMMIX_1, IDC_EDIT_SID_ITEMMIX_1, IDC_EDIT_NAME_ITEMMIX_1 )`


### CEditorItemMixDlg::OnEnChangeEditMidItemmix2 — [L518–521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L518-L521)

`void CEditorItemMixDlg::OnEnChangeEditMidItemmix2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L520) **call_expression** `CheckItem( IDC_EDIT_MID_ITEMMIX_2, IDC_EDIT_SID_ITEMMIX_2, IDC_EDIT_NAME_ITEMMIX_2 )`


### CEditorItemMixDlg::OnEnChangeEditSidItemmix2 — [L523–526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L523-L526)

`void CEditorItemMixDlg::OnEnChangeEditSidItemmix2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L525) **call_expression** `CheckItem( IDC_EDIT_MID_ITEMMIX_2, IDC_EDIT_SID_ITEMMIX_2, IDC_EDIT_NAME_ITEMMIX_2 )`


### CEditorItemMixDlg::OnEnChangeEditMidItemmix3 — [L528–531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L528-L531)

`void CEditorItemMixDlg::OnEnChangeEditMidItemmix3()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L530) **call_expression** `CheckItem( IDC_EDIT_MID_ITEMMIX_3, IDC_EDIT_SID_ITEMMIX_3, IDC_EDIT_NAME_ITEMMIX_3 )`


### CEditorItemMixDlg::OnEnChangeEditSidItemmix3 — [L533–536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L533-L536)

`void CEditorItemMixDlg::OnEnChangeEditSidItemmix3()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L535) **call_expression** `CheckItem( IDC_EDIT_MID_ITEMMIX_3, IDC_EDIT_SID_ITEMMIX_3, IDC_EDIT_NAME_ITEMMIX_3 )`


### CEditorItemMixDlg::OnEnChangeEditMidItemmix4 — [L538–541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L538-L541)

`void CEditorItemMixDlg::OnEnChangeEditMidItemmix4()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L540) **call_expression** `CheckItem( IDC_EDIT_MID_ITEMMIX_4, IDC_EDIT_SID_ITEMMIX_4, IDC_EDIT_NAME_ITEMMIX_4 )`


### CEditorItemMixDlg::OnEnChangeEditSidItemmix4 — [L543–546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L543-L546)

`void CEditorItemMixDlg::OnEnChangeEditSidItemmix4()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L545) **call_expression** `CheckItem( IDC_EDIT_MID_ITEMMIX_4, IDC_EDIT_SID_ITEMMIX_4, IDC_EDIT_NAME_ITEMMIX_4 )`


### CEditorItemMixDlg::CheckItem — [L548–555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L548-L555)

`void CEditorItemMixDlg::CheckItem( int nMID, int nSID, int nNAME )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L550) **call_expression** `GetWin_Num_int( this, nMID )`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L550) **init_declarator** `wMID = GetWin_Num_int( this, nMID )`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L551) **call_expression** `GetWin_Num_int( this, nSID )`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L551) **init_declarator** `wSID = GetWin_Num_int( this, nSID )`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L553) **call_expression** `GLItemMan::GetInstance()`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L553) **call_expression** `GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L553) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L554) **call_expression** `SetWin_Text( this, nNAME, pItem? pItem->GetName():"<string>" )`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L554) **call_expression** `pItem->GetName()`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L554) **conditional_expression** `pItem? pItem->GetName():"<string>"`


### CEditorItemMixDlg::OnBnClickedButtonItemmixSave — [L557–695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L557-L695)

`void CEditorItemMixDlg::OnBnClickedButtonItemmixSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L560) **assignment_expression** `sITEMMIX.dwKey = GetWin_Num_int( this, IDC_EDIT_ITEMMIX_ID )`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L560) **call_expression** `GetWin_Num_int( this, IDC_EDIT_ITEMMIX_ID )`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L561) **assignment_expression** `sITEMMIX.dwRate = GetWin_Num_int( this, IDC_EDIT_ITEMMIX_RATE )`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L561) **call_expression** `GetWin_Num_int( this, IDC_EDIT_ITEMMIX_RATE )`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L562) **assignment_expression** `sITEMMIX.dwPrice = GetWin_Num_int( this, IDC_EDIT_ITEMMIX_PRICE )`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L562) **call_expression** `GetWin_Num_int( this, IDC_EDIT_ITEMMIX_PRICE )`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L564) **assignment_expression** `sITEMMIX.sResultItem.sNID.wMainID = GetWin_Num_int( this, IDC_EDIT_MID_RESULT )`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L564) **call_expression** `GetWin_Num_int( this, IDC_EDIT_MID_RESULT )`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L565) **assignment_expression** `sITEMMIX.sResultItem.sNID.wSubID = GetWin_Num_int( this, IDC_EDIT_SID_RESULT )`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L565) **call_expression** `GetWin_Num_int( this, IDC_EDIT_SID_RESULT )`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L566) **assignment_expression** `sITEMMIX.sResultItem.nNum = (BYTE)GetWin_Num_int( this, IDC_EDIT_NUM_RESULT )`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L566) **call_expression** `GetWin_Num_int( this, IDC_EDIT_NUM_RESULT )`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L566) **cast_expression** `(BYTE)GetWin_Num_int( this, IDC_EDIT_NUM_RESULT )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L568) **assignment_expression** `sITEMMIX.sMeterialItem[0].sNID.wMainID = GetWin_Num_int( this, IDC_EDIT_MID_ITEMMIX_0 )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L568) **call_expression** `GetWin_Num_int( this, IDC_EDIT_MID_ITEMMIX_0 )`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L569) **assignment_expression** `sITEMMIX.sMeterialItem[0].sNID.wSubID = GetWin_Num_int( this, IDC_EDIT_SID_ITEMMIX_0 )`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L569) **call_expression** `GetWin_Num_int( this, IDC_EDIT_SID_ITEMMIX_0 )`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L570) **assignment_expression** `sITEMMIX.sMeterialItem[0].nNum = (BYTE)GetWin_Num_int( this, IDC_EDIT_NUM_ITEMMIX_0 )`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L570) **call_expression** `GetWin_Num_int( this, IDC_EDIT_NUM_ITEMMIX_0 )`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L570) **cast_expression** `(BYTE)GetWin_Num_int( this, IDC_EDIT_NUM_ITEMMIX_0 )`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L572) **assignment_expression** `sITEMMIX.sMeterialItem[1].sNID.wMainID = GetWin_Num_int( this, IDC_EDIT_MID_ITEMMIX_1 )`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L572) **call_expression** `GetWin_Num_int( this, IDC_EDIT_MID_ITEMMIX_1 )`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L573) **assignment_expression** `sITEMMIX.sMeterialItem[1].sNID.wSubID = GetWin_Num_int( this, IDC_EDIT_SID_ITEMMIX_1 )`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L573) **call_expression** `GetWin_Num_int( this, IDC_EDIT_SID_ITEMMIX_1 )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L574) **assignment_expression** `sITEMMIX.sMeterialItem[1].nNum = (BYTE)GetWin_Num_int( this, IDC_EDIT_NUM_ITEMMIX_1 )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L574) **call_expression** `GetWin_Num_int( this, IDC_EDIT_NUM_ITEMMIX_1 )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L574) **cast_expression** `(BYTE)GetWin_Num_int( this, IDC_EDIT_NUM_ITEMMIX_1 )`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L576) **assignment_expression** `sITEMMIX.sMeterialItem[2].sNID.wMainID = GetWin_Num_int( this, IDC_EDIT_MID_ITEMMIX_2 )`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L576) **call_expression** `GetWin_Num_int( this, IDC_EDIT_MID_ITEMMIX_2 )`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L577) **assignment_expression** `sITEMMIX.sMeterialItem[2].sNID.wSubID = GetWin_Num_int( this, IDC_EDIT_SID_ITEMMIX_2 )`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L577) **call_expression** `GetWin_Num_int( this, IDC_EDIT_SID_ITEMMIX_2 )`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L578) **assignment_expression** `sITEMMIX.sMeterialItem[2].nNum = (BYTE)GetWin_Num_int( this, IDC_EDIT_NUM_ITEMMIX_2 )`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L578) **call_expression** `GetWin_Num_int( this, IDC_EDIT_NUM_ITEMMIX_2 )`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L578) **cast_expression** `(BYTE)GetWin_Num_int( this, IDC_EDIT_NUM_ITEMMIX_2 )`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L580) **assignment_expression** `sITEMMIX.sMeterialItem[3].sNID.wMainID = GetWin_Num_int( this, IDC_EDIT_MID_ITEMMIX_3 )`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L580) **call_expression** `GetWin_Num_int( this, IDC_EDIT_MID_ITEMMIX_3 )`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L581) **assignment_expression** `sITEMMIX.sMeterialItem[3].sNID.wSubID = GetWin_Num_int( this, IDC_EDIT_SID_ITEMMIX_3 )`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L581) **call_expression** `GetWin_Num_int( this, IDC_EDIT_SID_ITEMMIX_3 )`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L582) **assignment_expression** `sITEMMIX.sMeterialItem[3].nNum = (BYTE)GetWin_Num_int( this, IDC_EDIT_NUM_ITEMMIX_3 )`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L582) **call_expression** `GetWin_Num_int( this, IDC_EDIT_NUM_ITEMMIX_3 )`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L582) **cast_expression** `(BYTE)GetWin_Num_int( this, IDC_EDIT_NUM_ITEMMIX_3 )`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L584) **assignment_expression** `sITEMMIX.sMeterialItem[4].sNID.wMainID = GetWin_Num_int( this, IDC_EDIT_MID_ITEMMIX_4 )`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L584) **call_expression** `GetWin_Num_int( this, IDC_EDIT_MID_ITEMMIX_4 )`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L585) **assignment_expression** `sITEMMIX.sMeterialItem[4].sNID.wSubID = GetWin_Num_int( this, IDC_EDIT_SID_ITEMMIX_4 )`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L585) **call_expression** `GetWin_Num_int( this, IDC_EDIT_SID_ITEMMIX_4 )`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L586) **assignment_expression** `sITEMMIX.sMeterialItem[4].nNum = (BYTE)GetWin_Num_int( this, IDC_EDIT_NUM_ITEMMIX_4 )`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L586) **call_expression** `GetWin_Num_int( this, IDC_EDIT_NUM_ITEMMIX_4 )`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L586) **cast_expression** `(BYTE)GetWin_Num_int( this, IDC_EDIT_NUM_ITEMMIX_4 )`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L589) **assignment_expression** `sITEMMIX.wCategory = GetWin_Combo_Sel ( this, IDC_COMBO_CATEGORY )`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L589) **call_expression** `GetWin_Combo_Sel ( this, IDC_COMBO_CATEGORY )`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L590) **assignment_expression** `sITEMMIX.fTime = GetWin_Num_float( this, IDC_EDIT_DATA_TIME )`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L590) **call_expression** `GetWin_Num_float( this, IDC_EDIT_DATA_TIME )`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L591) **assignment_expression** `sITEMMIX.wLevelReq = GetWin_Num_int( this, IDC_EDIT_DATA_LEVEL )`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L591) **call_expression** `GetWin_Num_int( this, IDC_EDIT_DATA_LEVEL )`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L593) **assignment_expression** `sITEMMIX.dwData1 = GetWin_Num_int( this, IDC_EDIT_DATA_3 )`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L593) **call_expression** `GetWin_Num_int( this, IDC_EDIT_DATA_3 )`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L594) **assignment_expression** `sITEMMIX.dwData2 = GetWin_Num_int( this, IDC_EDIT_DATA_4 )`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L594) **call_expression** `GetWin_Num_int( this, IDC_EDIT_DATA_4 )`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L595) **assignment_expression** `sITEMMIX.nData1 = GetWin_Num_int( this, IDC_EDIT_DATA_5 )`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L595) **call_expression** `GetWin_Num_int( this, IDC_EDIT_DATA_5 )`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L596) **assignment_expression** `sITEMMIX.nData2 = GetWin_Num_int( this, IDC_EDIT_DATA_6 )`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L596) **call_expression** `GetWin_Num_int( this, IDC_EDIT_DATA_6 )`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L597) **assignment_expression** `sITEMMIX.wData1 = GetWin_Num_int( this, IDC_EDIT_DATA_9 )`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L597) **call_expression** `GetWin_Num_int( this, IDC_EDIT_DATA_9 )`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L598) **assignment_expression** `sITEMMIX.wData2 = GetWin_Num_int( this, IDC_EDIT_DATA_10 )`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L598) **call_expression** `GetWin_Num_int( this, IDC_EDIT_DATA_10 )`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L599) **assignment_expression** `sITEMMIX.wData3 = GetWin_Num_int( this, IDC_EDIT_DATA_11 )`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L599) **call_expression** `GetWin_Num_int( this, IDC_EDIT_DATA_11 )`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L601) **assignment_expression** `sITEMMIX.cDAMAGE = (BYTE)GetWin_Num_int( this, IDC_EDIT_DATA_ITEM_ATT )`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L601) **call_expression** `GetWin_Num_int( this, IDC_EDIT_DATA_ITEM_ATT )`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L601) **cast_expression** `(BYTE)GetWin_Num_int( this, IDC_EDIT_DATA_ITEM_ATT )`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L602) **assignment_expression** `sITEMMIX.cDEFENSE = (BYTE)GetWin_Num_int( this, IDC_EDIT_DATA_ITEM_DEF )`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L602) **call_expression** `GetWin_Num_int( this, IDC_EDIT_DATA_ITEM_DEF )`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L602) **cast_expression** `(BYTE)GetWin_Num_int( this, IDC_EDIT_DATA_ITEM_DEF )`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L603) **assignment_expression** `sITEMMIX.cRESIST_FIRE = (BYTE)GetWin_Num_int( this, IDC_EDIT_DATA_ITEM_RES_FIRE )`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L603) **call_expression** `GetWin_Num_int( this, IDC_EDIT_DATA_ITEM_RES_FIRE )`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L603) **cast_expression** `(BYTE)GetWin_Num_int( this, IDC_EDIT_DATA_ITEM_RES_FIRE )`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L604) **assignment_expression** `sITEMMIX.cRESIST_ICE = (BYTE)GetWin_Num_int( this, IDC_EDIT_DATA_ITEM_RES_ICE )`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L604) **call_expression** `GetWin_Num_int( this, IDC_EDIT_DATA_ITEM_RES_ICE )`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L604) **cast_expression** `(BYTE)GetWin_Num_int( this, IDC_EDIT_DATA_ITEM_RES_ICE )`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L605) **assignment_expression** `sITEMMIX.cRESIST_ELEC = (BYTE)GetWin_Num_int( this, IDC_EDIT_DATA_ITEM_RES_ELECT )`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L605) **call_expression** `GetWin_Num_int( this, IDC_EDIT_DATA_ITEM_RES_ELECT )`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L605) **cast_expression** `(BYTE)GetWin_Num_int( this, IDC_EDIT_DATA_ITEM_RES_ELECT )`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L606) **assignment_expression** `sITEMMIX.cRESIST_POISON = (BYTE)GetWin_Num_int( this, IDC_EDIT_DATA_ITEM_RES_POISON )`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L606) **call_expression** `GetWin_Num_int( this, IDC_EDIT_DATA_ITEM_RES_POISON )`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L606) **cast_expression** `(BYTE)GetWin_Num_int( this, IDC_EDIT_DATA_ITEM_RES_POISON )`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L607) **assignment_expression** `sITEMMIX.cRESIST_SPIRIT = (BYTE)GetWin_Num_int( this, IDC_EDIT_DATA_ITEM_RES_SPIRIT )`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L607) **call_expression** `GetWin_Num_int( this, IDC_EDIT_DATA_ITEM_RES_SPIRIT )`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L607) **cast_expression** `(BYTE)GetWin_Num_int( this, IDC_EDIT_DATA_ITEM_RES_SPIRIT )`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L608) **assignment_expression** `sITEMMIX.bGenerateRandomValue = GetWin_Check( this, IDC_CHECK_GENERATE_RANDOM_OPTION )`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L608) **call_expression** `GetWin_Check( this, IDC_CHECK_GENERATE_RANDOM_OPTION )`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L611) **binary_expression** `sITEMMIX.dwKey == UINT_MAX`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L611) **binary_expression** `sITEMMIX.dwKey == UINT_MAX \|\| sITEMMIX.dwKey >= GLItemMixMan::ITEMMIX_MAXKEY`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L611) **binary_expression** `sITEMMIX.dwKey >= GLItemMixMan::ITEMMIX_MAXKEY`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L611) **if_statement** `if ( sITEMMIX.dwKey == UINT_MAX \|\| sITEMMIX.dwKey >= GLItemMixMan::ITEMMIX_MAXKEY )`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L613) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", sITEMMIX.dwKey )`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L613) **call_expression** `GetSafeHwnd()`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L614) **return_statement** `return;`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L617) **call_expression** `GLItemMan::GetInstance()`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L617) **call_expression** `GLItemMan::GetInstance().GetItem( sITEMMIX.sResultItem.sNID )`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L617) **init_declarator** `* pItemResult = GLItemMan::GetInstance().GetItem( sITEMMIX.sResultItem.sNID )`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L618) **if_statement** `if ( pItemResult )`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L620) **binary_expression** `sITEMMIX.sResultItem.nNum <= 0`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L620) **if_statement** `if ( sITEMMIX.sResultItem.nNum <= 0 )`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L622) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>")`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L622) **call_expression** `GetSafeHwnd()`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L623) **return_statement** `return;`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L626) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", sITEMMIX.sResultItem.sNID.wMainID, sITEMMIX.sResultItem.sNID.wSubID )`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L626) **call_expression** `GetSafeHwnd()`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L627) **return_statement** `return;`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L630) **init_declarator** `nMaterials = 0`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L631) **binary_expression** `i<ITEMMIX_ITEMNUM`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L631) **for_statement** `for( int i=0; i<ITEMMIX_ITEMNUM; ++i )`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L631) **init_declarator** `i=0`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L631) **update_expression** `++i`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L633) **call_expression** `GLItemMan::GetInstance()`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L633) **call_expression** `GLItemMan::GetInstance().GetItem( sITEMMIX.sMeterialItem[i].sNID )`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L633) **init_declarator** `* pItemMaterial = GLItemMan::GetInstance().GetItem( sITEMMIX.sMeterialItem[i].sNID )`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L634) **if_statement** `if ( pItemMaterial )`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L636) **update_expression** `nMaterials ++`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L638) **binary_expression** `sITEMMIX.sMeterialItem[i].nNum <= 0`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L638) **if_statement** `if ( sITEMMIX.sMeterialItem[i].nNum <= 0 )`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L640) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", i )`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L640) **call_expression** `GetSafeHwnd()`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L641) **return_statement** `return;`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L652) **call_expression** `GLItemMixMan::GetInstance()`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L652) **call_expression** `GLItemMixMan::GetInstance().SortMeterialItem( sITEMMIX )`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L654) **call_expression** `GLItemMixMan::GetInstance()`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L654) **init_declarator** `&mapItemMix = GLItemMixMan::GetInstance().m_mapKeyItemMix`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L656) **if_statement** `if ( m_bAdd )`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L658) **call_expression** `mapItemMix.find(sITEMMIX.dwKey)`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L658) **init_declarator** `iterpos = mapItemMix.find(sITEMMIX.dwKey)`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L659) **binary_expression** `iterpos != mapItemMix.end()`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L659) **call_expression** `mapItemMix.end()`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L659) **if_statement** `if ( iterpos != mapItemMix.end() )`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L661) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", sITEMMIX.dwKey )`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L661) **call_expression** `GetSafeHwnd()`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L662) **return_statement** `return;`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L665) **call_expression** `GLItemMixMan::GetInstance()`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L665) **call_expression** `GLItemMixMan::GetInstance().insert( sITEMMIX )`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L666) **call_expression** `UpdateItemMixList()`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L667) **call_expression** `ItemMixShow( sITEMMIX, TRUE, FALSE )`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L671) **call_expression** `mapItemMix.find(sITEMMIX.dwKey)`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L671) **init_declarator** `iterpos = mapItemMix.find(sITEMMIX.dwKey)`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L672) **binary_expression** `iterpos != mapItemMix.end()`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L672) **call_expression** `mapItemMix.end()`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L672) **if_statement** `if ( iterpos != mapItemMix.end() )`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L674) **init_declarator** `* pITEMMIX = &(*iterpos).second`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L675) **assignment_expression** `*pITEMMIX = sITEMMIX`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L677) **call_expression** `UpdateItemMixList()`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L678) **call_expression** `ItemMixShow( *pITEMMIX, TRUE, FALSE )`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L680) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", sITEMMIX.dwKey )`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L680) **call_expression** `GetSafeHwnd()`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L686) **binary_expression** `nItem < m_ListItemMix.GetItemCount()`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L686) **call_expression** `m_ListItemMix.GetItemCount()`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L686) **for_statement** `for( int nItem = 0; nItem < m_ListItemMix.GetItemCount(); nItem++)`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L686) **init_declarator** `nItem = 0`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L686) **update_expression** `nItem++`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L688) **call_expression** `m_ListItemMix.GetItemData( nItem )`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L688) **init_declarator** `dwID = m_ListItemMix.GetItemData( nItem )`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L689) **binary_expression** `dwID == sITEMMIX.dwKey`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L689) **if_statement** `if( dwID == sITEMMIX.dwKey )`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L691) **call_expression** `m_ListItemMix.EnsureVisible( nItem, TRUE )`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L692) **call_expression** `m_ListItemMix.SetItemState( nItem, LVIS_SELECTED, LVIS_SELECTED )`


### CEditorItemMixDlg::ItemMixShow — [L697–818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L697-L818)

`void CEditorItemMixDlg::ItemMixShow( ITEM_MIX sITEMMIX, BOOL bENABLE, BOOL bADD )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L699) **assignment_expression** `m_bAdd = bADD`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L701) **call_expression** `SetWin_Num_int( this, IDC_EDIT_ITEMMIX_ID, sITEMMIX.dwKey )`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L702) **call_expression** `SetWin_Num_int( this, IDC_EDIT_ITEMMIX_RATE, sITEMMIX.dwRate )`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L703) **call_expression** `SetWin_Num_int( this, IDC_EDIT_ITEMMIX_PRICE, sITEMMIX.dwPrice )`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L705) **call_expression** `SetWin_Num_int( this, IDC_EDIT_MID_RESULT, sITEMMIX.sResultItem.sNID.wMainID )`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L706) **call_expression** `SetWin_Num_int( this, IDC_EDIT_SID_RESULT, sITEMMIX.sResultItem.sNID.wSubID )`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L707) **call_expression** `SetWin_Num_int( this, IDC_EDIT_NUM_RESULT, sITEMMIX.sResultItem.nNum )`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L709) **call_expression** `SetWin_Num_int( this, IDC_EDIT_MID_ITEMMIX_0, sITEMMIX.sMeterialItem[0].sNID.wMainID )`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L710) **call_expression** `SetWin_Num_int( this, IDC_EDIT_SID_ITEMMIX_0, sITEMMIX.sMeterialItem[0].sNID.wSubID )`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L711) **call_expression** `SetWin_Num_int( this, IDC_EDIT_NUM_ITEMMIX_0, sITEMMIX.sMeterialItem[0].nNum )`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L713) **call_expression** `SetWin_Num_int( this, IDC_EDIT_MID_ITEMMIX_1, sITEMMIX.sMeterialItem[1].sNID.wMainID )`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L714) **call_expression** `SetWin_Num_int( this, IDC_EDIT_SID_ITEMMIX_1, sITEMMIX.sMeterialItem[1].sNID.wSubID )`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L715) **call_expression** `SetWin_Num_int( this, IDC_EDIT_NUM_ITEMMIX_1, sITEMMIX.sMeterialItem[1].nNum )`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L717) **call_expression** `SetWin_Num_int( this, IDC_EDIT_MID_ITEMMIX_2, sITEMMIX.sMeterialItem[2].sNID.wMainID )`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L718) **call_expression** `SetWin_Num_int( this, IDC_EDIT_SID_ITEMMIX_2, sITEMMIX.sMeterialItem[2].sNID.wSubID )`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L719) **call_expression** `SetWin_Num_int( this, IDC_EDIT_NUM_ITEMMIX_2, sITEMMIX.sMeterialItem[2].nNum )`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L721) **call_expression** `SetWin_Num_int( this, IDC_EDIT_MID_ITEMMIX_3, sITEMMIX.sMeterialItem[3].sNID.wMainID )`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L722) **call_expression** `SetWin_Num_int( this, IDC_EDIT_SID_ITEMMIX_3, sITEMMIX.sMeterialItem[3].sNID.wSubID )`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L723) **call_expression** `SetWin_Num_int( this, IDC_EDIT_NUM_ITEMMIX_3, sITEMMIX.sMeterialItem[3].nNum )`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L725) **call_expression** `SetWin_Num_int( this, IDC_EDIT_MID_ITEMMIX_4, sITEMMIX.sMeterialItem[4].sNID.wMainID )`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L726) **call_expression** `SetWin_Num_int( this, IDC_EDIT_SID_ITEMMIX_4, sITEMMIX.sMeterialItem[4].sNID.wSubID )`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L727) **call_expression** `SetWin_Num_int( this, IDC_EDIT_NUM_ITEMMIX_4, sITEMMIX.sMeterialItem[4].nNum )`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L730) **binary_expression** `bENABLE && m_bAdd`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L730) **call_expression** `SetWin_Enable( this, IDC_EDIT_ITEMMIX_ID, bENABLE && m_bAdd )`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L731) **call_expression** `SetWin_Enable( this, IDC_EDIT_ITEMMIX_RATE, bENABLE )`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L732) **call_expression** `SetWin_Enable( this, IDC_EDIT_ITEMMIX_PRICE, bENABLE )`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L734) **call_expression** `SetWin_Enable( this, IDC_EDIT_MID_RESULT, bENABLE )`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L735) **call_expression** `SetWin_Enable( this, IDC_EDIT_SID_RESULT, bENABLE )`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L736) **call_expression** `SetWin_Enable( this, IDC_EDIT_NUM_RESULT, bENABLE )`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L738) **call_expression** `SetWin_Enable( this, IDC_EDIT_MID_ITEMMIX_0, bENABLE )`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L739) **call_expression** `SetWin_Enable( this, IDC_EDIT_SID_ITEMMIX_0, bENABLE )`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L740) **call_expression** `SetWin_Enable( this, IDC_EDIT_NUM_ITEMMIX_0, bENABLE )`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L742) **call_expression** `SetWin_Enable( this, IDC_EDIT_MID_ITEMMIX_1, bENABLE )`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L743) **call_expression** `SetWin_Enable( this, IDC_EDIT_SID_ITEMMIX_1, bENABLE )`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L744) **call_expression** `SetWin_Enable( this, IDC_EDIT_NUM_ITEMMIX_1, bENABLE )`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L746) **call_expression** `SetWin_Enable( this, IDC_EDIT_MID_ITEMMIX_2, bENABLE )`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L747) **call_expression** `SetWin_Enable( this, IDC_EDIT_SID_ITEMMIX_2, bENABLE )`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L748) **call_expression** `SetWin_Enable( this, IDC_EDIT_NUM_ITEMMIX_2, bENABLE )`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L750) **call_expression** `SetWin_Enable( this, IDC_EDIT_MID_ITEMMIX_3, bENABLE )`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L751) **call_expression** `SetWin_Enable( this, IDC_EDIT_SID_ITEMMIX_3, bENABLE )`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L752) **call_expression** `SetWin_Enable( this, IDC_EDIT_NUM_ITEMMIX_3, bENABLE )`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L754) **call_expression** `SetWin_Enable( this, IDC_EDIT_MID_ITEMMIX_4, bENABLE )`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L755) **call_expression** `SetWin_Enable( this, IDC_EDIT_SID_ITEMMIX_4, bENABLE )`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L756) **call_expression** `SetWin_Enable( this, IDC_EDIT_NUM_ITEMMIX_4, bENABLE )`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L759) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ITEMMIX_RESULT, bENABLE )`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L760) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ITEMMIX_0, bENABLE )`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L761) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ITEMMIX_1, bENABLE )`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L762) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ITEMMIX_2, bENABLE )`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L763) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ITEMMIX_3, bENABLE )`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L764) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ITEMMIX_4, bENABLE )`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L766) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ITEMMIX_DEL_RESULT, bENABLE )`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L767) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ITEMMIX_DEL_0, bENABLE )`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L768) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ITEMMIX_DEL_1, bENABLE )`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L769) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ITEMMIX_DEL_2, bENABLE )`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L770) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ITEMMIX_DEL_3, bENABLE )`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L771) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ITEMMIX_DEL_4, bENABLE )`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L773) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ITEMMIX_SAVE, bENABLE )`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L776) **call_expression** `SetWin_Enable( this, IDC_COMBO_CATEGORY, bENABLE )`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L777) **call_expression** `SetWin_Enable( this, IDC_EDIT_DATA_TIME, bENABLE )`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L778) **call_expression** `SetWin_Enable( this, IDC_EDIT_DATA_LEVEL, bENABLE )`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L780) **call_expression** `SetWin_Combo_Sel ( this, IDC_COMBO_CATEGORY, (int)sITEMMIX.wCategory )`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L780) **cast_expression** `(int)sITEMMIX.wCategory`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L781) **call_expression** `SetWin_Num_float( this, IDC_EDIT_DATA_TIME, sITEMMIX.fTime )`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L782) **call_expression** `SetWin_Num_int( this, IDC_EDIT_DATA_LEVEL, sITEMMIX.wLevelReq )`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L785) **call_expression** `SetWin_Enable( this, IDC_EDIT_DATA_3, bENABLE )`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L786) **call_expression** `SetWin_Enable( this, IDC_EDIT_DATA_4, bENABLE )`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L787) **call_expression** `SetWin_Enable( this, IDC_EDIT_DATA_5, bENABLE )`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L788) **call_expression** `SetWin_Enable( this, IDC_EDIT_DATA_6, bENABLE )`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L789) **call_expression** `SetWin_Enable( this, IDC_EDIT_DATA_9, bENABLE )`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L790) **call_expression** `SetWin_Enable( this, IDC_EDIT_DATA_10, bENABLE )`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L791) **call_expression** `SetWin_Enable( this, IDC_EDIT_DATA_11, bENABLE )`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L793) **call_expression** `SetWin_Num_int( this, IDC_EDIT_DATA_3, sITEMMIX.dwData1 )`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L794) **call_expression** `SetWin_Num_int( this, IDC_EDIT_DATA_4, sITEMMIX.dwData2 )`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L795) **call_expression** `SetWin_Num_int( this, IDC_EDIT_DATA_5, sITEMMIX.nData1 )`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L796) **call_expression** `SetWin_Num_int( this, IDC_EDIT_DATA_6, sITEMMIX.nData2 )`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L797) **call_expression** `SetWin_Num_int( this, IDC_EDIT_DATA_9, sITEMMIX.wData1 )`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L798) **call_expression** `SetWin_Num_int( this, IDC_EDIT_DATA_10, sITEMMIX.wData2 )`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L799) **call_expression** `SetWin_Num_int( this, IDC_EDIT_DATA_11, sITEMMIX.wData3 )`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L801) **call_expression** `SetWin_Enable( this, IDC_EDIT_DATA_ITEM_ATT, bENABLE )`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L802) **call_expression** `SetWin_Enable( this, IDC_EDIT_DATA_ITEM_DEF, bENABLE )`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L803) **call_expression** `SetWin_Enable( this, IDC_EDIT_DATA_ITEM_RES_FIRE, bENABLE )`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L804) **call_expression** `SetWin_Enable( this, IDC_EDIT_DATA_ITEM_RES_ICE, bENABLE )`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L805) **call_expression** `SetWin_Enable( this, IDC_EDIT_DATA_ITEM_RES_ELECT, bENABLE )`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L806) **call_expression** `SetWin_Enable( this, IDC_EDIT_DATA_ITEM_RES_POISON, bENABLE )`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L807) **call_expression** `SetWin_Enable( this, IDC_EDIT_DATA_ITEM_RES_SPIRIT, bENABLE )`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L808) **call_expression** `SetWin_Enable( this, IDC_CHECK_GENERATE_RANDOM_OPTION, bENABLE )`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L810) **call_expression** `SetWin_Num_int( this, IDC_EDIT_DATA_ITEM_ATT, sITEMMIX.cDAMAGE )`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L811) **call_expression** `SetWin_Num_int( this, IDC_EDIT_DATA_ITEM_DEF, sITEMMIX.cDEFENSE )`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L812) **call_expression** `SetWin_Num_int( this, IDC_EDIT_DATA_ITEM_RES_FIRE, sITEMMIX.cRESIST_FIRE )`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L813) **call_expression** `SetWin_Num_int( this, IDC_EDIT_DATA_ITEM_RES_ICE, sITEMMIX.cRESIST_ICE )`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L814) **call_expression** `SetWin_Num_int( this, IDC_EDIT_DATA_ITEM_RES_ELECT, sITEMMIX.cRESIST_ELEC )`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L815) **call_expression** `SetWin_Num_int( this, IDC_EDIT_DATA_ITEM_RES_POISON, sITEMMIX.cRESIST_POISON )`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L816) **call_expression** `SetWin_Num_int( this, IDC_EDIT_DATA_ITEM_RES_SPIRIT, sITEMMIX.cRESIST_SPIRIT )`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L817) **call_expression** `SetWin_Check( this, IDC_CHECK_GENERATE_RANDOM_OPTION, sITEMMIX.bGenerateRandomValue )`


## Global, member initializer and inline expression evidence
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L46) **call_expression** `BEGIN_MESSAGE_MAP(CEditorItemMixDlg, CDialog)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L47) **call_expression** `ON_WM_PAINT()`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L48) **call_expression** `ON_WM_QUERYDRAGICON()`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L49) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_FILE_LOAD, OnBnClickedButtonFileLoad)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L50) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_FILE_SAVE, OnBnClickedButtonFileSave)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L51) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_FILE_IMPORT, OnBnClickedButtonFileImport)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L52) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ITEMMIX_ADD, OnBnClickedButtonItemmixAdd)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L53) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ITEMMIX_EDIT, OnBnClickedButtonItemmixEdit)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L54) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ITEMMIX_DELETE, OnBnClickedButtonItemmixDelete)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L55) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ITEMMIX_CLEAR, OnBnClickedButtonItemmixClear)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L57) **call_expression** `ON_NOTIFY(NM_DBLCLK, IDC_LIST_ITEMMIX, OnNMDblclkListItemmix)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L58) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ITEMMIX_RESULT, OnBnClickedButtonItemmixResult)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L59) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ITEMMIX_0, OnBnClickedButtonItemmix0)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L60) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ITEMMIX_1, OnBnClickedButtonItemmix1)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L61) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ITEMMIX_2, OnBnClickedButtonItemmix2)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L62) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ITEMMIX_3, OnBnClickedButtonItemmix3)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L63) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ITEMMIX_4, OnBnClickedButtonItemmix4)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L64) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ITEMMIX_DEL_RESULT, OnBnClickedButtonItemmixDelResult)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L65) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ITEMMIX_DEL_0, OnBnClickedButtonItemmixDel0)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L66) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ITEMMIX_DEL_1, OnBnClickedButtonItemmixDel1)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L67) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ITEMMIX_DEL_2, OnBnClickedButtonItemmixDel2)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L68) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ITEMMIX_DEL_3, OnBnClickedButtonItemmixDel3)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L69) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ITEMMIX_DEL_4, OnBnClickedButtonItemmixDel4)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L70) **call_expression** `ON_EN_CHANGE(IDC_EDIT_MID_RESULT, OnEnChangeEditMidResult)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L71) **call_expression** `ON_EN_CHANGE(IDC_EDIT_SID_RESULT, OnEnChangeEditSidResult)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L72) **call_expression** `ON_EN_CHANGE(IDC_EDIT_MID_ITEMMIX_0, OnEnChangeEditMidItemmix0)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L73) **call_expression** `ON_EN_CHANGE(IDC_EDIT_SID_ITEMMIX_0, OnEnChangeEditSidItemmix0)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L74) **call_expression** `ON_EN_CHANGE(IDC_EDIT_MID_ITEMMIX_1, OnEnChangeEditMidItemmix1)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L75) **call_expression** `ON_EN_CHANGE(IDC_EDIT_SID_ITEMMIX_1, OnEnChangeEditSidItemmix1)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L76) **call_expression** `ON_EN_CHANGE(IDC_EDIT_MID_ITEMMIX_2, OnEnChangeEditMidItemmix2)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L77) **call_expression** `ON_EN_CHANGE(IDC_EDIT_SID_ITEMMIX_2, OnEnChangeEditSidItemmix2)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L78) **call_expression** `ON_EN_CHANGE(IDC_EDIT_MID_ITEMMIX_3, OnEnChangeEditMidItemmix3)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L79) **call_expression** `ON_EN_CHANGE(IDC_EDIT_SID_ITEMMIX_3, OnEnChangeEditSidItemmix3)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L80) **call_expression** `ON_EN_CHANGE(IDC_EDIT_MID_ITEMMIX_4, OnEnChangeEditMidItemmix4)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L81) **call_expression** `ON_EN_CHANGE(IDC_EDIT_SID_ITEMMIX_4, OnEnChangeEditSidItemmix4)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/EditorItemMixDlg.cpp#L82) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ITEMMIX_SAVE, OnBnClickedButtonItemmixSave)`
