# RanSource/EditorNpcAction/PageTalk.cpp

Source: [RanSource/EditorNpcAction/PageTalk.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp)

- Encoding: `utf-8-sig`; lines: 532
- Parsed function definitions: 42; syntax errors: 0
- Project membership: [RanSource/EditorNpcAction/EditorNpcAction.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcAction.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L5) `EditorNpcAction.h` — relative-exact: [RanSource/EditorNpcAction/EditorNpcAction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcAction.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L6) `PageTalk.h` — relative-exact: [RanSource/EditorNpcAction/PageTalk.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L7) `SheetWithTab.h` — relative-exact: [RanSource/EditorNpcAction/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L9) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L10) `DlgQuest.h` — relative-exact: [RanSource/EditorNpcAction/DlgQuest.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L11) `DlgItem.h` — relative-exact: [RanSource/EditorNpcAction/DlgItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgItem.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L12) `DlgTalk.h` — relative-exact: [RanSource/EditorNpcAction/DlgTalk.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgTalk.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L13) `GLogic.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLogic.h)

## Function list
- [L19–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L19-L30) `CPageTalk::CPageTalk( LOGFONT logfont ) : CPropertyPage(CPageTalk::IDD) , m_pFont ( NULL ) , m_CallPage(0) , m_bModify(FALSE) , m_pOrgTalk(NULL) , m_pTalkControl(NULL) , m_pNpcDialogueSet(NULL)` → [`CPageTalk`](../../symbols/9b.md#sym-9b054fc1baa426ed51e67aea4d31a03bf546fd16)
- [L32–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L32-L35) `CPageTalk::~CPageTalk()` → [`~CPageTalk`](../../symbols/5f.md#sym-5f6bafb60708a92bf23f400b8901d712903af1a5)
- [L37–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L37-L44) `void CPageTalk::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L84–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L84-L93) `BOOL CPageTalk::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L96–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L96-L103) `void CPageTalk::SetTalkData ( CNpcDialogueSet* pNpcDialogueSet, CNpcTalkControl* pTalkControl )` → [`SetTalkData`](../../symbols/80.md#sym-80b87bc912bb62556ab99a36a6d5caa4d5e153bb)
- [L105–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L105-L113) `void CPageTalk::SetModifyData ( BOOL bModify, SNpcTalk* pTalk )` → [`SetModifyData`](../../symbols/05.md#sym-050a508a4b6851dafc4da50aff38d6a254a3d874)
- [L115–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L115-L118) `void CPageTalk::OnBnClickedButtonCancel()` → [`OnBnClickedButtonCancel`](../../symbols/11.md#sym-111529af2951b1b355646cbddb547c2d9374377d)
- [L120–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L120-L124) `void CPageTalk::OnBnClickedButtonOk()` → [`OnBnClickedButtonOk`](../../symbols/4f.md#sym-4f134e0f9a755aa3d2608415dbc714e0ff0479a9)
- [L126–200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L126-L200) `void CPageTalk::SetWndView ( int nACTION, DWORD dwNO )` → [`SetWndView`](../../symbols/28.md#sym-285de09e412049269186cd6d111d7faa0021b4c1)
- [L202–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L202-L205) `void CPageTalk::OnCbnSelchangeComboActionType()` → [`OnCbnSelchangeComboActionType`](../../symbols/95.md#sym-95a63e4535a9812e8b61f1e6a9e7f16427e65607)
- [L207–210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L207-L210) `void CPageTalk::OnCbnSelchangeComboActionData()` → [`OnCbnSelchangeComboActionData`](../../symbols/ee.md#sym-ee1792a83915724bb0909a07b11d50b764d4246a)
- [L212–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L212-L221) `void CPageTalk::OnBnClickedButtonConditionEdit()` → [`OnBnClickedButtonConditionEdit`](../../symbols/ce.md#sym-cebae812be7d939ed7975ce24ec13d1318ed1ac6)
- [L223–230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L223-L230) `void CPageTalk::OnBnClickedButtonConditionDelete()` → [`OnBnClickedButtonConditionDelete`](../../symbols/4a.md#sym-4abb8740f9e369e8ecddf30c421d1d3b09db173a)
- [L232–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L232-L236) `void CPageTalk::QuestStartInsert( int nINDEX, DWORD dwGUID )` → [`QuestStartInsert`](../../symbols/f7.md#sym-f714e3070f848e6c7b4675134f5394ee99c673d5)
- [L238–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L238-L252) `void CPageTalk::QuestStartAdd( int nINDEX, DWORD dwQUESTID )` → [`QuestStartAdd`](../../symbols/ad.md#sym-adce8e2293cc8a4e677c6aec3274dccf8e7d210f)
- [L254–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L254-L267) `void CPageTalk::QuestStartDel( int nINDEX )` → [`QuestStartDel`](../../symbols/85.md#sym-852a6384319c2a0a3815a620dc8270dc2b1f5692)
- [L269–272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L269-L272) `void CPageTalk::OnBnClickedButtonQuestInsert0()` → [`OnBnClickedButtonQuestInsert0`](../../symbols/d7.md#sym-d773609b8b623005bcb090275295dc43e1e9b1ea)
- [L274–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L274-L277) `void CPageTalk::OnBnClickedButtonQuestInsert1()` → [`OnBnClickedButtonQuestInsert1`](../../symbols/b5.md#sym-b50f7c13422c47f3cdc1d523e9d16d2104c22053)
- [L279–282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L279-L282) `void CPageTalk::OnBnClickedButtonQuestInsert2()` → [`OnBnClickedButtonQuestInsert2`](../../symbols/e9.md#sym-e91a3b59ed4cbfbc3ba392c32ebe04052d9e4982)
- [L284–287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L284-L287) `void CPageTalk::OnBnClickedButtonQuestInsert3()` → [`OnBnClickedButtonQuestInsert3`](../../symbols/01.md#sym-0136da3e97faaab2a5fcb3788a1fe88f8401858e)
- [L289–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L289-L292) `void CPageTalk::OnBnClickedButtonQuestInsert4()` → [`OnBnClickedButtonQuestInsert4`](../../symbols/86.md#sym-864d828aaf7ac6864de5c32f82707f846e44e95a)
- [L294–299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L294-L299) `void CPageTalk::OnBnClickedButtonQuestAdd0()` → [`OnBnClickedButtonQuestAdd0`](../../symbols/ad.md#sym-ad82a3b0b26832770e56c67ea3006e46839dc804)
- [L301–306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L301-L306) `void CPageTalk::OnBnClickedButtonQuestAdd1()` → [`OnBnClickedButtonQuestAdd1`](../../symbols/ec.md#sym-ec7e4fa5ef6138a2f2077ac5da0e88aa9d006ede)
- [L308–313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L308-L313) `void CPageTalk::OnBnClickedButtonQuestAdd2()` → [`OnBnClickedButtonQuestAdd2`](../../symbols/f8.md#sym-f89bb587d21b3c29da312824ff26e8bae264f2f1)
- [L315–320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L315-L320) `void CPageTalk::OnBnClickedButtonQuestAdd3()` → [`OnBnClickedButtonQuestAdd3`](../../symbols/3b.md#sym-3bf8cbf4ec6dba7a1248d9a7b19274542de4a53c)
- [L322–327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L322-L327) `void CPageTalk::OnBnClickedButtonQuestAdd4()` → [`OnBnClickedButtonQuestAdd4`](../../symbols/fb.md#sym-fb3fc7bd809c3c055c908b17d3eeb2ec22764249)
- [L329–332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L329-L332) `void CPageTalk::OnBnClickedButtonQuestDel0()` → [`OnBnClickedButtonQuestDel0`](../../symbols/c5.md#sym-c57a3df7d3eb6e3c25fc67110dba49531f0a414d)
- [L334–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L334-L337) `void CPageTalk::OnBnClickedButtonQuestDel1()` → [`OnBnClickedButtonQuestDel1`](../../symbols/67.md#sym-67f9b1569677cdd1e611b9cb606ca0e0f24555cf)
- [L339–342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L339-L342) `void CPageTalk::OnBnClickedButtonQuestDel2()` → [`OnBnClickedButtonQuestDel2`](../../symbols/b8.md#sym-b822ae4357cdb86ca3af265a21c9e9daf3b2a013)
- [L344–347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L344-L347) `void CPageTalk::OnBnClickedButtonQuestDel3()` → [`OnBnClickedButtonQuestDel3`](../../symbols/24.md#sym-24e36f616738943e949ad400c0e2517e0fed26fd)
- [L349–352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L349-L352) `void CPageTalk::OnBnClickedButtonQuestDel4()` → [`OnBnClickedButtonQuestDel4`](../../symbols/55.md#sym-55c2b7055c7b599de0350a64713a80aa4c76445d)
- [L354–367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L354-L367) `void CPageTalk::OnBnClickedButtonQuestInsertProg()` → [`OnBnClickedButtonQuestInsertProg`](../../symbols/9c.md#sym-9c41a444e11365b880e82ab26909610ff7cb8a5d)
- [L369–385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L369-L385) `void CPageTalk::OnBnClickedButtonQuestAddProg()` → [`OnBnClickedButtonQuestAddProg`](../../symbols/71.md#sym-71ff356acd885385f64696d3acec0ef29d4c7eb3)
- [L387–398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L387-L398) `void CPageTalk::OnBnClickedButtonQuestDelProg()` → [`OnBnClickedButtonQuestDelProg`](../../symbols/8f.md#sym-8fba31996d3db4cbb50d57003522d199fe42b6c1)
- [L400–406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L400-L406) `void CPageTalk::OnBnClickedButtonQuestStep()` → [`OnBnClickedButtonQuestStep`](../../symbols/e3.md#sym-e317452f24ebd44a25234cd70e15a2baafee5892)
- [L408–429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L408-L429) `void CPageTalk::OnBnClickedButtonItemInsert()` → [`OnBnClickedButtonItemInsert`](../../symbols/5b.md#sym-5bdbb503712749e1684ba97c44c26feaa7105881)
- [L431–446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L431-L446) `void CPageTalk::OnBnClickedButtonItemAdd()` → [`OnBnClickedButtonItemAdd`](../../symbols/27.md#sym-277f1c6c9b07a4bb0180bf0581054387ace2c100)
- [L448–460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L448-L460) `void CPageTalk::OnBnClickedButtonItemDel()` → [`OnBnClickedButtonItemDel`](../../symbols/25.md#sym-259918c681951f65e7218cb64477d7a8e45bce3d)
- [L462–494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L462-L494) `void CPageTalk::OnBnClickedButtonRandomAdd()` → [`OnBnClickedButtonRandomAdd`](../../symbols/16.md#sym-162080db32645bb28531c23d49bceeeb2ea5c5b0)
- [L496–511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L496-L511) `void CPageTalk::OnBnClickedButtonRandomDel()` → [`OnBnClickedButtonRandomDel`](../../symbols/77.md#sym-775173aaf34cab435eaca9ea349f28bb122167a2)
- [L513–521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L513-L521) `void CPageTalk::OnBnClickedButtonRandomReset()` → [`OnBnClickedButtonRandomReset`](../../symbols/28.md#sym-28662079d9bed7d5b7402037fcfe5b00c394cdda)
- [L523–532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L523-L532) `void CPageTalk::OnBnClickedButtonBuslist()` → [`OnBnClickedButtonBuslist`](../../symbols/94.md#sym-94ac42d01fcad38396d10cdc5cb391d0a4197c32)

### CPageTalk::CPageTalk — [L19–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L19-L30)

`CPageTalk::CPageTalk( LOGFONT logfont ) : CPropertyPage(CPageTalk::IDD) , m_pFont ( NULL ) , m_CallPage(0) , m_bModify(FALSE) , m_pOrgTalk(NULL) , m_pTalkControl(NULL) , m_pNpcDialogueSet(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L28) **assignment_expression** `m_pFont = new CFont()`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L28) **new_expression** `new CFont()`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L29) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`

### CPageTalk::~CPageTalk — [L32–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L32-L35)

`CPageTalk::~CPageTalk()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L34) **call_expression** `SAFE_DELETE ( m_pFont )`

### CPageTalk::DoDataExchange — [L37–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L37-L44)

`void CPageTalk::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L39) **call_expression** `CPropertyPage::DoDataExchange(pDX)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L40) **call_expression** `DDX_Control(pDX, IDC_COMBO_ACTION_TYPE, m_ComboType )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L41) **call_expression** `DDX_Control(pDX, IDC_COMBO_ACTION_DATA, m_ComboData )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L42) **call_expression** `DDX_Control(pDX, IDC_LIST_QUEST_STEP, m_listQuestStep )`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L43) **call_expression** `DDX_Control(pDX, IDC_LIST_CASE_RANDOM, m_listRandom)`

### CPageTalk::OnInitDialog — [L84–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L84-L93)

`BOOL CPageTalk::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L86) **call_expression** `CPropertyPage::OnInitDialog()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L87) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L88) **assignment_expression** `m_bDlgInit = TRUE`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L90) **call_expression** `DataDefault()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L92) **return_statement** `return TRUE;`

### CPageTalk::SetTalkData — [L96–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L96-L103)

`void CPageTalk::SetTalkData ( CNpcDialogueSet* pNpcDialogueSet, CNpcTalkControl* pTalkControl )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L98) **binary_expression** `pTalkControl && "<string>"`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L98) **call_expression** `assert ( pTalkControl && "<string>" )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L99) **binary_expression** `pNpcDialogueSet && "<string>"`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L99) **call_expression** `assert ( pNpcDialogueSet && "<string>" )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L101) **assignment_expression** `m_pNpcDialogueSet = pNpcDialogueSet`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L102) **assignment_expression** `m_pTalkControl = pTalkControl`

### CPageTalk::SetModifyData — [L105–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L105-L113)

`void CPageTalk::SetModifyData ( BOOL bModify, SNpcTalk* pTalk )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L107) **assignment_expression** `m_bModify = bModify`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L108) **if_statement** `if ( bModify )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L110) **assignment_expression** `m_pOrgTalk = pTalk`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L111) **assignment_expression** `m_Talk = *pTalk`

### CPageTalk::OnBnClickedButtonCancel — [L115–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L115-L118)

`void CPageTalk::OnBnClickedButtonCancel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L117) **call_expression** `m_pSheetTab->ActiveActionAnswer ()`

### CPageTalk::OnBnClickedButtonOk — [L120–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L120-L124)

`void CPageTalk::OnBnClickedButtonOk()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L122) **call_expression** `DataSave()`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L122) **if_statement** `if ( DataSave() )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L123) **call_expression** `m_pSheetTab->ActiveActionAnswer()`

### CPageTalk::SetWndView — [L126–200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L126-L200)

`void CPageTalk::SetWndView ( int nACTION, DWORD dwNO )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L128) **binary_expression** `dwNO == SNpcTalk::EM_ITEM_TRADE`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L128) **binary_expression** `nACTION==SNpcTalk::EM_BASIC`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L128) **binary_expression** `nACTION==SNpcTalk::EM_BASIC && dwNO == SNpcTalk::EM_ITEM_TRADE`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L128) **init_declarator** `bTRADE = ( nACTION==SNpcTalk::EM_BASIC && dwNO == SNpcTalk::EM_ITEM_TRADE )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L129) **binary_expression** `nACTION==SNpcTalk::EM_QUEST_START`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L129) **init_declarator** `bQSTART = ( nACTION==SNpcTalk::EM_QUEST_START )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L130) **binary_expression** `nACTION==SNpcTalk::EM_QUEST_STEP`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L130) **init_declarator** `bQSTEP = ( nACTION==SNpcTalk::EM_QUEST_STEP )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L131) **binary_expression** `dwNO == SNpcTalk::EM_RANDOM_PAGE`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L131) **binary_expression** `nACTION==SNpcTalk::EM_BASIC`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L131) **binary_expression** `nACTION==SNpcTalk::EM_BASIC && dwNO == SNpcTalk::EM_RANDOM_PAGE`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L131) **init_declarator** `bRandom = ( nACTION==SNpcTalk::EM_BASIC && dwNO == SNpcTalk::EM_RANDOM_PAGE )`
- [L134–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L134-L141) **init_declarator** `dwWNDID[] = { IDC_EDIT_ITEM_INSERT_MID, IDC_EDIT_ITEM_INSERT_SID, IDC_BUTTON_ITEM_INSERT, IDC_BUTTON_ITEM_ADD, IDC_BUTTON_ITEM_DEL, IDC_EDIT_ITEM_REQ_0, IDC_EDIT_ITEM_REQ_1, IDC_EDIT_ITEM_REQ_2, IDC_EDIT_ITEM_REQ_3, IDC_EDIT_ITEM_REQ_4, IDC_EDIT_ITEM, IDC_STATIC_TRADE, IDC_STATIC_REQ_ITEM_0, IDC_STATIC_REQ_ITEM_1, IDC_STATIC_REQ_ITEM_2, IDC_STATIC_REQ_ITEM_3, IDC_STATIC_REQ_ITEM_4, IDC_EDIT_ITEM_RES_00, IDC_EDIT_ITEM_RES_01, IDC_EDIT_ITEM_RES_02, IDC_EDIT_ITEM_RES_03, IDC_EDIT_ITEM_RES_04, IDC_STATIC_RES_ITEM_00, IDC_STATIC_RES_ITEM_01, IDC_STATIC_RES_ITEM_02, IDC_STATIC_RES_ITEM_03, IDC_STATIC_RES_ITEM_04, }`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L143) **binary_expression** `sizeof(dwWNDID)/sizeof(DWORD)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L143) **init_declarator** `dwWNDNUM = sizeof(dwWNDID)/sizeof(DWORD)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L143) **sizeof_expression** `sizeof(DWORD)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L143) **sizeof_expression** `sizeof(dwWNDID)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L144) **binary_expression** `i<dwWNDNUM`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L144) **for_statement** `for ( DWORD i=0; i<dwWNDNUM; ++i )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L144) **init_declarator** `i=0`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L144) **update_expression** `++i`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L145) **call_expression** `SetWin_ShowWindow( this, dwWNDID[i], bTRADE )`
- [L149–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L149-L156) **init_declarator** `dwWNDID[] = { IDC_EDIT_QUEST_INSERT_0, IDC_EDIT_QUEST_INSERT_1, IDC_EDIT_QUEST_INSERT_2, IDC_EDIT_QUEST_INSERT_3, IDC_EDIT_QUEST_INSERT_4, IDC_BUTTON_QUEST_INSERT_0, IDC_BUTTON_QUEST_INSERT_1, IDC_BUTTON_QUEST_INSERT_2, IDC_BUTTON_QUEST_INSERT_3, IDC_BUTTON_QUEST_INSERT_4, IDC_BUTTON_QUEST_ADD_0, IDC_BUTTON_QUEST_ADD_1, IDC_BUTTON_QUEST_ADD_2, IDC_BUTTON_QUEST_ADD_3, IDC_BUTTON_QUEST_ADD_4, IDC_BUTTON_QUEST_DEL_0, IDC_BUTTON_QUEST_DEL_1, IDC_BUTTON_QUEST_DEL_2, IDC_BUTTON_QUEST_DEL_3, IDC_BUTTON_QUEST_DEL_4, IDC_EDIT_QUEST_0, IDC_EDIT_QUEST_1, IDC_EDIT_QUEST_2, IDC_EDIT_QUEST_3, IDC_EDIT_QUEST_4, IDC_STATIC_QUEST_START, }`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L158) **binary_expression** `sizeof(dwWNDID)/sizeof(DWORD)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L158) **init_declarator** `dwWNDNUM = sizeof(dwWNDID)/sizeof(DWORD)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L158) **sizeof_expression** `sizeof(DWORD)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L158) **sizeof_expression** `sizeof(dwWNDID)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L159) **binary_expression** `i<dwWNDNUM`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L159) **for_statement** `for ( DWORD i=0; i<dwWNDNUM; ++i )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L159) **init_declarator** `i=0`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L159) **update_expression** `++i`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L160) **call_expression** `SetWin_ShowWindow( this, dwWNDID[i], bQSTART )`
- [L165–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L165-L169) **init_declarator** `dwWNDID[] = { IDC_EDIT_QUEST_INSERT_PROG, IDC_EDIT_QUEST_PROG, IDC_EDIT_QUEST_STEP, IDC_LIST_QUEST_STEP, IDC_STATIC_QUEST_STEP_TEXT_0, IDC_STATIC_PROG_QUEST, IDC_BUTTON_QUEST_INSERT_PROG, IDC_BUTTON_QUEST_ADD_PROG, IDC_BUTTON_QUEST_DEL_PROG, IDC_BUTTON_QUEST_STEP }`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L171) **binary_expression** `sizeof(dwWNDID)/sizeof(DWORD)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L171) **init_declarator** `dwWNDNUM = sizeof(dwWNDID)/sizeof(DWORD)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L171) **sizeof_expression** `sizeof(DWORD)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L171) **sizeof_expression** `sizeof(dwWNDID)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L172) **binary_expression** `i<dwWNDNUM`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L172) **for_statement** `for ( DWORD i=0; i<dwWNDNUM; ++i )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L172) **init_declarator** `i=0`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L172) **update_expression** `++i`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L173) **call_expression** `SetWin_ShowWindow( this, dwWNDID[i], bQSTEP )`
- [L178–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L178-L182) **init_declarator** `dwWNDID[] = { IDC_EDIT_RANDOM_TIME, IDC_LIST_CASE_RANDOM, IDC_STATIC_RANDOM_TIME_GROUP, IDC_STATIC_RANDOM_TIME_TEXT, IDC_BUTTON_RANDOM_ADD, IDC_BUTTON_RANDOM_DEL, IDC_BUTTON_RANDOM_RESET, }`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L184) **binary_expression** `sizeof(dwWNDID)/sizeof(DWORD)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L184) **init_declarator** `dwWNDNUM = sizeof(dwWNDID)/sizeof(DWORD)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L184) **sizeof_expression** `sizeof(DWORD)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L184) **sizeof_expression** `sizeof(dwWNDID)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L185) **binary_expression** `i<dwWNDNUM`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L185) **for_statement** `for ( DWORD i=0; i<dwWNDNUM; ++i )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L185) **init_declarator** `i=0`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L185) **update_expression** `++i`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L186) **call_expression** `SetWin_ShowWindow( this, dwWNDID[i], bRandom )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L189) **if_statement** `if ( bTRADE )`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L190) **call_expression** `ShowItem()`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L192) **if_statement** `if ( bQSTART )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L193) **call_expression** `ShowQuestStart()`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L195) **if_statement** `if ( bQSTEP )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L196) **call_expression** `ShowQuestProgress()`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L198) **if_statement** `if ( bRandom )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L199) **call_expression** `ShowRandom()`

### CPageTalk::OnCbnSelchangeComboActionType — [L202–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L202-L205)

`void CPageTalk::OnCbnSelchangeComboActionType()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L204) **call_expression** `InitComboType()`

### CPageTalk::OnCbnSelchangeComboActionData — [L207–210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L207-L210)

`void CPageTalk::OnCbnSelchangeComboActionData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L209) **call_expression** `InitComboData()`

### CPageTalk::OnBnClickedButtonConditionEdit — [L212–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L212-L221)

`void CPageTalk::OnBnClickedButtonConditionEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L214) **call_expression** `DataSave()`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L214) **if_statement** `if ( DataSave() )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L216) **call_expression** `m_Talk.GetCondition()`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L216) **if_statement** `if ( !m_Talk.GetCondition() )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L216) **unary_expression** `!m_Talk.GetCondition()`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L217) **call_expression** `SNpcTalkCondition()`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L217) **call_expression** `m_Talk.SetCondition ( SNpcTalkCondition() )`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L219) **call_expression** `m_Talk.GetCondition()`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L219) **call_expression** `m_pSheetTab->ActiveActionCondition ( PAGE_TALK, m_Talk.GetCondition() )`

### CPageTalk::OnBnClickedButtonConditionDelete — [L223–230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L223-L230)

`void CPageTalk::OnBnClickedButtonConditionDelete()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L225) **binary_expression** `MB_YESNO \| MB_ICONASTERISK`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L225) **binary_expression** `MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L225) **call_expression** `MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L225) **if_statement** `if ( MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L227) **call_expression** `m_Talk.ResetCondition ()`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L228) **call_expression** `ShowCondition()`

### CPageTalk::QuestStartInsert — [L232–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L232-L236)

`void CPageTalk::QuestStartInsert( int nINDEX, DWORD dwGUID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L234) **call_expression** `GetWin_Num_int( this, dwGUID )`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L234) **init_declarator** `dwID = GetWin_Num_int( this, dwGUID )`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L235) **call_expression** `QuestStartAdd( nINDEX, dwID )`

### CPageTalk::QuestStartAdd — [L238–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L238-L252)

`void CPageTalk::QuestStartAdd( int nINDEX, DWORD dwQUESTID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L240) **binary_expression** `nINDEX < 0`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L240) **if_statement** `if ( nINDEX < 0 )`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L240) **return_statement** `return;`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L241) **binary_expression** `nINDEX >= MAX_QUEST_START`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L241) **if_statement** `if ( nINDEX >= MAX_QUEST_START )`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L241) **return_statement** `return;`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L243) **call_expression** `GLQuestMan::GetInstance()`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L243) **call_expression** `GLQuestMan::GetInstance().Find ( dwQUESTID )`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L243) **init_declarator** `* pQUEST = GLQuestMan::GetInstance().Find ( dwQUESTID )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L244) **if_statement** `if ( !pQUEST )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L244) **unary_expression** `!pQUEST`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L246) **call_expression** `MessageBox( "<string>" )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L247) **return_statement** `return;`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L250) **assignment_expression** `m_Talk.m_dwQuestStartID[nINDEX] = pQUEST->m_sNID.dwID`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L251) **call_expression** `ShowQuestStart()`

### CPageTalk::QuestStartDel — [L254–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L254-L267)

`void CPageTalk::QuestStartDel( int nINDEX )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L256) **binary_expression** `nINDEX < 0`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L256) **if_statement** `if ( nINDEX < 0 )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L256) **return_statement** `return;`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L257) **binary_expression** `nINDEX >= MAX_QUEST_START`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L257) **if_statement** `if ( nINDEX >= MAX_QUEST_START )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L257) **return_statement** `return;`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L260) **call_expression** `strTemp.Format ( "<string>", m_Talk.m_dwQuestStartID[nINDEX] )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L262) **binary_expression** `MB_YESNO \| MB_ICONASTERISK`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L262) **binary_expression** `MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L262) **call_expression** `MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L262) **if_statement** `if ( MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES )`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L264) **assignment_expression** `m_Talk.m_dwQuestStartID[nINDEX] = UINT_MAX`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L265) **call_expression** `ShowQuestStart()`

### CPageTalk::OnBnClickedButtonQuestInsert0 — [L269–272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L269-L272)

`void CPageTalk::OnBnClickedButtonQuestInsert0()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L271) **call_expression** `QuestStartInsert( 0, IDC_EDIT_QUEST_INSERT_0 )`

### CPageTalk::OnBnClickedButtonQuestInsert1 — [L274–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L274-L277)

`void CPageTalk::OnBnClickedButtonQuestInsert1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L276) **call_expression** `QuestStartInsert( 1, IDC_EDIT_QUEST_INSERT_1 )`

### CPageTalk::OnBnClickedButtonQuestInsert2 — [L279–282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L279-L282)

`void CPageTalk::OnBnClickedButtonQuestInsert2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L281) **call_expression** `QuestStartInsert( 2, IDC_EDIT_QUEST_INSERT_2 )`

### CPageTalk::OnBnClickedButtonQuestInsert3 — [L284–287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L284-L287)

`void CPageTalk::OnBnClickedButtonQuestInsert3()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L286) **call_expression** `QuestStartInsert( 3, IDC_EDIT_QUEST_INSERT_3 )`

### CPageTalk::OnBnClickedButtonQuestInsert4 — [L289–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L289-L292)

`void CPageTalk::OnBnClickedButtonQuestInsert4()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L291) **call_expression** `QuestStartInsert( 4, IDC_EDIT_QUEST_INSERT_4 )`

### CPageTalk::OnBnClickedButtonQuestAdd0 — [L294–299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L294-L299)

`void CPageTalk::OnBnClickedButtonQuestAdd0()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L297) **binary_expression** `dlg.DoModal() == IDOK`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L297) **call_expression** `dlg.DoModal()`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L297) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L298) **call_expression** `QuestStartAdd( 0, dlg.m_SelectedQuest )`

### CPageTalk::OnBnClickedButtonQuestAdd1 — [L301–306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L301-L306)

`void CPageTalk::OnBnClickedButtonQuestAdd1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L304) **binary_expression** `dlg.DoModal() == IDOK`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L304) **call_expression** `dlg.DoModal()`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L304) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L305) **call_expression** `QuestStartAdd( 1, dlg.m_SelectedQuest )`

### CPageTalk::OnBnClickedButtonQuestAdd2 — [L308–313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L308-L313)

`void CPageTalk::OnBnClickedButtonQuestAdd2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L311) **binary_expression** `dlg.DoModal() == IDOK`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L311) **call_expression** `dlg.DoModal()`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L311) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L312) **call_expression** `QuestStartAdd( 2, dlg.m_SelectedQuest )`

### CPageTalk::OnBnClickedButtonQuestAdd3 — [L315–320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L315-L320)

`void CPageTalk::OnBnClickedButtonQuestAdd3()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L318) **binary_expression** `dlg.DoModal() == IDOK`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L318) **call_expression** `dlg.DoModal()`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L318) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L319) **call_expression** `QuestStartAdd( 3, dlg.m_SelectedQuest )`

### CPageTalk::OnBnClickedButtonQuestAdd4 — [L322–327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L322-L327)

`void CPageTalk::OnBnClickedButtonQuestAdd4()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L325) **binary_expression** `dlg.DoModal() == IDOK`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L325) **call_expression** `dlg.DoModal()`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L325) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L326) **call_expression** `QuestStartAdd( 4, dlg.m_SelectedQuest )`

### CPageTalk::OnBnClickedButtonQuestDel0 — [L329–332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L329-L332)

`void CPageTalk::OnBnClickedButtonQuestDel0()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L331) **call_expression** `QuestStartDel( 0 )`

### CPageTalk::OnBnClickedButtonQuestDel1 — [L334–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L334-L337)

`void CPageTalk::OnBnClickedButtonQuestDel1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L336) **call_expression** `QuestStartDel( 1 )`

### CPageTalk::OnBnClickedButtonQuestDel2 — [L339–342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L339-L342)

`void CPageTalk::OnBnClickedButtonQuestDel2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L341) **call_expression** `QuestStartDel( 2 )`

### CPageTalk::OnBnClickedButtonQuestDel3 — [L344–347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L344-L347)

`void CPageTalk::OnBnClickedButtonQuestDel3()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L346) **call_expression** `QuestStartDel( 3 )`

### CPageTalk::OnBnClickedButtonQuestDel4 — [L349–352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L349-L352)

`void CPageTalk::OnBnClickedButtonQuestDel4()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L351) **call_expression** `QuestStartDel( 4 )`

### CPageTalk::OnBnClickedButtonQuestInsertProg — [L354–367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L354-L367)

`void CPageTalk::OnBnClickedButtonQuestInsertProg()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L356) **call_expression** `GetWin_Num_int( this, IDC_EDIT_QUEST_INSERT_PROG )`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L356) **init_declarator** `dwID = GetWin_Num_int( this, IDC_EDIT_QUEST_INSERT_PROG )`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L357) **call_expression** `GLQuestMan::GetInstance()`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L357) **call_expression** `GLQuestMan::GetInstance().Find ( dwID )`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L357) **init_declarator** `* pQUEST = GLQuestMan::GetInstance().Find ( dwID )`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L358) **if_statement** `if ( !pQUEST )`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L358) **unary_expression** `!pQUEST`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L360) **call_expression** `MessageBox( "<string>" )`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L361) **return_statement** `return;`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L364) **assignment_expression** `m_Talk.m_dwACTION_PARAM1 = pQUEST->m_sNID.dwID`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L365) **assignment_expression** `m_Talk.m_dwACTION_PARAM2 = 0`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L366) **call_expression** `ShowQuestProgress()`

### CPageTalk::OnBnClickedButtonQuestAddProg — [L369–385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L369-L385)

`void CPageTalk::OnBnClickedButtonQuestAddProg()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L372) **binary_expression** `dlg.DoModal() == IDOK`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L372) **call_expression** `dlg.DoModal()`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L372) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L374) **call_expression** `GLQuestMan::GetInstance()`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L374) **call_expression** `GLQuestMan::GetInstance().Find ( dlg.m_SelectedQuest )`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L374) **init_declarator** `* pQUEST = GLQuestMan::GetInstance().Find ( dlg.m_SelectedQuest )`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L375) **if_statement** `if ( !pQUEST )`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L375) **unary_expression** `!pQUEST`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L377) **call_expression** `MessageBox( "<string>" )`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L378) **return_statement** `return;`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L381) **assignment_expression** `m_Talk.m_dwACTION_PARAM1 = pQUEST->m_sNID.dwID`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L382) **assignment_expression** `m_Talk.m_dwACTION_PARAM2 = 0`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L383) **call_expression** `ShowQuestProgress()`

### CPageTalk::OnBnClickedButtonQuestDelProg — [L387–398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L387-L398)

`void CPageTalk::OnBnClickedButtonQuestDelProg()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L390) **call_expression** `strTemp.Format ( "<string>", m_Talk.m_dwACTION_PARAM1 )`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L392) **binary_expression** `MB_YESNO \| MB_ICONASTERISK`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L392) **binary_expression** `MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L392) **call_expression** `MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK )`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L392) **if_statement** `if ( MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES )`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L394) **assignment_expression** `m_Talk.m_dwACTION_PARAM1 = UINT_MAX`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L395) **assignment_expression** `m_Talk.m_dwACTION_PARAM2 = 0`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L396) **call_expression** `ShowQuestProgress()`

### CPageTalk::OnBnClickedButtonQuestStep — [L400–406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L400-L406)

`void CPageTalk::OnBnClickedButtonQuestStep()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L402) **call_expression** `m_listQuestStep.GetCurSel ()`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L402) **init_declarator** `nIndex = m_listQuestStep.GetCurSel ()`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L403) **binary_expression** `LB_ERR==nIndex`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L403) **if_statement** `if ( LB_ERR==nIndex )`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L403) **return_statement** `return;`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L404) **assignment_expression** `m_Talk.m_dwACTION_PARAM2 = nIndex`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L405) **call_expression** `ShowQuestProgress()`

### CPageTalk::OnBnClickedButtonItemInsert — [L408–429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L408-L429)

`void CPageTalk::OnBnClickedButtonItemInsert()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L410) **call_expression** `GetWin_Num_int( this, IDC_EDIT_ITEM_INSERT_MID )`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L410) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_ITEM_INSERT_MID )`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L411) **call_expression** `GetWin_Num_int( this, IDC_EDIT_ITEM_INSERT_SID )`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L411) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_ITEM_INSERT_SID )`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L412) **call_expression** `GLItemMan::GetInstance()`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L412) **call_expression** `GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L412) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L413) **if_statement** `if ( !pITEM )`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L413) **unary_expression** `!pITEM`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L415) **call_expression** `MessageBox( "<string>" )`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L416) **return_statement** `return;`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L419) **assignment_expression** `m_Talk.m_dwACTION_PARAM2 = pITEM->sBasicOp.sNativeID.dwID`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L424) **assignment_expression** `snpc_item.dwItemID = m_Talk.m_dwACTION_PARAM2`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L425) **assignment_expression** `snpc_item.wItemNum = 1`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L426) **assignment_expression** `m_Talk.m_sResultItem[0] = snpc_item`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L428) **call_expression** `ShowItem()`

### CPageTalk::OnBnClickedButtonItemAdd — [L431–446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L431-L446)

`void CPageTalk::OnBnClickedButtonItemAdd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L434) **binary_expression** `dlg.DoModal() == IDOK`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L434) **call_expression** `dlg.DoModal()`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L434) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L436) **call_expression** `GLItemMan::GetInstance()`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L436) **call_expression** `GLItemMan::GetInstance().GetItem( dlg.m_SELECTED )`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L436) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( dlg.m_SELECTED )`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L437) **if_statement** `if ( !pITEM )`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L437) **unary_expression** `!pITEM`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L439) **call_expression** `MessageBox( "<string>" )`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L440) **return_statement** `return;`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L443) **assignment_expression** `m_Talk.m_dwACTION_PARAM2 = pITEM->sBasicOp.sNativeID.dwID`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L444) **call_expression** `ShowItem()`

### CPageTalk::OnBnClickedButtonItemDel — [L448–460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L448-L460)

`void CPageTalk::OnBnClickedButtonItemDel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L450) **init_declarator** `sID( m_Talk.m_dwACTION_PARAM2 )`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L453) **call_expression** `strTemp.Format ( "<string>", sID.wMainID, sID.wSubID )`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L455) **binary_expression** `MB_YESNO \| MB_ICONASTERISK`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L455) **binary_expression** `MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L455) **call_expression** `MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK )`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L455) **if_statement** `if ( MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES )`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L457) **assignment_expression** `m_Talk.m_dwACTION_PARAM2 = UINT_MAX`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L458) **call_expression** `ShowItem()`

### CPageTalk::OnBnClickedButtonRandomAdd — [L462–494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L462-L494)

`void CPageTalk::OnBnClickedButtonRandomAdd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L464) **if_statement** `if ( !m_pNpcDialogueSet )`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L464) **return_statement** `return;`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L464) **unary_expression** `!m_pNpcDialogueSet`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L467) **binary_expression** `dlg.DoModal() == IDOK`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L467) **call_expression** `dlg.DoModal()`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L467) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L469) **init_declarator** `nID = dlg.m_dwNpcID`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L471) **binary_expression** `nID == UINT_MAX`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L471) **if_statement** `if ( nID == UINT_MAX )`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L471) **return_statement** `return;`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L473) **call_expression** `m_pNpcDialogueSet->GetDialogue( nID )`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L473) **init_declarator** `* pNpcDialogue = m_pNpcDialogueSet->GetDialogue( nID )`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L475) **if_statement** `if ( !pNpcDialogue )`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L475) **return_statement** `return;`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L475) **unary_expression** `!pNpcDialogue`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L477) **call_expression** `pNpcDialogue->FindNonCondition()`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L477) **init_declarator** `dwIndex = pNpcDialogue->FindNonCondition()`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L478) **assignment_expression** `dwIndex = 0`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L478) **binary_expression** `dwIndex==UINT_MAX`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L478) **if_statement** `if ( dwIndex==UINT_MAX )`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L480) **call_expression** `pNpcDialogue->GetDlgCase(dwIndex)`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L480) **init_declarator** `* pDlgCase = pNpcDialogue->GetDlgCase(dwIndex)`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L481) **if_statement** `if ( !pDlgCase )`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L481) **return_statement** `return;`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L481) **unary_expression** `!pDlgCase`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L483) **binary_expression** `i < MAX_RANDOM_PAGE`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L483) **for_statement** `for ( int i = 0; i < MAX_RANDOM_PAGE; ++i )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L483) **init_declarator** `i = 0`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L483) **update_expression** `++i`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L485) **binary_expression** `m_Talk.m_dwRandomPageID[i] == UINT_MAX`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L485) **if_statement** `if ( m_Talk.m_dwRandomPageID[i] == UINT_MAX )`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L487) **assignment_expression** `m_Talk.m_dwRandomPageID[i] = nID`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L488) **break_statement** `break;`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L492) **call_expression** `ShowRandom()`

### CPageTalk::OnBnClickedButtonRandomDel — [L496–511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L496-L511)

`void CPageTalk::OnBnClickedButtonRandomDel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L498) **init_declarator** `nItem = -1`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L500) **assignment_expression** `nItem = m_listRandom.GetNextItem( nItem, LVIS_SELECTED )`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L500) **call_expression** `m_listRandom.GetNextItem( nItem, LVIS_SELECTED )`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L501) **binary_expression** `nItem < 0`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L501) **binary_expression** `nItem < 0 \|\| nItem >= MAX_RANDOM_PAGE`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L501) **binary_expression** `nItem >= MAX_RANDOM_PAGE`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L501) **if_statement** `if ( nItem < 0 \|\| nItem >= MAX_RANDOM_PAGE )`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L501) **return_statement** `return;`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L503) **binary_expression** `i < MAX_RANDOM_PAGE`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L503) **binary_expression** `nItem+1`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L503) **for_statement** `for ( int i = nItem+1; i < MAX_RANDOM_PAGE; ++i )`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L503) **init_declarator** `i = nItem+1`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L503) **update_expression** `++i`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L505) **assignment_expression** `m_Talk.m_dwRandomPageID[i-1] = m_Talk.m_dwRandomPageID[i]`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L505) **binary_expression** `i-1`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L508) **assignment_expression** `m_Talk.m_dwRandomPageID[MAX_RANDOM_PAGE-1] = UINT_MAX`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L508) **binary_expression** `MAX_RANDOM_PAGE-1`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L510) **call_expression** `ShowRandom()`

### CPageTalk::OnBnClickedButtonRandomReset — [L513–521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L513-L521)

`void CPageTalk::OnBnClickedButtonRandomReset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L515) **binary_expression** `i < MAX_RANDOM_PAGE`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L515) **for_statement** `for ( int i = 0; i < MAX_RANDOM_PAGE; ++i )`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L515) **init_declarator** `i = 0`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L515) **update_expression** `++i`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L517) **assignment_expression** `m_Talk.m_dwRandomPageID[i] = UINT_MAX`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L520) **call_expression** `ShowRandom()`

### CPageTalk::OnBnClickedButtonBuslist — [L523–532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L523-L532)

`void CPageTalk::OnBnClickedButtonBuslist()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L525) **init_declarator** `szFilter = "<string>"`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L527) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L527) **init_declarator** `dlg(TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this)`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L529) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = GLOGIC::GetPath ()`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L529) **call_expression** `GLOGIC::GetPath ()`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L530) **binary_expression** `dlg.DoModal() == IDOK`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L530) **call_expression** `dlg.DoModal()`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L530) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L531) **call_expression** `SetWin_Text ( this, IDC_EDIT_BUS_LIST, dlg.GetFileName().GetString() )`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L531) **call_expression** `dlg.GetFileName()`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L531) **call_expression** `dlg.GetFileName().GetString()`

## Global, member initializer and inline expression evidence
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L17) **call_expression** `IMPLEMENT_DYNAMIC(CPageTalk, CPropertyPage)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L47) **call_expression** `BEGIN_MESSAGE_MAP(CPageTalk, CPropertyPage)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L48) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CANCEL, OnBnClickedButtonCancel)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L49) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_OK, OnBnClickedButtonOk)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L50) **call_expression** `ON_CBN_SELCHANGE(IDC_COMBO_ACTION_TYPE, OnCbnSelchangeComboActionType)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L51) **call_expression** `ON_CBN_SELCHANGE(IDC_COMBO_ACTION_DATA, OnCbnSelchangeComboActionData)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L52) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CONDITION_EDIT, OnBnClickedButtonConditionEdit)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L53) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CONDITION_DELETE, OnBnClickedButtonConditionDelete)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L54) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_QUEST_INSERT_0, OnBnClickedButtonQuestInsert0)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L55) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_QUEST_INSERT_1, OnBnClickedButtonQuestInsert1)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L56) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_QUEST_INSERT_2, OnBnClickedButtonQuestInsert2)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L57) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_QUEST_INSERT_3, OnBnClickedButtonQuestInsert3)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L58) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_QUEST_INSERT_4, OnBnClickedButtonQuestInsert4)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L59) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_QUEST_ADD_0, OnBnClickedButtonQuestAdd0)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L60) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_QUEST_ADD_1, OnBnClickedButtonQuestAdd1)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L61) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_QUEST_ADD_2, OnBnClickedButtonQuestAdd2)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L62) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_QUEST_ADD_3, OnBnClickedButtonQuestAdd3)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L63) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_QUEST_ADD_4, OnBnClickedButtonQuestAdd4)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L64) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_QUEST_DEL_0, OnBnClickedButtonQuestDel0)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L65) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_QUEST_DEL_1, OnBnClickedButtonQuestDel1)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L66) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_QUEST_DEL_2, OnBnClickedButtonQuestDel2)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L67) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_QUEST_DEL_3, OnBnClickedButtonQuestDel3)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L68) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_QUEST_DEL_4, OnBnClickedButtonQuestDel4)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L69) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_QUEST_INSERT_PROG, OnBnClickedButtonQuestInsertProg)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L70) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_QUEST_ADD_PROG, OnBnClickedButtonQuestAddProg)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L71) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_QUEST_DEL_PROG, OnBnClickedButtonQuestDelProg)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L72) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_QUEST_STEP, OnBnClickedButtonQuestStep)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L73) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ITEM_INSERT, OnBnClickedButtonItemInsert)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L74) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ITEM_ADD, OnBnClickedButtonItemAdd)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L75) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ITEM_DEL, OnBnClickedButtonItemDel)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L76) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_RANDOM_ADD, OnBnClickedButtonRandomAdd)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L77) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_RANDOM_DEL, OnBnClickedButtonRandomDel)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L78) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_RANDOM_RESET, OnBnClickedButtonRandomReset)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L79) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_BUSLIST, OnBnClickedButtonBuslist)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L80) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`ActiveActionAnswer`](../../symbols/1b.md#sym-1bcf08ac571677db35762231c180649ff7403e95): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L117), [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L123)
- [`ActiveActionCondition`](../../symbols/8e.md#sym-8e268d9225c4ced858dba7784fc4b30aed9252a6): [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L219)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L47)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L87)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L29)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L40), [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L41), [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L42), [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L43)
- [`DataDefault`](../../symbols/34.md#sym-342615c99048fc966e24ba300ee92a2c18f43501): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L90)
- [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L122), [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L214)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L39)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L297), [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L304), [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L311), [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L318), [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L325), [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L372), [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L434), [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L467), [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L530)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L80)
- [`Find`](../../symbols/df.md#sym-df251b06eefdaa932e97b54fbe9a74d3e606fa61): [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L243), [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L357), [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L374)
- [`FindNonCondition`](../../symbols/99.md#sym-9944db58f9545b4e88dea682fdac78b51f23da3e): [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L477)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L260), [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L390), [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L453)
- [`GetCondition`](../../symbols/32.md#sym-32c5e397867ebbebf188387188c3ce8cbc16390b): [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L216), [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L219)
- [`GetCurSel`](../../symbols/85.md#sym-850fd480ab244bf2c02a3ab7e15c7d9db61e87d3): [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L402)
- [`GetDialogue`](../../symbols/8a.md#sym-8a1a0739461c7fe3c3313d02d66304843430c527): [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L473)
- [`GetDlgCase`](../../symbols/bb.md#sym-bb67944ece875a8683c04aecc2801685854e2cdd): [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L480)
- [`GetFileName`](../../symbols/05.md#sym-057c8cbb4d7ed63cadb52cca613d20c0ec2fbe4f): [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L531)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L243), [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L357), [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L374), [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L412), [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L436)
- [`GetItem`](../../symbols/46.md#sym-4690905761195075f97442f0ff6760ce2a90fe99): [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L412), [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L436)
- [`GetNextItem`](../../symbols/3b.md#sym-3b51b47d1041e15bcfe8e460f42f208d86bc822c): [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L500)
- [`GetPath`](../../symbols/24.md#sym-241f3f5263723308529730fbb2229f7d5728b040): [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L529)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L531)
- [`GetWin_Num_int`](../../symbols/07.md#sym-0770dc8aec616639e878512b869cf758719ec728): [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L234), [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L356), [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L410), [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L411)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L17)
- [`InitComboData`](../../symbols/e3.md#sym-e3d9fb0e0c3dc2819f60566dd4d41ca54e81594b): [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L209)
- [`InitComboType`](../../symbols/99.md#sym-99339615f2991245d6f58fa86692ed546f4243fd): [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L204)
- [`MessageBox`](../../symbols/dc.md#sym-dcbea27ed35025722528288ef19aae08b4695f52): [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L225), [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L246), [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L262), [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L360), [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L377), [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L392), [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L415), [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L439), [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L455)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L48), [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L49), [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L52), [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L53), [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L54), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L55), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L56), [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L57), [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L58), [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L59), [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L60), [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L61), [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L62), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L63), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L64), [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L65), [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L66), [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L67), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L68), [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L69), [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L70), [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L71), [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L72), [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L73), [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L74), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L75), [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L76), [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L77), [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L78), [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L79)
- [`ON_CBN_SELCHANGE`](../../symbols/f1.md#sym-f1887ad7bfdd53ec3d6bb26ef1ad04b58fe11d4e): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L50), [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L51)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L86)
- [`QuestStartAdd`](../../symbols/ad.md#sym-adce8e2293cc8a4e677c6aec3274dccf8e7d210f): [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L235), [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L298), [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L305), [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L312), [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L319), [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L326)
- [`QuestStartDel`](../../symbols/85.md#sym-852a6384319c2a0a3815a620dc8270dc2b1f5692): [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L331), [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L336), [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L341), [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L346), [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L351)
- [`QuestStartInsert`](../../symbols/f7.md#sym-f714e3070f848e6c7b4675134f5394ee99c673d5): [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L271), [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L276), [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L281), [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L286), [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L291)
- [`ResetCondition`](../../symbols/7b.md#sym-7b9afcc51991d95383b99207bb8cf15489b09a50): [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L227)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L34)
- [`SNpcTalkCondition`](../../symbols/01.md#sym-01d4f047b4a174637ee3e68a1c417b42e4338430): [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L217)
- [`SetCondition`](../../symbols/3e.md#sym-3e86ea4d8745cf93f14e3807ac0328e4af9b4fdd): [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L217)
- [`SetWin_ShowWindow`](../../symbols/1c.md#sym-1c68025cd9983f0ff82b395cb5e57f2737b7624f): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L145), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L160), [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L173), [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L186)
- [`SetWin_Text`](../../symbols/6f.md#sym-6f785900ab05dff9aa7a7452af0e8d7107feb45f): [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L531)
- [`ShowCondition`](../../symbols/a2.md#sym-a2bcbdde86e9c70c58d57c11380ed75b19774645): [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L228)
- [`ShowItem`](../../symbols/5a.md#sym-5a4fbde041f5385af8f9030958abec4cfd7acd2b): [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L190), [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L428), [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L444), [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L458)
- [`ShowQuestProgress`](../../symbols/24.md#sym-24bb70c40bf55a6b2792549a940b57e27d05ddc1): [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L196), [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L366), [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L383), [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L396), [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L405)
- [`ShowQuestStart`](../../symbols/05.md#sym-05f68a4c819d0fff6fb78f0b517e362060fe49d5): [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L193), [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L251), [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L265)
- [`ShowRandom`](../../symbols/ff.md#sym-ffa2ccc356b88ce9c457591cbd8385c3bb76b4bc): [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L199), [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L492), [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L510), [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L520)
- [`assert`](../../symbols/64.md#sym-64b5daad5073849378993ba34e058d7008293097): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L98), [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L99)

## Lexical fallback (review macro or parser coverage)
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L37) `void CPageTalk::DoDataExchange(CDataExchange* pDX)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L96) `void CPageTalk::SetTalkData ( CNpcDialogueSet* pNpcDialogueSet, CNpcTalkControl* pTalkControl )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageTalk.cpp#L105) `void CPageTalk::SetModifyData ( BOOL bModify, SNpcTalk* pTalk )`
