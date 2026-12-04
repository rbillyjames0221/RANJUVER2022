# RanSource/EditorNpcAction/DlgTalk.cpp

Source: [RanSource/EditorNpcAction/DlgTalk.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp)

- Encoding: `utf-8-sig`; lines: 101
- Parsed function definitions: 6; syntax errors: 0
- Project membership: [RanSource/EditorNpcAction/EditorNpcAction.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcAction.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L5) `EditorNpcAction.h` — relative-exact: [RanSource/EditorNpcAction/EditorNpcAction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcAction.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L6) `DlgTalk.h` — relative-exact: [RanSource/EditorNpcAction/DlgTalk.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L7) `NpcDialogue.h` — basename-candidate: [RanSource/Lib_Client/NpcTalk/NpcDialogue.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L8) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)

## Function list
- [L14–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L14-L20) `CDlgTalk::CDlgTalk(CWnd* pParent /*=NULL*/) : CDialog(CDlgTalk::IDD, pParent) , m_dwNpcID( UINT_MAX ) , m_pNpcDialogueSet ( NULL )` → [`CDlgTalk`](../../symbols/75.md#sym-75583b3f34cf1f52bef20721b3cb1a91d5479ce5)
- [L22–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L22-L27) `CDlgTalk::CDlgTalk( CNpcDialogueSet* pNpcDialogueSet, CWnd* pParent /*=NULL*/) : CDialog(CDlgTalk::IDD, pParent) , m_dwNpcID( UINT_MAX ) , m_pNpcDialogueSet ( pNpcDialogueSet )` → [`CDlgTalk`](../../symbols/75.md#sym-75583b3f34cf1f52bef20721b3cb1a91d5479ce5)
- [L30–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L30-L32) `CDlgTalk::~CDlgTalk()` → [`~CDlgTalk`](../../symbols/f7.md#sym-f7860503fce4d363f2e6b32e263576cda2e45b19)
- [L34–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L34-L38) `void CDlgTalk::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L47–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L47-L80) `BOOL CDlgTalk::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L83–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L83-L101) `void CDlgTalk::OnLbnSelchangeListSelect()` → [`OnLbnSelchangeListSelect`](../../symbols/d4.md#sym-d449bda587bcfe69f8a95a91ed02e63e7c1884ba)

### CDlgTalk::CDlgTalk — [L14–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L14-L20)

`CDlgTalk::CDlgTalk(CWnd* pParent /*=NULL*/) : CDialog(CDlgTalk::IDD, pParent) , m_dwNpcID( UINT_MAX ) , m_pNpcDialogueSet ( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgTalk::CDlgTalk — [L22–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L22-L27)

`CDlgTalk::CDlgTalk( CNpcDialogueSet* pNpcDialogueSet, CWnd* pParent /*=NULL*/) : CDialog(CDlgTalk::IDD, pParent) , m_dwNpcID( UINT_MAX ) , m_pNpcDialogueSet ( pNpcDialogueSet )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgTalk::~CDlgTalk — [L30–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L30-L32)

`CDlgTalk::~CDlgTalk()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgTalk::DoDataExchange — [L34–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L34-L38)

`void CDlgTalk::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L36) **call_expression** `CDialog::DoDataExchange(pDX)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L37) **call_expression** `DDX_Control(pDX, IDC_LIST_SELECT, m_listNpcTalk )`

### CDlgTalk::OnInitDialog — [L47–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L47-L80)

`BOOL CDlgTalk::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L49) **call_expression** `CDialog::OnInitDialog()`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L51) **if_statement** `if ( m_pNpcDialogueSet )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L53) **call_expression** `m_pNpcDialogueSet->GetDialogueMap ()`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L53) **init_declarator** `* pMap = m_pNpcDialogueSet->GetDialogueMap ()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L54) **call_expression** `pMap->begin()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L54) **init_declarator** `iter = pMap->begin()`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L55) **call_expression** `pMap->end()`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L55) **init_declarator** `iter_end = pMap->end()`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L59) **binary_expression** `iter!=iter_end`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L59) **for_statement** `for ( int nIndex = 0; iter!=iter_end; ++iter, nIndex++ )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L59) **init_declarator** `nIndex = 0`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L59) **update_expression** `++iter`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L59) **update_expression** `nIndex++`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L61) **init_declarator** `* pDialogue = (*iter).second`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L63) **call_expression** `pDialogue->FindNonCondition()`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L63) **init_declarator** `dwIndex = pDialogue->FindNonCondition()`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L64) **assignment_expression** `dwIndex = 0`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L64) **binary_expression** `dwIndex==UINT_MAX`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L64) **if_statement** `if ( dwIndex==UINT_MAX )`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L66) **call_expression** `pDialogue->GetDlgCase(dwIndex)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L66) **init_declarator** `* pDlgCase = pDialogue->GetDlgCase(dwIndex)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L67) **if_statement** `if ( !pDlgCase )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L67) **unary_expression** `!pDlgCase`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L69) **call_expression** `pMap->erase( iter++ )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L69) **update_expression** `iter++`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L70) **update_expression** `--nIndex`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L71) **continue_statement** `continue;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L74) **call_expression** `pDialogue->GetDlgNID()`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L74) **call_expression** `pDlgCase->GetBasicTalk()`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L74) **call_expression** `pDlgCase->GetBasicTalk().c_str()`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L74) **call_expression** `strTemp.Format ( "<string>", pDialogue->GetDlgNID(), pDlgCase->GetBasicTalk().c_str() )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L75) **call_expression** `m_listNpcTalk.AddString( strTemp )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L75) **init_declarator** `nItem = m_listNpcTalk.AddString( strTemp )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L76) **call_expression** `m_listNpcTalk.SetItemData ( nItem, pDialogue->GetDlgNID() )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L76) **call_expression** `pDialogue->GetDlgNID()`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L79) **return_statement** `return TRUE;`

### CDlgTalk::OnLbnSelchangeListSelect — [L83–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L83-L101)

`void CDlgTalk::OnLbnSelchangeListSelect()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L87) **call_expression** `m_listNpcTalk.GetCurSel()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L87) **init_declarator** `nIndex = m_listNpcTalk.GetCurSel()`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L88) **binary_expression** `nIndex < m_listNpcTalk.GetCount()`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L88) **binary_expression** `nIndex >= 0`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L88) **binary_expression** `nIndex >= 0 && nIndex < m_listNpcTalk.GetCount()`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L88) **call_expression** `m_listNpcTalk.GetCount()`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L88) **if_statement** `if ( nIndex >= 0 && nIndex < m_listNpcTalk.GetCount() )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L90) **assignment_expression** `m_dwNpcID = m_listNpcTalk.GetItemData( nIndex )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L90) **call_expression** `m_listNpcTalk.GetItemData( nIndex )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L91) **call_expression** `m_listNpcTalk.GetText( nIndex, strTEXT)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L95) **assignment_expression** `strTEXT = "<string>"`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L96) **assignment_expression** `m_dwNpcID = UINT_MAX`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L99) **call_expression** `SetWin_Num_int( this, IDC_EDIT_SEL_ID, m_dwNpcID )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L100) **call_expression** `SetWin_Text( this, IDC_EDIT_SEL_NAME, strTEXT.GetString() )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L100) **call_expression** `strTEXT.GetString()`

## Global, member initializer and inline expression evidence
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L12) **call_expression** `IMPLEMENT_DYNAMIC(CDlgTalk, CDialog)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L41) **call_expression** `BEGIN_MESSAGE_MAP(CDlgTalk, CDialog)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L42) **call_expression** `ON_LBN_SELCHANGE(IDC_LIST_SELECT, OnLbnSelchangeListSelect)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L43) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`AddString`](../../symbols/af.md#sym-af49a03c2b7065f85bbb5ebbb24d094c86351f23): [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L75)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L41)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L37)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L36)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L43)
- [`FindNonCondition`](../../symbols/99.md#sym-9944db58f9545b4e88dea682fdac78b51f23da3e): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L63)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L74)
- [`GetBasicTalk`](../../symbols/e8.md#sym-e832f08863855a030c694d78dc1bd8619cb3617a): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L74)
- [`GetCount`](../../symbols/81.md#sym-815299f7f5ebb4caa67d646212dcf8f0612c1862): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L88)
- [`GetCurSel`](../../symbols/85.md#sym-850fd480ab244bf2c02a3ab7e15c7d9db61e87d3): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L87)
- [`GetDialogueMap`](../../symbols/07.md#sym-07b975284bf41be20cb4cc2fb7514b6fda44cb44): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L53)
- [`GetDlgCase`](../../symbols/bb.md#sym-bb67944ece875a8683c04aecc2801685854e2cdd): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L66)
- [`GetDlgNID`](../../symbols/eb.md#sym-ebc7d6ab51e5b5942e396fc4e1cda90ee38ecb01): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L74), [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L76)
- [`GetItemData`](../../symbols/f1.md#sym-f1970c504b50d4c2e377449212482bec04b9c6a0): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L90)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L100)
- [`GetText`](../../symbols/a3.md#sym-a36b718251e9668cc101169a59d445818fe9dd81): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L91)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L12)
- [`ON_LBN_SELCHANGE`](../../symbols/44.md#sym-442391747d97add03b26be8509a36409171db0dd): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L42)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L49)
- [`SetItemData`](../../symbols/69.md#sym-69c69d1f3d26576ea0963f84327b645f2c3ad0f6): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L76)
- [`SetWin_Num_int`](../../symbols/66.md#sym-6637a6b369d5f67967f840f752f67c24060bce0e): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L99)
- [`SetWin_Text`](../../symbols/6f.md#sym-6f785900ab05dff9aa7a7452af0e8d7107feb45f): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L100)
- [`begin`](../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L54)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L74)
- [`end`](../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L55)
- [`erase`](../../symbols/f9.md#sym-f9423825bbdc0bb8f4adc5b2b82bf13d7b5a9d50): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L69)

## Lexical fallback (review macro or parser coverage)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L14) `CDlgTalk::CDlgTalk(CWnd* pParent )`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L22) `CDlgTalk::CDlgTalk( CNpcDialogueSet* pNpcDialogueSet, CWnd* pParent )`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L34) `void CDlgTalk::DoDataExchange(CDataExchange* pDX)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.cpp#L93) `else`
