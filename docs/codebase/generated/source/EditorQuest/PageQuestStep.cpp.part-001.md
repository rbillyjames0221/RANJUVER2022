# RanSource/EditorQuest/PageQuestStep.cpp — part 1

[Back to file index](PageQuestStep.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L5) `EditorQuest.h` — relative-exact: [RanSource/EditorQuest/EditorQuest.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/EditorQuest.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L6) `EditorQuestDlg.h` — relative-exact: [RanSource/EditorQuest/EditorQuestDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/EditorQuestDlg.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L7) `PageQuestStep.h` — relative-exact: [RanSource/EditorQuest/PageQuestStep.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L8) `SheetWithTab.h` — relative-exact: [RanSource/EditorQuest/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L10) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L11) `DlgCrow.h` — relative-exact: [RanSource/EditorQuest/DlgCrow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgCrow.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L12) `DlgMap.h` — relative-exact: [RanSource/EditorQuest/DlgMap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgMap.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L13) `DlgItem.h` — relative-exact: [RanSource/EditorQuest/DlgItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItem.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L14) `DlgItemEdit.h` — relative-exact: [RanSource/EditorQuest/DlgItemEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L15) `DlgMobGen.h` — relative-exact: [RanSource/EditorQuest/DlgMobGen.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgMobGen.h)


## Function list
- [L21–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L21-L32) `CPageQuestStep::CPageQuestStep( LOGFONT logfont ) : CPropertyPage(CPageQuestStep::IDD) , m_pFont ( NULL ) , m_dwCurStep(UINT_MAX)` → [`CPageQuestStep`](../../symbols/95.md#sym-95e062fe0a127b135bc3cf1cda3c015d9b496582)
- [L34–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L34-L38) `CPageQuestStep::~CPageQuestStep()` → [`~CPageQuestStep`](../../symbols/0a.md#sym-0a7159f6f68d97be16a013401070f8b7aeafde07)
- [L40–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L40-L47) `void CPageQuestStep::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L90–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L90-L100) `BOOL CPageQuestStep::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L102–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L102-L118) `BOOL CPageQuestStep::QuestSet( GLQuestMan::SNODE* pQUEST )` → [`QuestSet`](../../symbols/98.md#sym-9823b983d810dffac2cee16e4eba9df3a47b1fd6)
- [L120–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L120-L123) `void CPageQuestStep::QuestClear()` → [`QuestClear`](../../symbols/e3.md#sym-e351c67a672565907fddd28cc5b1b4463c029055)
- [L125–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L125-L150) `void CPageQuestStep::QuestSave()` → [`QuestSave`](../../symbols/01.md#sym-0185c1c6ec6292f68d224b3a13658fb733b3da02)
- [L153–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L153-L162) `void CPageQuestStep::OnBnClickedButtonBack()` → [`OnBnClickedButtonBack`](../../symbols/27.md#sym-27a9ff865891163fab291e36eaf5d3020b5e52c0)
- [L164–168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L164-L168) `void CPageQuestStep::OnBnClickedButtonCancel()` → [`OnBnClickedButtonCancel`](../../symbols/11.md#sym-111529af2951b1b355646cbddb547c2d9374377d)
- [L170–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L170-L178) `void CPageQuestStep::OnBnClickedButtonSave()` → [`OnBnClickedButtonSave`](../../symbols/db.md#sym-dbae0ed1b541f34592f8728bdb45a565f9018d08)
- [L180–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L180-L191) `void CPageQuestStep::OnBnClickedButtonStepAdd()` → [`OnBnClickedButtonStepAdd`](../../symbols/80.md#sym-80515086d01a3d3cee89cc16bb34c9a60f52a519)
- [L193–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L193-L198) `void CPageQuestStep::OnBnClickedButtonStepEdit()` → [`OnBnClickedButtonStepEdit`](../../symbols/8c.md#sym-8c5fb18e4c752a97813cde6f0fc0b542a26dc758)
- [L200–226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L200-L226) `void CPageQuestStep::OnBnClickedButtonStepDel()` → [`OnBnClickedButtonStepDel`](../../symbols/2f.md#sym-2fd43d35f9aa03887ea82a35098e8e17e0e0e64b)
- [L228–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L228-L244) `void CPageQuestStep::OnBnClickedButtonStepMoveup()` → [`OnBnClickedButtonStepMoveup`](../../symbols/9d.md#sym-9da28523945c860ac2e647eb6b8d0562ec554c4c)
- [L246–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L246-L262) `void CPageQuestStep::OnBnClickedButtonStepMovedown()` → [`OnBnClickedButtonStepMovedown`](../../symbols/d6.md#sym-d6525c3546e4278dc8299d4dc36421c661ccc0e9)
- [L264–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L264-L267) `void CPageQuestStep::OnLbnSelchangeListStep()` → [`OnLbnSelchangeListStep`](../../symbols/0d.md#sym-0d230399b220af0d20fd53e772d614c360452a16)
- [L269–274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L269-L274) `void CPageQuestStep::OnLbnDblclkListStep()` → [`OnLbnDblclkListStep`](../../symbols/f0.md#sym-f0c8b880a3c8279a8936787e123480b963e6b8ef)
- [L276–284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L276-L284) `void CPageQuestStep::CheckCrowNpctalk()` → [`CheckCrowNpctalk`](../../symbols/a7.md#sym-a71f9daf805636ac49151eb2dc1f86dc1b7e7732)
- [L286–299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L286-L299) `void CPageQuestStep::OnBnClickedButtonTalknpc()` → [`OnBnClickedButtonTalknpc`](../../symbols/00.md#sym-008e0b073d6152f240c420cbcf6244f0bc1acb93)
- [L301–306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L301-L306) `void CPageQuestStep::OnBnClickedButtonTalknpcDel()` → [`OnBnClickedButtonTalknpcDel`](../../symbols/9c.md#sym-9cbd2f45f31f3965a94039e79158097e309d881d)
- [L308–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L308-L316) `void CPageQuestStep::CheckCrowGuardNPC()` → [`CheckCrowGuardNPC`](../../symbols/48.md#sym-487259ec088fe83c4e853a357a2ceb2f72c5f341)
- [L318–331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L318-L331) `void CPageQuestStep::OnBnClickedButtonGuardnpc()` → [`OnBnClickedButtonGuardnpc`](../../symbols/21.md#sym-21b3aeab0a40a79b0c691ddcb74f9528a0f2ba0c)
- [L333–338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L333-L338) `void CPageQuestStep::OnBnClickedButtonGuardnpcDel()` → [`OnBnClickedButtonGuardnpcDel`](../../symbols/43.md#sym-43d69c14c18a1ce27eae1e2b1e89abcff1bf0abd)
- [L340–348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L340-L348) `void CPageQuestStep::CheckCrowKillMob()` → [`CheckCrowKillMob`](../../symbols/b4.md#sym-b4fd70e9f39792c18108b24fca7120a9bbedd375)
- [L350–363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L350-L363) `void CPageQuestStep::OnBnClickedButtonDiemob()` → [`OnBnClickedButtonDiemob`](../../symbols/2c.md#sym-2ca4f97523030720c22560a833a4c97a33492e50)
- [L365–370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L365-L370) `void CPageQuestStep::OnBnClickedButtonDiemobDel()` → [`OnBnClickedButtonDiemobDel`](../../symbols/51.md#sym-51cf970196b4a3b96b4b1303ee5e07c2aeedf0c8)
- [L372–380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L372-L380) `void CPageQuestStep::CheckMapReachMap()` → [`CheckMapReachMap`](../../symbols/d8.md#sym-d8e4ee6f746e20750f774a08a7d9245ca1339d3c)
- [L382–395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L382-L395) `void CPageQuestStep::OnBnClickedButtonReachMap()` → [`OnBnClickedButtonReachMap`](../../symbols/b9.md#sym-b9276999de01fe69bea2079abde7d5d01160d51e)
- [L397–402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L397-L402) `void CPageQuestStep::OnBnClickedButtonReachMapDel()` → [`OnBnClickedButtonReachMapDel`](../../symbols/e4.md#sym-e49b93aefab5b83b1ed35b21c65abf6a1a06fa67)
- [L404–412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L404-L412) `void CPageQuestStep::CheckMapDefendMap()` → [`CheckMapDefendMap`](../../symbols/59.md#sym-59b98202ee28dd2c1300a4e7eb90ca68040ba2db)
- [L414–427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L414-L427) `void CPageQuestStep::OnBnClickedButtonGuardMap()` → [`OnBnClickedButtonGuardMap`](../../symbols/07.md#sym-07a040fb6b81d850c9c4c6a374d6dae0c0707dd9)
- [L429–434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L429-L434) `void CPageQuestStep::OnBnClickedButtonGuardMapDel()` → [`OnBnClickedButtonGuardMapDel`](../../symbols/d6.md#sym-d688bec50abe64557553a092a160f994d5190853)
- [L436–444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L436-L444) `void CPageQuestStep::CheckMapMoveMap()` → [`CheckMapMoveMap`](../../symbols/e7.md#sym-e79f3eff3e1fcd34695bd803d0b8b58c674f793f)
- [L446–459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L446-L459) `void CPageQuestStep::OnBnClickedStepMapEditButton()` → [`OnBnClickedStepMapEditButton`](../../symbols/da.md#sym-dabdc0c078257501bddc0c7da7050ab741ece23d)
- [L461–466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L461-L466) `void CPageQuestStep::OnBnClickedStepMapEditDel()` → [`OnBnClickedStepMapEditDel`](../../symbols/e2.md#sym-e263acc75fe8f05cb71548a5e0cb30dee682b13e)
- [L468–498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L468-L498) `void CPageQuestStep::ShowItemGain()` → [`ShowItemGain`](../../symbols/0b.md#sym-0bd9d930ed0fe0889ed396197bc3439ad0ecec9e)
- [L500–530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L500-L530) `void CPageQuestStep::ShowItemRemove()` → [`ShowItemRemove`](../../symbols/b6.md#sym-b6addf2644a6d0a13f1a56dad9aa4aa4d40b4abc)
- [L532–563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L532-L563) `void CPageQuestStep::ShowItemGen()` → [`ShowItemGen`](../../symbols/5e.md#sym-5e901f9629b3b27818686ab5af5c5082d48f93ec)
- [L565–583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L565-L583) `void CPageQuestStep::OnBnClickedButtonItemAddGain()` → [`OnBnClickedButtonItemAddGain`](../../symbols/59.md#sym-5998f8e1ea151ea6316182e60fed7982f3faf014)
- [L585–606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L585-L606) `void CPageQuestStep::OnBnClickedButtonItemDelGain()` → [`OnBnClickedButtonItemDelGain`](../../symbols/de.md#sym-de247bd7ff1ad7b494de233aaacde0288580e795)
- [L608–627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L608-L627) `void CPageQuestStep::OnBnClickedButtonItemEditGain()` → [`OnBnClickedButtonItemEditGain`](../../symbols/e7.md#sym-e7913c65d9eb1ec7eea7c2256825157c3852ef31)
- [L629–645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L629-L645) `void CPageQuestStep::OnBnClickedButtonItemInsertGain()` → [`OnBnClickedButtonItemInsertGain`](../../symbols/2c.md#sym-2c1bc798e8291b30dab08269b2d408e3d056c7dc)
- [L647–663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L647-L663) `void CPageQuestStep::OnBnClickedButtonItemAddRemove()` → [`OnBnClickedButtonItemAddRemove`](../../symbols/f5.md#sym-f5f629d2de0d65cee3d90cd2bb1683526632baa7)
- [L665–687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L665-L687) `void CPageQuestStep::OnBnClickedButtonItemDelRemove()` → [`OnBnClickedButtonItemDelRemove`](../../symbols/35.md#sym-35d59a551026f1ad7dd747b289ff2a2157ce0c44)
- [L689–703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L689-L703) `void CPageQuestStep::OnBnClickedButtonItemInsertRemove()` → [`OnBnClickedButtonItemInsertRemove`](../../symbols/c2.md#sym-c2aea16ae4028d6cafe07447b5ce2f4fe202e313)
- [L705–724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L705-L724) `void CPageQuestStep::OnBnClickedButtonItemAddGen()` → [`OnBnClickedButtonItemAddGen`](../../symbols/08.md#sym-08e5cd79612ec334ea8cd7ed094c58b360241eda)
- [L726–748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L726-L748) `void CPageQuestStep::OnBnClickedButtonItemDelGen()` → [`OnBnClickedButtonItemDelGen`](../../symbols/91.md#sym-913191923c8e3316970e87ea3470fae1e72d9e45)
- [L750–769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L750-L769) `void CPageQuestStep::OnBnClickedButtonItemEditGen()` → [`OnBnClickedButtonItemEditGen`](../../symbols/d4.md#sym-d43da62ed15f3d18ed8afa59f652a2ee2f414b0d)
- [L771–788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L771-L788) `void CPageQuestStep::OnBnClickedButtonItemInsertGen()` → [`OnBnClickedButtonItemInsertGen`](../../symbols/6a.md#sym-6a647f36bae3ae4153c2bef15f781ec3aa5eae15)
- [L790–826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L790-L826) `void CPageQuestStep::OnBnClickedButtonStepOk()` → [`OnBnClickedButtonStepOk`](../../symbols/9d.md#sym-9df08673d712243c8d0b562c24da2ae4f0c90340)
- [L828–839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L828-L839) `void CPageQuestStep::OnBnClickedButtonStepCancel()` → [`OnBnClickedButtonStepCancel`](../../symbols/fc.md#sym-fc03113e4878e1313fda44f8d7a4f048476425ee)


### CPageQuestStep::CPageQuestStep — [L21–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L21-L32)

`CPageQuestStep::CPageQuestStep( LOGFONT logfont ) : CPropertyPage(CPageQuestStep::IDD) , m_pFont ( NULL ) , m_dwCurStep(UINT_MAX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L26) **assignment_expression** `m_bDlgInit = FALSE`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L27) **assignment_expression** `m_pFont = new CFont()`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L27) **new_expression** `new CFont()`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L28) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L30) **assignment_expression** `m_pQuest = NULL`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L31) **assignment_expression** `m_DummyQuest.pQUEST = new GLQUEST`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L31) **new_expression** `new GLQUEST`


### CPageQuestStep::~CPageQuestStep — [L34–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L34-L38)

`CPageQuestStep::~CPageQuestStep()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L36) **call_expression** `SAFE_DELETE ( m_pFont )`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L37) **call_expression** `SAFE_DELETE ( m_DummyQuest.pQUEST )`


### CPageQuestStep::DoDataExchange — [L40–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L40-L47)

`void CPageQuestStep::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L42) **call_expression** `CPropertyPage::DoDataExchange(pDX)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L43) **call_expression** `DDX_Control(pDX, IDC_LIST_STEP, m_ListStep)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L44) **call_expression** `DDX_Control(pDX, IDC_LIST_ITEM_GAIN, m_ListItemGain)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L45) **call_expression** `DDX_Control(pDX, IDC_LIST_ITEM_REMOVE, m_ListItemRemove)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L46) **call_expression** `DDX_Control(pDX, IDC_LIST_ITEM_GEN, m_ListItemGenerate)`


### CPageQuestStep::OnInitDialog — [L90–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L90-L100)

`BOOL CPageQuestStep::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L92) **call_expression** `CPropertyPage::OnInitDialog()`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L94) **assignment_expression** `m_bDlgInit = TRUE`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L96) **call_expression** `DataDefault()`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L97) **call_expression** `DataShow()`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L99) **return_statement** `return TRUE;`


### CPageQuestStep::QuestSet — [L102–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L102-L118)

`BOOL CPageQuestStep::QuestSet( GLQuestMan::SNODE* pQUEST )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L104) **if_statement** `if ( m_pQuest )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L104) **return_statement** `return FALSE;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L106) **assignment_expression** `m_pQuest = pQUEST`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L107) **assignment_expression** `*m_DummyQuest.pQUEST = *m_pQuest->pQUEST`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L108) **assignment_expression** `m_DummyQuest.pQUEST->m_ProgressEvent = m_pQuest->pQUEST->m_ProgressEvent`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L109) **assignment_expression** `m_DummyQuest.strFILE = m_pQuest->strFILE.c_str()`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L109) **call_expression** `m_pQuest->strFILE.c_str()`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L111) **if_statement** `if ( m_bDlgInit )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L113) **call_expression** `DataDefault()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L114) **call_expression** `DataShow()`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L117) **return_statement** `return TRUE;`


### CPageQuestStep::QuestClear — [L120–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L120-L123)

`void CPageQuestStep::QuestClear()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L122) **assignment_expression** `m_pQuest = NULL`


### CPageQuestStep::QuestSave — [L125–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L125-L150)

`void CPageQuestStep::QuestSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L127) **call_expression** `GLQuestMan::GetInstance()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L127) **call_expression** `GLQuestMan::GetInstance().GetMap()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L127) **init_declarator** `& m_mapQuestMap = GLQuestMan::GetInstance().GetMap()`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L128) **call_expression** `m_mapQuestMap.find( m_DummyQuest.pQUEST->m_sNID.dwID )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L128) **init_declarator** `iter_pos = m_mapQuestMap.find( m_DummyQuest.pQUEST->m_sNID.dwID )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L129) **binary_expression** `iter_pos == m_mapQuestMap.end()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L129) **call_expression** `m_mapQuestMap.end()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L129) **if_statement** `if ( iter_pos == m_mapQuestMap.end() )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L129) **return_statement** `return;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L131) **binary_expression** `iter_pos->second.strFILE != m_DummyQuest.strFILE`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L131) **if_statement** `if ( iter_pos->second.strFILE != m_DummyQuest.strFILE )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L133) **call_expression** `GLQuestMan::GetInstance()`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L133) **call_expression** `GLQuestMan::GetInstance().GetPath()`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L133) **init_declarator** `strTemp = GLQuestMan::GetInstance().GetPath()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L135) **assignment_expression** `strTemp += iter_pos->second.strFILE.c_str()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L135) **call_expression** `iter_pos->second.strFILE.c_str()`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L136) **call_expression** `DeleteFile( strTemp )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L136) **if_statement** `if ( !DeleteFile( strTemp ) )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L136) **unary_expression** `!DeleteFile( strTemp )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L138) **call_expression** `MessageBox( "<string>",strTemp, MB_OK )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L141) **assignment_expression** `iter_pos->second.strFILE = m_DummyQuest.strFILE`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L144) **assignment_expression** `*iter_pos->second.pQUEST = *m_DummyQuest.pQUEST`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L145) **if_statement** `if ( iter_pos->second.pQUEST )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L147) **assignment_expression** `iter_pos->second.pQUEST->m_ProgressEvent = m_DummyQuest.pQUEST->m_ProgressEvent`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L148) **call_expression** `iter_pos->second.pQUEST->SAVE( iter_pos->second.strFILE.c_str() )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L148) **call_expression** `iter_pos->second.strFILE.c_str()`


### CPageQuestStep::OnBnClickedButtonBack — [L153–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L153-L162)

`void CPageQuestStep::OnBnClickedButtonBack()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L155) **call_expression** `DataSave()`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L155) **if_statement** `if ( DataSave() )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L157) **call_expression** `GLQuestMan::GetInstance()`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L157) **call_expression** `GLQuestMan::GetInstance().DoModified ()`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L158) **call_expression** `QuestSave()`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L159) **call_expression** `m_pSheetTab->ActiveQuestBasicPage( QUEST_STEP_PAGE, m_pQuest )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L160) **assignment_expression** `m_pQuest = NULL`


### CPageQuestStep::OnBnClickedButtonCancel — [L164–168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L164-L168)

`void CPageQuestStep::OnBnClickedButtonCancel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L166) **assignment_expression** `m_pQuest = NULL`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L167) **call_expression** `m_pSheetTab->ActiveQuestTreePage ()`


### CPageQuestStep::OnBnClickedButtonSave — [L170–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L170-L178)

`void CPageQuestStep::OnBnClickedButtonSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L172) **call_expression** `DataSave()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L172) **if_statement** `if ( DataSave() )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L174) **call_expression** `QuestSave()`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L175) **assignment_expression** `m_pQuest = NULL`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L176) **call_expression** `m_pSheetTab->ActiveQuestTreePage ()`


### CPageQuestStep::OnBnClickedButtonStepAdd — [L180–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L180-L191)

`void CPageQuestStep::OnBnClickedButtonStepAdd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L182) **if_statement** `if ( !m_DummyQuest.pQUEST )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L182) **return_statement** `return;`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L182) **unary_expression** `!m_DummyQuest.pQUEST`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L184) **call_expression** `StepSave()`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L185) **assignment_expression** `m_dwCurStep = UINT_MAX`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L186) **call_expression** `GLQUEST_STEP()`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L186) **call_expression** `m_DummyQuest.pQUEST->m_vecProgStep.push_back ( GLQUEST_STEP() )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L187) **call_expression** `DataShow()`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L188) **binary_expression** `(DWORD) m_DummyQuest.pQUEST->m_vecProgStep.size()-1`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L188) **call_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size()`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L188) **cast_expression** `(DWORD) m_DummyQuest.pQUEST->m_vecProgStep.size()`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L188) **init_declarator** `dwCurSel = (DWORD) m_DummyQuest.pQUEST->m_vecProgStep.size()-1`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L189) **call_expression** `m_ListStep.SetCurSel(dwCurSel)`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L190) **call_expression** `StepShow()`


### CPageQuestStep::OnBnClickedButtonStepEdit — [L193–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L193-L198)

`void CPageQuestStep::OnBnClickedButtonStepEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L195) **assignment_expression** `m_dwCurStep = UINT_MAX`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L196) **call_expression** `DataSave ()`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L197) **call_expression** `StepShow ()`


### CPageQuestStep::OnBnClickedButtonStepDel — [L200–226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L200-L226)

`void CPageQuestStep::OnBnClickedButtonStepDel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L202) **if_statement** `if ( !m_DummyQuest.pQUEST )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L202) **return_statement** `return;`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L202) **unary_expression** `!m_DummyQuest.pQUEST`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L204) **call_expression** `DataSave()`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L206) **call_expression** `m_ListStep.GetCurSel()`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L206) **init_declarator** `nIndex = m_ListStep.GetCurSel()`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L207) **binary_expression** `nIndex==LB_ERR`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L207) **if_statement** `if ( nIndex==LB_ERR )`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L208) **return_statement** `return;`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L210) **call_expression** `m_ListStep.GetItemData ( nIndex )`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L210) **cast_expression** `(DWORD) m_ListStep.GetItemData ( nIndex )`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L210) **init_declarator** `dwStep = (DWORD) m_ListStep.GetItemData ( nIndex )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L211) **binary_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size() <= dwStep`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L211) **call_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size()`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L211) **if_statement** `if ( m_DummyQuest.pQUEST->m_vecProgStep.size() <= dwStep )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L211) **return_statement** `return;`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L213) **call_expression** `StepSave()`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L214) **assignment_expression** `m_dwCurStep = UINT_MAX`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L216) **call_expression** `m_ListStep.SetCurSel(LB_ERR)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L218) **call_expression** `MessageBox ( "<string>", "<string>", MB_YESNO )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L218) **init_declarator** `nReturn = MessageBox ( "<string>", "<string>", MB_YESNO )`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L219) **binary_expression** `nReturn==IDYES`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L219) **if_statement** `if ( nReturn==IDYES )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L221) **binary_expression** `m_DummyQuest.pQUEST->m_vecProgStep.begin()+dwStep`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L221) **call_expression** `m_DummyQuest.pQUEST->m_vecProgStep.begin()`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L221) **init_declarator** `iter = m_DummyQuest.pQUEST->m_vecProgStep.begin()+dwStep`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L222) **binary_expression** `iter+1`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L222) **call_expression** `m_DummyQuest.pQUEST->m_vecProgStep.erase ( iter, iter+1 )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L225) **call_expression** `DataShow()`


### CPageQuestStep::OnBnClickedButtonStepMoveup — [L228–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L228-L244)

`void CPageQuestStep::OnBnClickedButtonStepMoveup()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L230) **if_statement** `if ( !m_DummyQuest.pQUEST )`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L230) **return_statement** `return;`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L230) **unary_expression** `!m_DummyQuest.pQUEST`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L232) **call_expression** `DataSave ()`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L234) **call_expression** `m_ListStep.GetCurSel()`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L234) **init_declarator** `nIndex = m_ListStep.GetCurSel()`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L235) **binary_expression** `nIndex==LB_ERR`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L235) **if_statement** `if ( nIndex==LB_ERR )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L236) **return_statement** `return;`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L238) **call_expression** `m_ListStep.GetItemData ( nIndex )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L238) **cast_expression** `(DWORD) m_ListStep.GetItemData ( nIndex )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L238) **init_declarator** `dwID = (DWORD) m_ListStep.GetItemData ( nIndex )`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L239) **assignment_expression** `dwID = m_DummyQuest.pQUEST->ToUpStep(dwID)`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L239) **call_expression** `m_DummyQuest.pQUEST->ToUpStep(dwID)`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L240) **call_expression** `m_ListStep.SetCurSel ( dwID )`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L241) **call_expression** `DataShow()`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L242) **call_expression** `StepShow()`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L243) **call_expression** `m_ListStep.SetCurSel ( dwID )`


### CPageQuestStep::OnBnClickedButtonStepMovedown — [L246–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L246-L262)

`void CPageQuestStep::OnBnClickedButtonStepMovedown()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L248) **if_statement** `if ( !m_DummyQuest.pQUEST )`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L248) **return_statement** `return;`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L248) **unary_expression** `!m_DummyQuest.pQUEST`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L250) **call_expression** `DataSave ()`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L252) **call_expression** `m_ListStep.GetCurSel()`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L252) **init_declarator** `nIndex = m_ListStep.GetCurSel()`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L253) **binary_expression** `nIndex==LB_ERR`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L253) **if_statement** `if ( nIndex==LB_ERR )`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L254) **return_statement** `return;`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L256) **call_expression** `m_ListStep.GetItemData ( nIndex )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L256) **cast_expression** `(DWORD) m_ListStep.GetItemData ( nIndex )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L256) **init_declarator** `dwID = (DWORD) m_ListStep.GetItemData ( nIndex )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L257) **assignment_expression** `dwID = m_DummyQuest.pQUEST->ToDownStep(dwID)`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L257) **call_expression** `m_DummyQuest.pQUEST->ToDownStep(dwID)`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L258) **call_expression** `m_ListStep.SetCurSel ( dwID )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L259) **call_expression** `DataShow ()`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L260) **call_expression** `StepShow ()`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L261) **call_expression** `m_ListStep.SetCurSel ( dwID )`


### CPageQuestStep::OnLbnSelchangeListStep — [L264–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L264-L267)

`void CPageQuestStep::OnLbnSelchangeListStep()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CPageQuestStep::OnLbnDblclkListStep — [L269–274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L269-L274)

`void CPageQuestStep::OnLbnDblclkListStep()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L271) **assignment_expression** `m_dwCurStep = UINT_MAX`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L272) **call_expression** `DataSave ()`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L273) **call_expression** `StepShow ()`


### CPageQuestStep::CheckCrowNpctalk — [L276–284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L276-L284)

`void CPageQuestStep::CheckCrowNpctalk()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L278) **call_expression** `GetWin_Num_int( this, IDC_EDIT_TALKNPC_MID )`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L278) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_TALKNPC_MID )`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L279) **call_expression** `GetWin_Num_int( this, IDC_EDIT_TALKNPC_SID )`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L279) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_TALKNPC_SID )`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L280) **init_declarator** `strNAME = "<string>"`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L281) **call_expression** `GLCrowDataMan::GetInstance()`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L281) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData( wMID, wSID )`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L281) **init_declarator** `* pCROW = GLCrowDataMan::GetInstance().GetCrowData( wMID, wSID )`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L282) **assignment_expression** `strNAME = pCROW->GetName()`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L282) **call_expression** `pCROW->GetName()`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L282) **if_statement** `if ( pCROW )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L283) **call_expression** `SetWin_Text( this, IDC_EDIT_TALKNPC_NAME, strNAME.c_str() )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L283) **call_expression** `strNAME.c_str()`


### CPageQuestStep::OnBnClickedButtonTalknpc — [L286–299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L286-L299)

`void CPageQuestStep::OnBnClickedButtonTalknpc()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L289) **binary_expression** `dlg.DoModal() == IDOK`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L289) **call_expression** `dlg.DoModal()`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L289) **if_statement** `if( dlg.DoModal() == IDOK )`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L291) **call_expression** `GLCrowDataMan::GetInstance()`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L291) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData( dlg.m_SELECTED )`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L291) **init_declarator** `* pCROW = GLCrowDataMan::GetInstance().GetCrowData( dlg.m_SELECTED )`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L292) **if_statement** `if ( pCROW )`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L294) **call_expression** `SetWin_Num_int( this, IDC_EDIT_TALKNPC_MID, pCROW->m_sBasic.sNativeID.wMainID )`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L295) **call_expression** `SetWin_Num_int( this, IDC_EDIT_TALKNPC_SID, pCROW->m_sBasic.sNativeID.wSubID )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L296) **call_expression** `CheckCrowNpctalk()`


### CPageQuestStep::OnBnClickedButtonTalknpcDel — [L301–306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L301-L306)

`void CPageQuestStep::OnBnClickedButtonTalknpcDel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L303) **call_expression** `SNATIVEID(false)`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L303) **call_expression** `SetWin_Num_int( this, IDC_EDIT_TALKNPC_MID, SNATIVEID(false).wMainID )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L304) **call_expression** `SNATIVEID(false)`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L304) **call_expression** `SetWin_Num_int( this, IDC_EDIT_TALKNPC_SID, SNATIVEID(false).wSubID )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L305) **call_expression** `CheckCrowNpctalk()`


### CPageQuestStep::CheckCrowGuardNPC — [L308–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L308-L316)

`void CPageQuestStep::CheckCrowGuardNPC()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L310) **call_expression** `GetWin_Num_int( this, IDC_EDIT_GUARDNPC_MID )`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L310) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_GUARDNPC_MID )`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L311) **call_expression** `GetWin_Num_int( this, IDC_EDIT_GUARDNPC_SID )`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L311) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_GUARDNPC_SID )`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L312) **init_declarator** `strNAME = "<string>"`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L313) **call_expression** `GLCrowDataMan::GetInstance()`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L313) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData( wMID, wSID )`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L313) **init_declarator** `* pCROW = GLCrowDataMan::GetInstance().GetCrowData( wMID, wSID )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L314) **assignment_expression** `strNAME = pCROW->GetName()`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L314) **call_expression** `pCROW->GetName()`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L314) **if_statement** `if ( pCROW )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L315) **call_expression** `SetWin_Text( this, IDC_EDIT_GUARDNPC_NAME, strNAME.c_str() )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L315) **call_expression** `strNAME.c_str()`


### CPageQuestStep::OnBnClickedButtonGuardnpc — [L318–331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L318-L331)

`void CPageQuestStep::OnBnClickedButtonGuardnpc()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L321) **binary_expression** `dlg.DoModal() == IDOK`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L321) **call_expression** `dlg.DoModal()`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L321) **if_statement** `if( dlg.DoModal() == IDOK )`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L323) **call_expression** `GLCrowDataMan::GetInstance()`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L323) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData( dlg.m_SELECTED )`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L323) **init_declarator** `* pCROW = GLCrowDataMan::GetInstance().GetCrowData( dlg.m_SELECTED )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L324) **if_statement** `if ( pCROW )`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L326) **call_expression** `SetWin_Num_int( this, IDC_EDIT_GUARDNPC_MID, pCROW->m_sBasic.sNativeID.wMainID )`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L327) **call_expression** `SetWin_Num_int( this, IDC_EDIT_GUARDNPC_SID, pCROW->m_sBasic.sNativeID.wSubID )`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L328) **call_expression** `CheckCrowGuardNPC()`


### CPageQuestStep::OnBnClickedButtonGuardnpcDel — [L333–338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L333-L338)

`void CPageQuestStep::OnBnClickedButtonGuardnpcDel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L335) **call_expression** `SNATIVEID(false)`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L335) **call_expression** `SetWin_Num_int( this, IDC_EDIT_GUARDNPC_MID, SNATIVEID(false).wMainID )`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L336) **call_expression** `SNATIVEID(false)`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L336) **call_expression** `SetWin_Num_int( this, IDC_EDIT_GUARDNPC_SID, SNATIVEID(false).wSubID )`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L337) **call_expression** `CheckCrowGuardNPC()`


### CPageQuestStep::CheckCrowKillMob — [L340–348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L340-L348)

`void CPageQuestStep::CheckCrowKillMob()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L342) **call_expression** `GetWin_Num_int( this, IDC_EDIT_DIEMOB_MID )`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L342) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_DIEMOB_MID )`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L343) **call_expression** `GetWin_Num_int( this, IDC_EDIT_DIEMOB_SID )`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L343) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_DIEMOB_SID )`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L344) **init_declarator** `strNAME = "<string>"`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L345) **call_expression** `GLCrowDataMan::GetInstance()`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L345) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData( wMID, wSID )`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L345) **init_declarator** `* pCROW = GLCrowDataMan::GetInstance().GetCrowData( wMID, wSID )`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L346) **assignment_expression** `strNAME = pCROW->GetName()`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L346) **call_expression** `pCROW->GetName()`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L346) **if_statement** `if ( pCROW )`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L347) **call_expression** `SetWin_Text( this, IDC_EDIT_DIEMOB_NAME, strNAME.c_str() )`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L347) **call_expression** `strNAME.c_str()`


### CPageQuestStep::OnBnClickedButtonDiemob — [L350–363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L350-L363)

`void CPageQuestStep::OnBnClickedButtonDiemob()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L353) **binary_expression** `dlg.DoModal() == IDOK`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L353) **call_expression** `dlg.DoModal()`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L353) **if_statement** `if( dlg.DoModal() == IDOK )`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L355) **call_expression** `GLCrowDataMan::GetInstance()`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L355) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData( dlg.m_SELECTED )`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L355) **init_declarator** `* pCROW = GLCrowDataMan::GetInstance().GetCrowData( dlg.m_SELECTED )`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L356) **if_statement** `if ( pCROW )`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L358) **call_expression** `SetWin_Num_int( this, IDC_EDIT_DIEMOB_MID, pCROW->m_sBasic.sNativeID.wMainID )`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L359) **call_expression** `SetWin_Num_int( this, IDC_EDIT_DIEMOB_SID, pCROW->m_sBasic.sNativeID.wSubID )`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L360) **call_expression** `CheckCrowKillMob()`


### CPageQuestStep::OnBnClickedButtonDiemobDel — [L365–370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L365-L370)

`void CPageQuestStep::OnBnClickedButtonDiemobDel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L367) **call_expression** `SNATIVEID(false)`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L367) **call_expression** `SetWin_Num_int( this, IDC_EDIT_DIEMOB_MID, SNATIVEID(false).wMainID )`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L368) **call_expression** `SNATIVEID(false)`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L368) **call_expression** `SetWin_Num_int( this, IDC_EDIT_DIEMOB_SID, SNATIVEID(false).wSubID )`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L369) **call_expression** `CheckCrowKillMob()`


### CPageQuestStep::CheckMapReachMap — [L372–380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L372-L380)

`void CPageQuestStep::CheckMapReachMap()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L374) **call_expression** `GetWin_Num_int( this, IDC_EDIT_REACH_MAP_MID )`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L374) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_REACH_MAP_MID )`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L375) **call_expression** `GetWin_Num_int( this, IDC_EDIT_REACH_MAP_SID )`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L375) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_REACH_MAP_SID )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L376) **init_declarator** `strNAME = "<string>"`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L377) **call_expression** `CEditorQuestDlg::m_sMapList.FindMapNode ( SNATIVEID( wMID, wSID ) )`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L377) **call_expression** `SNATIVEID( wMID, wSID )`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L377) **init_declarator** `* pNODE = CEditorQuestDlg::m_sMapList.FindMapNode ( SNATIVEID( wMID, wSID ) )`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L378) **assignment_expression** `strNAME = pNODE->strMapName.c_str()`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L378) **call_expression** `pNODE->strMapName.c_str()`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L378) **if_statement** `if ( pNODE )`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L379) **call_expression** `SetWin_Text( this, IDC_EDIT_REACH_MAP_NAME, strNAME.c_str() )`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L379) **call_expression** `strNAME.c_str()`


### CPageQuestStep::OnBnClickedButtonReachMap — [L382–395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L382-L395)

`void CPageQuestStep::OnBnClickedButtonReachMap()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L385) **binary_expression** `dlg.DoModal() == IDOK`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L385) **call_expression** `dlg.DoModal()`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L385) **if_statement** `if( dlg.DoModal() == IDOK )`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L387) **call_expression** `CEditorQuestDlg::m_sMapList.FindMapNode ( dlg.m_SELECTED )`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L387) **init_declarator** `* pNODE = CEditorQuestDlg::m_sMapList.FindMapNode ( dlg.m_SELECTED )`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L388) **if_statement** `if ( pNODE )`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L390) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REACH_MAP_MID, pNODE->sNativeID.wMainID )`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L391) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REACH_MAP_SID, pNODE->sNativeID.wSubID )`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L392) **call_expression** `CheckMapReachMap()`


### CPageQuestStep::OnBnClickedButtonReachMapDel — [L397–402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L397-L402)

`void CPageQuestStep::OnBnClickedButtonReachMapDel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L399) **call_expression** `SNATIVEID(false)`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L399) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REACH_MAP_MID, SNATIVEID(false).wMainID )`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L400) **call_expression** `SNATIVEID(false)`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L400) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REACH_MAP_SID, SNATIVEID(false).wSubID )`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L401) **call_expression** `CheckMapReachMap()`


### CPageQuestStep::CheckMapDefendMap — [L404–412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L404-L412)

`void CPageQuestStep::CheckMapDefendMap()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L406) **call_expression** `GetWin_Num_int( this, IDC_EDIT_GUARD_MAP_MID )`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L406) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_GUARD_MAP_MID )`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L407) **call_expression** `GetWin_Num_int( this, IDC_EDIT_GUARD_MAP_SID )`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L407) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_GUARD_MAP_SID )`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L408) **init_declarator** `strNAME = "<string>"`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L409) **call_expression** `CEditorQuestDlg::m_sMapList.FindMapNode ( SNATIVEID( wMID, wSID ) )`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L409) **call_expression** `SNATIVEID( wMID, wSID )`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L409) **init_declarator** `* pNODE = CEditorQuestDlg::m_sMapList.FindMapNode ( SNATIVEID( wMID, wSID ) )`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L410) **assignment_expression** `strNAME = pNODE->strMapName.c_str()`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L410) **call_expression** `pNODE->strMapName.c_str()`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L410) **if_statement** `if ( pNODE )`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L411) **call_expression** `SetWin_Text( this, IDC_EDIT_GUARD_MAP_NAME, strNAME.c_str() )`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L411) **call_expression** `strNAME.c_str()`


### CPageQuestStep::OnBnClickedButtonGuardMap — [L414–427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L414-L427)

`void CPageQuestStep::OnBnClickedButtonGuardMap()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L417) **binary_expression** `dlg.DoModal() == IDOK`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L417) **call_expression** `dlg.DoModal()`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L417) **if_statement** `if( dlg.DoModal() == IDOK )`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L419) **call_expression** `CEditorQuestDlg::m_sMapList.FindMapNode ( dlg.m_SELECTED )`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L419) **init_declarator** `* pNODE = CEditorQuestDlg::m_sMapList.FindMapNode ( dlg.m_SELECTED )`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L420) **if_statement** `if ( pNODE )`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L422) **call_expression** `SetWin_Num_int( this, IDC_EDIT_GUARD_MAP_MID, pNODE->sNativeID.wMainID )`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L423) **call_expression** `SetWin_Num_int( this, IDC_EDIT_GUARD_MAP_SID, pNODE->sNativeID.wSubID )`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L424) **call_expression** `CheckMapDefendMap()`


### CPageQuestStep::OnBnClickedButtonGuardMapDel — [L429–434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L429-L434)

`void CPageQuestStep::OnBnClickedButtonGuardMapDel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L431) **call_expression** `SNATIVEID(false)`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L431) **call_expression** `SetWin_Num_int( this, IDC_EDIT_GUARD_MAP_MID, SNATIVEID(false).wMainID )`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L432) **call_expression** `SNATIVEID(false)`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L432) **call_expression** `SetWin_Num_int( this, IDC_EDIT_GUARD_MAP_SID, SNATIVEID(false).wSubID )`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L433) **call_expression** `CheckMapDefendMap()`


### CPageQuestStep::CheckMapMoveMap — [L436–444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L436-L444)

`void CPageQuestStep::CheckMapMoveMap()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L438) **call_expression** `GetWin_Num_int( this, IDC_STEP_MAP_MID_EDIT )`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L438) **init_declarator** `wMID = GetWin_Num_int( this, IDC_STEP_MAP_MID_EDIT )`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L439) **call_expression** `GetWin_Num_int( this, IDC_STEP_MAP_SID_EDIT )`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L439) **init_declarator** `wSID = GetWin_Num_int( this, IDC_STEP_MAP_SID_EDIT )`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L440) **init_declarator** `strNAME = "<string>"`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L441) **call_expression** `CEditorQuestDlg::m_sMapList.FindMapNode ( SNATIVEID( wMID, wSID ) )`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L441) **call_expression** `SNATIVEID( wMID, wSID )`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L441) **init_declarator** `* pNODE = CEditorQuestDlg::m_sMapList.FindMapNode ( SNATIVEID( wMID, wSID ) )`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L442) **assignment_expression** `strNAME = pNODE->strMapName.c_str()`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L442) **call_expression** `pNODE->strMapName.c_str()`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L442) **if_statement** `if ( pNODE )`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L443) **call_expression** `SetWin_Text( this, IDC_STEP_MAP_NAME, strNAME.c_str() )`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L443) **call_expression** `strNAME.c_str()`


### CPageQuestStep::OnBnClickedStepMapEditButton — [L446–459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L446-L459)

`void CPageQuestStep::OnBnClickedStepMapEditButton()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L449) **binary_expression** `dlg.DoModal() == IDOK`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L449) **call_expression** `dlg.DoModal()`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L449) **if_statement** `if( dlg.DoModal() == IDOK )`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L451) **call_expression** `CEditorQuestDlg::m_sMapList.FindMapNode ( dlg.m_SELECTED )`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L451) **init_declarator** `* pNODE = CEditorQuestDlg::m_sMapList.FindMapNode ( dlg.m_SELECTED )`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L452) **if_statement** `if ( pNODE )`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L454) **call_expression** `SetWin_Num_int( this, IDC_STEP_MAP_MID_EDIT, pNODE->sNativeID.wMainID )`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L455) **call_expression** `SetWin_Num_int( this, IDC_STEP_MAP_SID_EDIT, pNODE->sNativeID.wSubID )`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L456) **call_expression** `CheckMapMoveMap()`


### CPageQuestStep::OnBnClickedStepMapEditDel — [L461–466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L461-L466)

`void CPageQuestStep::OnBnClickedStepMapEditDel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L463) **call_expression** `SNATIVEID(false)`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L463) **call_expression** `SetWin_Num_int( this, IDC_STEP_MAP_MID_EDIT, SNATIVEID(false).wMainID )`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L464) **call_expression** `SNATIVEID(false)`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L464) **call_expression** `SetWin_Num_int( this, IDC_STEP_MAP_SID_EDIT, SNATIVEID(false).wSubID )`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L465) **call_expression** `CheckMapMoveMap()`


### CPageQuestStep::ShowItemGain — [L468–498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L468-L498)

`void CPageQuestStep::ShowItemGain()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L470) **call_expression** `m_ListItemGain.ResetContent()`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L472) **binary_expression** `m_dwCurStep==UINT_MAX`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L472) **if_statement** `if ( m_dwCurStep==UINT_MAX )`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L472) **return_statement** `return;`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L473) **binary_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L473) **call_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size()`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L473) **if_statement** `if ( m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep )`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L473) **return_statement** `return;`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L475) **call_expression** `m_ListItemGain.SetRedraw( FALSE )`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L477) **init_declarator** `&sSTEP = m_DummyQuest.pQUEST->m_vecProgStep[m_dwCurStep]`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L478) **call_expression** `sSTEP.m_vecGIFT_QITEM.begin()`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L478) **init_declarator** `iter = sSTEP.m_vecGIFT_QITEM.begin()`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L479) **call_expression** `sSTEP.m_vecGIFT_QITEM.end()`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L479) **init_declarator** `iter_end = sSTEP.m_vecGIFT_QITEM.end()`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L480) **binary_expression** `iter!=iter_end`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L480) **for_statement** `for ( ; iter!=iter_end; ++iter )`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L480) **update_expression** `++iter`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L482) **init_declarator** `&sDATA = (*iter)`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L484) **init_declarator** `strNAME = "<string>"`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L485) **call_expression** `GLItemMan::GetInstance()`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L485) **call_expression** `GLItemMan::GetInstance().GetItem ( sDATA.sNativeID )`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L485) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem ( sDATA.sNativeID )`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L486) **if_statement** `if ( pITEM )`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L487) **call_expression** `pITEM->GetName()`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L487) **call_expression** `strNAME.Format( "<string>", pITEM->sBasicOp.sNativeID.wMainID, pITEM->sBasicOp.sNativeID.wSubID, pITEM->GetName() )`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L489) **call_expression** `m_ListItemGain.AddString ( strNAME.GetString() )`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L489) **call_expression** `strNAME.GetString()`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L489) **init_declarator** `nIndex = m_ListItemGain.AddString ( strNAME.GetString() )`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L490) **binary_expression** `iter-sSTEP.m_vecGIFT_QITEM.begin()`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L490) **call_expression** `DWORD(iter-sSTEP.m_vecGIFT_QITEM.begin())`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L490) **call_expression** `sSTEP.m_vecGIFT_QITEM.begin()`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L490) **init_declarator** `dwData = DWORD(iter-sSTEP.m_vecGIFT_QITEM.begin())`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L491) **call_expression** `m_ListItemGain.SetItemData ( nIndex, dwData )`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L494) **call_expression** `m_ListItemGain.SetRedraw( TRUE )`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L496) **call_expression** `SNATIVEID( false )`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L496) **call_expression** `SetWin_Num_int( this, IDC_EDIT_INSERT_MID_GAIN, SNATIVEID( false ).wMainID )`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L497) **call_expression** `SNATIVEID( false )`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L497) **call_expression** `SetWin_Num_int( this, IDC_EDIT_INSERT_SID_GAIN, SNATIVEID( false ).wSubID )`


### CPageQuestStep::ShowItemRemove — [L500–530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L500-L530)

`void CPageQuestStep::ShowItemRemove()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L502) **call_expression** `m_ListItemRemove.ResetContent()`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L504) **binary_expression** `m_dwCurStep==UINT_MAX`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L504) **if_statement** `if ( m_dwCurStep==UINT_MAX )`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L504) **return_statement** `return;`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L505) **binary_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L505) **call_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size()`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L505) **if_statement** `if ( m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep )`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L505) **return_statement** `return;`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L507) **call_expression** `m_ListItemRemove.SetRedraw( FALSE )`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L509) **init_declarator** `&sSTEP = m_DummyQuest.pQUEST->m_vecProgStep[m_dwCurStep]`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L510) **call_expression** `sSTEP.m_vecRESET_QITEM.begin()`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L510) **init_declarator** `iter = sSTEP.m_vecRESET_QITEM.begin()`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L511) **call_expression** `sSTEP.m_vecRESET_QITEM.end()`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L511) **init_declarator** `iter_end = sSTEP.m_vecRESET_QITEM.end()`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L512) **binary_expression** `iter!=iter_end`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L512) **for_statement** `for ( ; iter!=iter_end; ++iter )`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L512) **update_expression** `++iter`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L514) **init_declarator** `&dwDATA = (*iter)`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L516) **init_declarator** `strNAME = "<string>"`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L517) **call_expression** `GLItemMan::GetInstance()`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L517) **call_expression** `GLItemMan::GetInstance().GetItem ( SNATIVEID(dwDATA) )`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L517) **call_expression** `SNATIVEID(dwDATA)`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L517) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem ( SNATIVEID(dwDATA) )`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L518) **if_statement** `if ( pITEM )`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L519) **call_expression** `pITEM->GetName()`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L519) **call_expression** `strNAME.Format( "<string>", pITEM->sBasicOp.sNativeID.wMainID, pITEM->sBasicOp.sNativeID.wSubID, pITEM->GetName() )`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L521) **call_expression** `m_ListItemRemove.AddString ( strNAME.GetString() )`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L521) **call_expression** `strNAME.GetString()`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L521) **init_declarator** `nIndex = m_ListItemRemove.AddString ( strNAME.GetString() )`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L522) **binary_expression** `iter-sSTEP.m_vecRESET_QITEM.begin()`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L522) **call_expression** `DWORD(iter-sSTEP.m_vecRESET_QITEM.begin())`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L522) **call_expression** `sSTEP.m_vecRESET_QITEM.begin()`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L522) **init_declarator** `dwData = DWORD(iter-sSTEP.m_vecRESET_QITEM.begin())`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L523) **call_expression** `m_ListItemRemove.SetItemData ( nIndex, dwData )`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L526) **call_expression** `m_ListItemRemove.SetRedraw( TRUE )`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L528) **call_expression** `SNATIVEID( false )`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L528) **call_expression** `SetWin_Num_int( this, IDC_EDIT_INSERT_MID_DEL, SNATIVEID( false ).wMainID )`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L529) **call_expression** `SNATIVEID( false )`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L529) **call_expression** `SetWin_Num_int( this, IDC_EDIT_INSERT_SID_DEL, SNATIVEID( false ).wSubID )`


### CPageQuestStep::ShowItemGen — [L532–563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L532-L563)

`void CPageQuestStep::ShowItemGen()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L534) **call_expression** `m_ListItemGenerate.ResetContent()`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L536) **binary_expression** `m_dwCurStep==UINT_MAX`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L536) **if_statement** `if ( m_dwCurStep==UINT_MAX )`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L536) **return_statement** `return;`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L537) **binary_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L537) **call_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size()`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L537) **if_statement** `if ( m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep )`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L537) **return_statement** `return;`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L539) **call_expression** `m_ListItemGenerate.SetRedraw( FALSE )`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L541) **init_declarator** `&sSTEP = m_DummyQuest.pQUEST->m_vecProgStep[m_dwCurStep]`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L543) **call_expression** `sSTEP.m_vecMOBGEN_QITEM.begin()`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L543) **init_declarator** `iter = sSTEP.m_vecMOBGEN_QITEM.begin()`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L544) **call_expression** `sSTEP.m_vecMOBGEN_QITEM.end()`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L544) **init_declarator** `iter_end = sSTEP.m_vecMOBGEN_QITEM.end()`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L545) **binary_expression** `iter!=iter_end`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L545) **for_statement** `for ( ; iter!=iter_end; ++iter )`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L545) **update_expression** `++iter`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L547) **init_declarator** `&sCUSTION = (*iter)`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L549) **init_declarator** `strNAME = "<string>"`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L550) **call_expression** `GLItemMan::GetInstance()`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L550) **call_expression** `GLItemMan::GetInstance().GetItem ( sCUSTION.sNID )`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L550) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem ( sCUSTION.sNID )`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L551) **if_statement** `if ( pITEM )`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L552) **call_expression** `pITEM->GetName()`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L552) **call_expression** `strNAME.Format( "<string>", pITEM->sBasicOp.sNativeID.wMainID, pITEM->sBasicOp.sNativeID.wSubID, pITEM->GetName() )`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L554) **call_expression** `m_ListItemGenerate.AddString ( strNAME.GetString() )`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L554) **call_expression** `strNAME.GetString()`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L554) **init_declarator** `nIndex = m_ListItemGenerate.AddString ( strNAME.GetString() )`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L555) **binary_expression** `iter-sSTEP.m_vecMOBGEN_QITEM.begin()`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L555) **call_expression** `DWORD(iter-sSTEP.m_vecMOBGEN_QITEM.begin())`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L555) **call_expression** `sSTEP.m_vecMOBGEN_QITEM.begin()`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L555) **init_declarator** `dwData = DWORD(iter-sSTEP.m_vecMOBGEN_QITEM.begin())`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L556) **call_expression** `m_ListItemGenerate.SetItemData ( nIndex, dwData )`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L559) **call_expression** `m_ListItemGenerate.SetRedraw( TRUE )`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L561) **call_expression** `SNATIVEID( false )`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L561) **call_expression** `SetWin_Num_int( this, IDC_EDIT_INSERT_MID_GEN, SNATIVEID( false ).wMainID )`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L562) **call_expression** `SNATIVEID( false )`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L562) **call_expression** `SetWin_Num_int( this, IDC_EDIT_INSERT_SID_GEN, SNATIVEID( false ).wSubID )`


### CPageQuestStep::OnBnClickedButtonItemAddGain — [L565–583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L565-L583)

`void CPageQuestStep::OnBnClickedButtonItemAddGain()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L567) **binary_expression** `m_dwCurStep==UINT_MAX`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L567) **if_statement** `if ( m_dwCurStep==UINT_MAX )`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L567) **return_statement** `return;`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L568) **binary_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L568) **call_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size()`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L568) **if_statement** `if ( m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L568) **return_statement** `return;`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L569) **init_declarator** `&sSTEP = m_DummyQuest.pQUEST->m_vecProgStep[m_dwCurStep]`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L572) **binary_expression** `dlg.DoModal() == IDOK`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L572) **call_expression** `dlg.DoModal()`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L572) **if_statement** `if( dlg.DoModal() == IDOK )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L574) **call_expression** `GLItemMan::GetInstance()`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L574) **call_expression** `GLItemMan::GetInstance().GetItem( dlg.m_SELECTED )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L574) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( dlg.m_SELECTED )`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L575) **if_statement** `if ( pITEM )`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L578) **assignment_expression** `sCUSTOM.sNativeID = dlg.m_SELECTED`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L579) **call_expression** `sSTEP.m_vecGIFT_QITEM.push_back ( sCUSTOM )`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L580) **call_expression** `ShowItemGain()`


### CPageQuestStep::OnBnClickedButtonItemDelGain — [L585–606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L585-L606)

`void CPageQuestStep::OnBnClickedButtonItemDelGain()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L587) **binary_expression** `m_dwCurStep==UINT_MAX`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L587) **if_statement** `if ( m_dwCurStep==UINT_MAX )`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L587) **return_statement** `return;`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L588) **binary_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L588) **call_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size()`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L588) **if_statement** `if ( m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep )`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L588) **return_statement** `return;`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L589) **init_declarator** `&sSTEP = m_DummyQuest.pQUEST->m_vecProgStep[m_dwCurStep]`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L591) **call_expression** `m_ListItemGain.GetCurSel()`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L591) **init_declarator** `nIndex = m_ListItemGain.GetCurSel()`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L592) **binary_expression** `LB_ERR==nIndex`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L592) **if_statement** `if ( LB_ERR==nIndex )`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L592) **return_statement** `return;`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L593) **call_expression** `m_ListItemGain.GetItemData ( nIndex )`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L593) **cast_expression** `(DWORD) m_ListItemGain.GetItemData ( nIndex )`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L593) **init_declarator** `dwData = (DWORD) m_ListItemGain.GetItemData ( nIndex )`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L595) **init_declarator** `sCUSTOM = sSTEP.m_vecGIFT_QITEM[dwData]`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L596) **init_declarator** `strQuestion = "<string>"`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L597) **call_expression** `GLItemMan::GetInstance()`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L597) **call_expression** `GLItemMan::GetInstance().GetItem ( sCUSTOM.sNativeID )`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L597) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem ( sCUSTOM.sNativeID )`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L598) **if_statement** `if ( pITEM )`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L599) **call_expression** `pITEM->GetName()`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L599) **call_expression** `strQuestion.Format( "<string>", pITEM->sBasicOp.sNativeID.wMainID, pITEM->sBasicOp.sNativeID.wSubID,pITEM->GetName() )`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L601) **binary_expression** `MessageBox ( strQuestion, "<string>", MB_YESNO ) == IDYES`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L601) **call_expression** `MessageBox ( strQuestion, "<string>", MB_YESNO )`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L601) **if_statement** `if ( MessageBox ( strQuestion, "<string>", MB_YESNO ) == IDYES )`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L603) **call_expression** `sSTEP.GIFTITEM_ERASE ( dwData )`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L604) **call_expression** `ShowItemGain()`


### CPageQuestStep::OnBnClickedButtonItemEditGain — [L608–627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L608-L627)

`void CPageQuestStep::OnBnClickedButtonItemEditGain()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L610) **binary_expression** `m_dwCurStep==UINT_MAX`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L610) **if_statement** `if ( m_dwCurStep==UINT_MAX )`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L610) **return_statement** `return;`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L611) **binary_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L611) **call_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size()`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L611) **if_statement** `if ( m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep )`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L611) **return_statement** `return;`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L612) **init_declarator** `&sSTEP = m_DummyQuest.pQUEST->m_vecProgStep[m_dwCurStep]`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L614) **call_expression** `m_ListItemGain.GetCurSel()`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L614) **init_declarator** `nIndex = m_ListItemGain.GetCurSel()`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L615) **binary_expression** `LB_ERR==nIndex`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L615) **if_statement** `if ( LB_ERR==nIndex )`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L615) **return_statement** `return;`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L617) **call_expression** `m_ListItemGain.GetItemData ( nIndex )`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L617) **cast_expression** `(DWORD) m_ListItemGain.GetItemData ( nIndex )`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L617) **init_declarator** `dwData = (DWORD) m_ListItemGain.GetItemData ( nIndex )`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L618) **init_declarator** `&sCUSTOM = sSTEP.m_vecGIFT_QITEM[dwData]`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L621) **assignment_expression** `dlg.m_sITEMCUSTOM = sCUSTOM`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L623) **binary_expression** `dlg.DoModal() == IDOK`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L623) **call_expression** `dlg.DoModal()`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L623) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L625) **assignment_expression** `sCUSTOM = dlg.m_sITEMCUSTOM`


### CPageQuestStep::OnBnClickedButtonItemInsertGain — [L629–645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L629-L645)

`void CPageQuestStep::OnBnClickedButtonItemInsertGain()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L631) **binary_expression** `m_dwCurStep==UINT_MAX`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L631) **if_statement** `if ( m_dwCurStep==UINT_MAX )`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L631) **return_statement** `return;`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L632) **binary_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L632) **call_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size()`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L632) **if_statement** `if ( m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep )`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L632) **return_statement** `return;`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L633) **init_declarator** `&sSTEP = m_DummyQuest.pQUEST->m_vecProgStep[m_dwCurStep]`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L635) **call_expression** `GetWin_Num_int( this, IDC_EDIT_INSERT_MID_GAIN )`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L635) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_INSERT_MID_GAIN )`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L636) **call_expression** `GetWin_Num_int( this, IDC_EDIT_INSERT_SID_GAIN )`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L636) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_INSERT_SID_GAIN )`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L637) **call_expression** `GLItemMan::GetInstance()`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L637) **call_expression** `GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L637) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L638) **if_statement** `if ( pITEM )`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L641) **assignment_expression** `sCUSTOM.sNativeID = pITEM->sBasicOp.sNativeID`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L642) **call_expression** `sSTEP.m_vecGIFT_QITEM.push_back ( sCUSTOM )`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L643) **call_expression** `ShowItemGain()`


### CPageQuestStep::OnBnClickedButtonItemAddRemove — [L647–663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L647-L663)

`void CPageQuestStep::OnBnClickedButtonItemAddRemove()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L649) **binary_expression** `m_dwCurStep==UINT_MAX`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L649) **if_statement** `if ( m_dwCurStep==UINT_MAX )`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L649) **return_statement** `return;`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L650) **binary_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L650) **call_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size()`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L650) **if_statement** `if ( m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L650) **return_statement** `return;`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L651) **init_declarator** `&sSTEP = m_DummyQuest.pQUEST->m_vecProgStep[m_dwCurStep]`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L654) **binary_expression** `dlg.DoModal() == IDOK`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L654) **call_expression** `dlg.DoModal()`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L654) **if_statement** `if( dlg.DoModal() == IDOK )`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L656) **call_expression** `GLItemMan::GetInstance()`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L656) **call_expression** `GLItemMan::GetInstance().GetItem( dlg.m_SELECTED )`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L656) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( dlg.m_SELECTED )`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L657) **if_statement** `if ( pITEM )`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L659) **call_expression** `sSTEP.m_vecRESET_QITEM.push_back ( dlg.m_SELECTED.dwID )`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L660) **call_expression** `ShowItemRemove()`


### CPageQuestStep::OnBnClickedButtonItemDelRemove — [L665–687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L665-L687)

`void CPageQuestStep::OnBnClickedButtonItemDelRemove()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L667) **binary_expression** `m_dwCurStep==UINT_MAX`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L667) **if_statement** `if ( m_dwCurStep==UINT_MAX )`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L667) **return_statement** `return;`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L668) **binary_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L668) **call_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size()`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L668) **if_statement** `if ( m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep )`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L668) **return_statement** `return;`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L669) **init_declarator** `&sSTEP = m_DummyQuest.pQUEST->m_vecProgStep[m_dwCurStep]`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L671) **call_expression** `m_ListItemRemove.GetCurSel()`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L671) **init_declarator** `nIndex = m_ListItemRemove.GetCurSel()`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L672) **binary_expression** `LB_ERR==nIndex`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L672) **if_statement** `if ( LB_ERR==nIndex )`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L672) **return_statement** `return;`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L674) **call_expression** `m_ListItemRemove.GetItemData ( nIndex )`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L674) **cast_expression** `(DWORD) m_ListItemRemove.GetItemData ( nIndex )`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L674) **init_declarator** `dwData = (DWORD) m_ListItemRemove.GetItemData ( nIndex )`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L675) **init_declarator** `sRESET_NID(sSTEP.m_vecRESET_QITEM[dwData])`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L677) **init_declarator** `strQuestion = "<string>"`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L678) **call_expression** `GLItemMan::GetInstance()`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L678) **call_expression** `GLItemMan::GetInstance().GetItem ( sRESET_NID )`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L678) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem ( sRESET_NID )`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L679) **if_statement** `if ( pITEM )`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L680) **call_expression** `pITEM->GetName()`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L680) **call_expression** `strQuestion.Format( "<string>", pITEM->sBasicOp.sNativeID.wMainID, pITEM->sBasicOp.sNativeID.wSubID, pITEM->GetName() )`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L682) **binary_expression** `MessageBox ( strQuestion, "<string>", MB_YESNO ) == IDYES`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L682) **call_expression** `MessageBox ( strQuestion, "<string>", MB_YESNO )`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L682) **if_statement** `if ( MessageBox ( strQuestion, "<string>", MB_YESNO ) == IDYES )`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L684) **call_expression** `sSTEP.RESETITEM_ERASE ( dwData )`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L685) **call_expression** `ShowItemRemove()`


### CPageQuestStep::OnBnClickedButtonItemInsertRemove — [L689–703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L689-L703)

`void CPageQuestStep::OnBnClickedButtonItemInsertRemove()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L691) **binary_expression** `m_dwCurStep==UINT_MAX`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L691) **if_statement** `if ( m_dwCurStep==UINT_MAX )`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L691) **return_statement** `return;`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L692) **binary_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L692) **call_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size()`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L692) **if_statement** `if ( m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep )`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L692) **return_statement** `return;`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L693) **init_declarator** `&sSTEP = m_DummyQuest.pQUEST->m_vecProgStep[m_dwCurStep]`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L695) **call_expression** `GetWin_Num_int( this, IDC_EDIT_INSERT_MID_DEL )`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L695) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_INSERT_MID_DEL )`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L696) **call_expression** `GetWin_Num_int( this, IDC_EDIT_INSERT_SID_DEL )`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L696) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_INSERT_SID_DEL )`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L697) **call_expression** `GLItemMan::GetInstance()`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L697) **call_expression** `GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L697) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L698) **if_statement** `if ( pITEM )`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L700) **call_expression** `sSTEP.m_vecRESET_QITEM.push_back ( pITEM->sBasicOp.sNativeID.dwID )`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L701) **call_expression** `ShowItemRemove()`


### CPageQuestStep::OnBnClickedButtonItemAddGen — [L705–724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L705-L724)

`void CPageQuestStep::OnBnClickedButtonItemAddGen()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L707) **binary_expression** `m_dwCurStep==UINT_MAX`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L707) **if_statement** `if ( m_dwCurStep==UINT_MAX )`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L707) **return_statement** `return;`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L708) **binary_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L708) **call_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size()`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L708) **if_statement** `if ( m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep )`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L708) **return_statement** `return;`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L709) **init_declarator** `&sSTEP = m_DummyQuest.pQUEST->m_vecProgStep[m_dwCurStep]`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L712) **binary_expression** `dlg.DoModal() == IDOK`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L712) **call_expression** `dlg.DoModal()`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L712) **if_statement** `if( dlg.DoModal() == IDOK )`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L714) **call_expression** `GLItemMan::GetInstance()`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L714) **call_expression** `GLItemMan::GetInstance().GetItem( dlg.m_SELECTED )`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L714) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( dlg.m_SELECTED )`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L715) **if_statement** `if ( pITEM )`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L718) **assignment_expression** `sGENITEM.sNID = dlg.m_SELECTED`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L719) **assignment_expression** `sGENITEM.wNUM = pITEM->GETAPPLYNUM()`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L719) **call_expression** `pITEM->GETAPPLYNUM()`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L719) **call_expression** `pITEM->ISPILE()`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L719) **if_statement** `if ( pITEM->ISPILE() )`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L720) **call_expression** `sSTEP.m_vecMOBGEN_QITEM.push_back(sGENITEM)`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L721) **call_expression** `ShowItemGen ()`


### CPageQuestStep::OnBnClickedButtonItemDelGen — [L726–748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L726-L748)

`void CPageQuestStep::OnBnClickedButtonItemDelGen()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L728) **binary_expression** `m_dwCurStep==UINT_MAX`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L728) **if_statement** `if ( m_dwCurStep==UINT_MAX )`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L728) **return_statement** `return;`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L729) **binary_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L729) **call_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size()`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L729) **if_statement** `if ( m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep )`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L729) **return_statement** `return;`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L730) **init_declarator** `&sSTEP = m_DummyQuest.pQUEST->m_vecProgStep[m_dwCurStep]`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L732) **call_expression** `m_ListItemGenerate.GetCurSel()`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L732) **init_declarator** `nIndex = m_ListItemGenerate.GetCurSel()`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L733) **binary_expression** `LB_ERR==nIndex`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L733) **if_statement** `if ( LB_ERR==nIndex )`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L733) **return_statement** `return;`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L735) **call_expression** `m_ListItemGenerate.GetItemData ( nIndex )`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L735) **cast_expression** `(DWORD) m_ListItemGenerate.GetItemData ( nIndex )`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L735) **init_declarator** `dwData = (DWORD) m_ListItemGenerate.GetItemData ( nIndex )`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L736) **init_declarator** `&sGENITEM = sSTEP.m_vecMOBGEN_QITEM[dwData]`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L738) **init_declarator** `strQuestion = "<string>"`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L739) **call_expression** `GLItemMan::GetInstance()`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L739) **call_expression** `GLItemMan::GetInstance().GetItem ( sGENITEM.sNID )`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L739) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem ( sGENITEM.sNID )`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L740) **if_statement** `if ( pITEM )`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L741) **call_expression** `pITEM->GetName()`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L741) **call_expression** `strQuestion.Format( "<string>", pITEM->sBasicOp.sNativeID.wMainID, pITEM->sBasicOp.sNativeID.wSubID, pITEM->GetName() )`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L743) **binary_expression** `MessageBox ( strQuestion, "<string>", MB_YESNO ) == IDYES`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L743) **call_expression** `MessageBox ( strQuestion, "<string>", MB_YESNO )`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L743) **if_statement** `if ( MessageBox ( strQuestion, "<string>", MB_YESNO ) == IDYES )`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L745) **call_expression** `sSTEP.MOBGENITEM_ERASE ( dwData )`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L746) **call_expression** `ShowItemGen ()`


### CPageQuestStep::OnBnClickedButtonItemEditGen — [L750–769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L750-L769)

`void CPageQuestStep::OnBnClickedButtonItemEditGen()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L752) **binary_expression** `m_dwCurStep==UINT_MAX`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L752) **if_statement** `if ( m_dwCurStep==UINT_MAX )`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L752) **return_statement** `return;`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L753) **binary_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L753) **call_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size()`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L753) **if_statement** `if ( m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep )`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L753) **return_statement** `return;`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L754) **init_declarator** `&sSTEP = m_DummyQuest.pQUEST->m_vecProgStep[m_dwCurStep]`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L756) **call_expression** `m_ListItemGenerate.GetCurSel()`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L756) **init_declarator** `nIndex = m_ListItemGenerate.GetCurSel()`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L757) **binary_expression** `LB_ERR==nIndex`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L757) **if_statement** `if ( LB_ERR==nIndex )`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L757) **return_statement** `return;`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L759) **call_expression** `m_ListItemGenerate.GetItemData ( nIndex )`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L759) **cast_expression** `(DWORD) m_ListItemGenerate.GetItemData ( nIndex )`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L759) **init_declarator** `dwData = (DWORD) m_ListItemGenerate.GetItemData ( nIndex )`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L760) **init_declarator** `&sGENITEM = sSTEP.m_vecMOBGEN_QITEM[dwData]`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L763) **assignment_expression** `dlg.m_sGENQITEM = sGENITEM`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L764) **binary_expression** `dlg.DoModal() == IDOK`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L764) **call_expression** `dlg.DoModal()`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L764) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L766) **assignment_expression** `sGENITEM = dlg.m_sGENQITEM`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L767) **call_expression** `ShowItemGen ()`


### CPageQuestStep::OnBnClickedButtonItemInsertGen — [L771–788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L771-L788)

`void CPageQuestStep::OnBnClickedButtonItemInsertGen()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L773) **binary_expression** `m_dwCurStep==UINT_MAX`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L773) **if_statement** `if ( m_dwCurStep==UINT_MAX )`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L773) **return_statement** `return;`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L774) **binary_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L774) **call_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size()`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L774) **if_statement** `if ( m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep )`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L774) **return_statement** `return;`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L775) **init_declarator** `&sSTEP = m_DummyQuest.pQUEST->m_vecProgStep[m_dwCurStep]`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L777) **call_expression** `GetWin_Num_int( this, IDC_EDIT_INSERT_MID_GEN )`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L777) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_INSERT_MID_GEN )`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L778) **call_expression** `GetWin_Num_int( this, IDC_EDIT_INSERT_SID_GEN )`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L778) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_INSERT_SID_GEN )`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L779) **call_expression** `GLItemMan::GetInstance()`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L779) **call_expression** `GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L779) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L780) **if_statement** `if ( pITEM )`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L783) **assignment_expression** `sGENITEM.sNID = pITEM->sBasicOp.sNativeID`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L784) **assignment_expression** `sGENITEM.wNUM = pITEM->GETAPPLYNUM()`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L784) **call_expression** `pITEM->GETAPPLYNUM()`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L784) **call_expression** `pITEM->ISPILE()`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L784) **if_statement** `if ( pITEM->ISPILE() )`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L785) **call_expression** `sSTEP.m_vecMOBGEN_QITEM.push_back(sGENITEM)`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L786) **call_expression** `ShowItemGen ()`


### CPageQuestStep::OnBnClickedButtonStepOk — [L790–826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L790-L826)

`void CPageQuestStep::OnBnClickedButtonStepOk()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L792) **binary_expression** `m_dwCurStep==UINT_MAX`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L792) **if_statement** `if ( m_dwCurStep==UINT_MAX )`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L792) **return_statement** `return;`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestStep.cpp#L793) **binary_expression** `m_DummyQuest.pQUEST->m_vecProgStep.size() <= m_dwCurStep`
